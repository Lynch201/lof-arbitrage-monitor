#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LOF/ETF 折溢价套利监控系统 V3
真实数据源版本 - 使用东方财富 + 天天基金接口
"""

import requests
import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import warnings
warnings.filterwarnings('ignore')


class LOFArbitrageMonitor:
    """LOF/ETF 折溢价套利监控器 - 真实数据"""
    
    def __init__(self, fund_codes=None, premium_threshold=0.015, discount_threshold=-0.010):
        """
        初始化监控器
        
        Parameters:
        -----------
        fund_codes : list
            基金代码列表，格式 [('代码', '名称', '类型', '市场'), ...]
            市场: 1=上交所, 0=深交所
        premium_threshold : float
            溢价率阈值（默认1.5%）
        discount_threshold : float
            折价率阈值（默认-1.0%）
        """
        self.fund_codes = fund_codes or [
            ('513100', '纳指ETF', 'ETF', 1),
            ('164906', '中概互联LOF', 'LOF', 0),
            ('161128', '标普信息科技LOF', 'LOF', 0),
            ('510300', '沪深300ETF', 'ETF', 1),
            ('159941', '纳指100ETF', 'ETF', 0),
        ]
        self.premium_threshold = premium_threshold
        self.discount_threshold = discount_threshold
        
        # 成本配置
        self.cost_config = {
            'buy_commission': 0.00025,      # 场内买入佣金（万2.5）
            'sell_commission': 0.00025,     # 场内卖出佣金（万2.5）
            'subscription_fee': 0.000,      # 申购费（机构通道免）
            'redemption_fee': 0.000,        # 赎回费（机构通道免）
            'impact_cost': 0.001,           # 冲击成本（千1）
        }
        
        self.results = []
        
    def fetch_realtime_price(self, code, market, retry=3):
        """
        获取实时场内价格（多数据源）
        
        Parameters:
        -----------
        code : str
            基金代码
        market : int
            市场代码（1=上交所, 0=深交所）
            
        Returns:
        --------
        dict: {'price': float, 'volume': int, 'status': str}
        """
        # 方法1: 东方财富接口
        for attempt in range(retry):
            try:
                url = 'http://push2.eastmoney.com/api/qt/stock/get'
                params = {
                    'secid': f'{market}.{code}',
                    'fields': 'f43,f47,f58'
                }
                
                resp = requests.get(url, params=params, timeout=5)
                data = resp.json()
                
                if data.get('rc') == 0 and data.get('data'):
                    info = data['data']
                    price = info.get('f43')
                    volume = info.get('f47')
                    
                    if price and price > 0:
                        return {
                            'price': round(price / 100, 4),
                            'volume': volume * 100 if volume else None,
                            'status': 'ok'
                        }
                
            except Exception as e:
                if attempt < retry - 1:
                    time.sleep(0.5)
                    continue
        
        # 方法2: 新浪财经接口（备用）
        try:
            market_code = 'sh' if market == 1 else 'sz'
            url = f'http://hq.sinajs.cn/list={market_code}{code}'
            resp = requests.get(url, timeout=5)
            resp.encoding = 'gbk'
            
            # 返回格式: var hq_str_sh510300="华泰柏瑞沪深300ETF,4.801,4.814,4.801,4.814,4.788,4.800,4.801,..."
            text = resp.text
            if 'hq_str_' in text:
                data_str = text.split('"')[1]
                parts = data_str.split(',')
                
                if len(parts) > 3:
                    price = float(parts[3])  # 当前价
                    volume = int(float(parts[8])) if len(parts) > 8 else None  # 成交量
                    
                    if price > 0:
                        return {
                            'price': round(price, 4),
                            'volume': volume,
                            'status': 'ok_sina'
                        }
        except Exception:
            pass
        
        # 方法3: 使用天天基金的估算净值作为近似价格（最后备用）
        try:
            url = f'http://fundgz.1234567.com.cn/js/{code}.js'
            resp = requests.get(url, timeout=5)
            text = resp.text
            
            if 'jsonpgz(' in text:
                json_str = text[text.find('(')+1:text.rfind(')')]
                fund_data = json.loads(json_str)
                
                gsz = fund_data.get('gsz')  # 估算净值
                if gsz:
                    return {
                        'price': float(gsz),
                        'volume': None,
                        'status': 'ok_estimated'
                    }
        except Exception:
            pass
        
        return {'price': None, 'volume': None, 'status': 'failed'}
    
    def fetch_nav(self, code, retry=3):
        """
        获取基金净值（天天基金接口）
        
        Parameters:
        -----------
        code : str
            基金代码
            
        Returns:
        --------
        dict: {'nav': float, 'nav_date': str, 'status': str}
        """
        for attempt in range(retry):
            try:
                url = f'http://fundgz.1234567.com.cn/js/{code}.js'
                resp = requests.get(url, timeout=10)
                
                # 解析 jsonpgz({...}) 格式
                text = resp.text
                if 'jsonpgz(' in text:
                    json_str = text[text.find('(')+1:text.rfind(')')]
                    fund_data = json.loads(json_str)
                    
                    nav = fund_data.get('dwjz')  # 单位净值
                    nav_date = fund_data.get('jzrq')  # 净值日期
                    
                    if nav:
                        return {
                            'nav': float(nav),
                            'nav_date': nav_date,
                            'status': 'ok'
                        }
                
                return {'nav': None, 'nav_date': None, 'status': 'no_data'}
                
            except Exception as e:
                if attempt < retry - 1:
                    time.sleep(1)
                    continue
                return {'nav': None, 'nav_date': None, 'status': f'error: {str(e)[:30]}'}
        
        return {'nav': None, 'nav_date': None, 'status': 'failed'}
    
    def fetch_fund_data(self, code, name, fund_type, market, retry=3):
        """
        获取基金完整数据（场内价 + 净值）
        
        Returns:
        --------
        dict: 完整的基金数据
        """
        result = {
            'code': code,
            'name': name,
            'type': fund_type,
            'date': datetime.now().strftime('%Y-%m-%d'),
            'time': datetime.now().strftime('%H:%M:%S'),
            'price': None,
            'nav': None,
            'premium_rate': None,
            'volume': None,
            'status': 'pending'
        }
        
        print(f"    获取净值...", end=' ')
        nav_data = self.fetch_nav(code, retry=retry)
        
        if nav_data['nav']:
            result['nav'] = nav_data['nav']
            result['nav_date'] = nav_data['nav_date']
            print(f"✓ 净值={result['nav']:.4f} ({nav_data['nav_date']})")
        else:
            print(f"✗ {nav_data['status']}")
            result['status'] = 'failed_nav'
            return result
        
        print(f"    获取场内价...", end=' ')
        price_data = self.fetch_realtime_price(code, market, retry=retry)
        
        if price_data['price']:
            result['price'] = price_data['price']
            result['volume'] = price_data['volume']
            result['premium_rate'] = (result['price'] - result['nav']) / result['nav']
            result['status'] = 'ok'
            print(f"✓ 价格={result['price']:.4f}, 折溢价={result['premium_rate']*100:+.2f}%")
        else:
            print(f"✗ {price_data['status']}")
            result['status'] = 'failed_price'
        
        return result
    
    def calculate_arbitrage_profit(self, premium_rate, amount=10000):
        """
        计算套利净收益
        
        Parameters:
        -----------
        premium_rate : float
            折溢价率
        amount : float
            投入金额
            
        Returns:
        --------
        dict: 成本明细和净收益
        """
        c = self.cost_config
        
        if premium_rate > 0:
            # 溢价套利：申购 → 场内卖出
            sell_commission = amount * c['sell_commission']
            impact = amount * c['impact_cost']
            total_cost = sell_commission + impact
            
            gross_profit = amount * premium_rate
            net_profit = gross_profit - total_cost
            
            return {
                'type': '溢价套利',
                'action': '申购→卖出',
                'gross_profit': gross_profit,
                'sell_commission': sell_commission,
                'impact_cost': impact,
                'total_cost': total_cost,
                'net_profit': net_profit,
                'net_rate': net_profit / amount
            }
        else:
            # 折价套利：场内买入 → 赎回
            buy_commission = amount * c['buy_commission']
            impact = amount * c['impact_cost']
            total_cost = buy_commission + impact
            
            gross_profit = amount * abs(premium_rate)
            net_profit = gross_profit - total_cost
            
            return {
                'type': '折价套利',
                'action': '买入→赎回',
                'gross_profit': gross_profit,
                'buy_commission': buy_commission,
                'impact_cost': impact,
                'total_cost': total_cost,
                'net_profit': net_profit,
                'net_rate': net_profit / amount
            }
    
    def run_monitor(self):
        """运行监控"""
        print(f"\n{'='*80}")
        print(f"LOF/ETF 折溢价套利监控系统 V3 (真实数据)")
        print(f"运行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*80}")
        
        print(f"\n监控标的: {len(self.fund_codes)} 只")
        print(f"溢价阈值: {self.premium_threshold*100:+.2f}%")
        print(f"折价阈值: {self.discount_threshold*100:+.2f}%")
        print(f"\n开始获取数据...\n")
        
        opportunities = []
        
        for code, name, fund_type, market in self.fund_codes:
            print(f"[{code}] {name} ({fund_type})")
            data = self.fetch_fund_data(code, name, fund_type, market)
            self.results.append(data)
            
            # 检测套利机会
            if data['premium_rate'] is not None:
                if data['premium_rate'] > self.premium_threshold:
                    profit = self.calculate_arbitrage_profit(data['premium_rate'])
                    opportunities.append({**data, **profit})
                    print(f"    🎯 发现溢价套利机会！净收益率: {profit['net_rate']*100:+.2f}%")
                    
                elif data['premium_rate'] < self.discount_threshold:
                    profit = self.calculate_arbitrage_profit(data['premium_rate'])
                    opportunities.append({**data, **profit})
                    print(f"    🎯 发现折价套利机会！净收益率: {profit['net_rate']*100:+.2f}%")
            
            print()
        
        # 生成报告
        self.generate_report(opportunities)
        
        return opportunities
    
    def generate_report(self, opportunities):
        """生成监控报告"""
        print(f"\n{'='*80}")
        print(f"📊 监控报告")
        print(f"{'='*80}\n")
        
        # 汇总统计
        df = pd.DataFrame(self.results)
        success_count = len(df[df['status'] == 'ok'])
        
        print(f"数据获取成功率: {success_count}/{len(df)} ({success_count/len(df)*100:.1f}%)")
        
        if success_count > 0:
            valid_df = df[df['premium_rate'].notna()]
            print(f"\n折溢价率统计:")
            print(f"  平均: {valid_df['premium_rate'].mean()*100:+.2f}%")
            print(f"  最大溢价: {valid_df['premium_rate'].max()*100:+.2f}%")
            print(f"  最大折价: {valid_df['premium_rate'].min()*100:+.2f}%")
        
        # 套利机会
        print(f"\n🎯 套利机会: {len(opportunities)} 个")
        
        if opportunities:
            print(f"\n{'─'*80}")
            for i, opp in enumerate(opportunities, 1):
                print(f"\n机会 {i}: {opp['code']} {opp['name']}")
                print(f"  类型: {opp['type']}")
                print(f"  操作: {opp['action']}")
                print(f"  净值: {opp['nav']:.4f} | 场内价: {opp['price']:.4f} | 折溢价: {opp['premium_rate']*100:+.2f}%")
                print(f"  每万元收益:")
                print(f"    毛收益: {opp['gross_profit']:+.2f} 元")
                print(f"    成本: {opp['total_cost']:.2f} 元")
                print(f"    净收益: {opp['net_profit']:+.2f} 元 ({opp['net_rate']*100:+.2f}%)")
            print(f"\n{'─'*80}")
        else:
            print("  当前无套利机会")
        
        print(f"\n{'='*80}\n")


def main():
    """主函数"""
    # 初始化监控器
    monitor = LOFArbitrageMonitor(
        fund_codes=[
            ('513100', '纳指ETF', 'ETF', 1),
            ('164906', '中概互联LOF', 'LOF', 0),
            ('161128', '标普信息科技LOF', 'LOF', 0),
            ('510300', '沪深300ETF', 'ETF', 1),
            ('510500', '中证500ETF', 'ETF', 1),
            ('159941', '纳指100ETF', 'ETF', 0),
            ('513050', '中概互联ETF', 'ETF', 1),
            ('518880', '黄金ETF', 'ETF', 1),
        ],
        premium_threshold=0.015,   # 1.5%
        discount_threshold=-0.010  # -1.0%
    )
    
    # 运行监控
    opportunities = monitor.run_monitor()
    
    return opportunities


if __name__ == '__main__':
    main()
