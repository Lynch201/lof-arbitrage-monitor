# LOF 基金套利监控系统

[![Build Windows EXE](https://github.com/YOUR_USERNAME/lof-arbitrage/actions/workflows/build-windows.yml/badge.svg)](https://github.com/YOUR_USERNAME/lof-arbitrage/actions/workflows/build-windows.yml)

## 📥 下载 Windows EXE

**方式 1: 从 GitHub Actions 下载**
1. 访问 [Actions 页面](https://github.com/YOUR_USERNAME/lof-arbitrage/actions)
2. 点击最新的 workflow run
3. 下载 `LOF套利监控-Windows-EXE` artifact

**方式 2: 从 Releases 下载**
- [最新版本下载](https://github.com/YOUR_USERNAME/lof-arbitrage/releases/latest)

## 🚀 快速开始

### Windows EXE 使用
```cmd
# 查询单个基金
LOF套利监控.exe 161128

# 批量查询
LOF套利监控.exe 161128 501018 161725

# 双击运行（会提示输入基金代码）
```

### Python 脚本使用
```bash
# 安装依赖
pip install -r requirements.txt

# 运行程序
python lof_arbitrage_v3_real.py 161128
```

## 📖 功能特性

- ✅ 自动获取 LOF 基金场内价格和净值
- ✅ 计算折溢价率，识别套利机会
- ✅ 精确计算套利收益（扣除交易成本）
- ✅ 多数据源容错（东方财富、新浪财经、天天基金）
- ✅ 支持批量查询多个基金

## 🎯 套利原理

- **溢价套利**：场内价格 > 净值时，场外申购 → 场内卖出
- **折价套利**：场内价格 < 净值时，场内买入 → 场外赎回

**套利阈值**：
- 溢价 > 1.5% 或 折价 < -1.0%

**成本模型**：
- 交易佣金：0.025% × 2 = 0.05%
- 冲击成本：0.075%
- 总成本：0.125%

## 📊 使用示例

```
=== LOF 基金套利监控 ===
基金代码: 161128
基金名称: 标普信息科技LOF
场内价格: 6.1320 元
单位净值: 6.0409 元
折溢价率: +1.51%
✅ 发现套利机会！(溢价套利)
每万元净收益: 138.31 元 (1.38%)
```

## 📁 项目结构

```
lof-arbitrage/
├── lof_arbitrage_v3_real.py      # 主程序
├── test_real_data.py              # 测试程序
├── requirements.txt               # 依赖列表
├── README.md                      # 本文档
├── COMPLETION_REPORT.md           # 完成报告
├── LOF套利监控技术方案.md         # 技术方案
├── LOF套利监控需求文档.md         # 需求文档
├── LOF套利监控安装手册.md         # 安装手册
└── .github/
    └── workflows/
        └── build-windows.yml      # GitHub Actions 配置
```

## 🛠️ 技术栈

- **语言**: Python 3.9+
- **依赖库**: requests, pandas, numpy
- **数据源**: 东方财富、新浪财经、天天基金
- **打包工具**: PyInstaller

## 📝 文档

- [技术方案](LOF套利监控技术方案.md) - 系统架构和技术细节
- [需求文档](LOF套利监控需求文档.md) - 功能需求和业务逻辑
- [安装手册](LOF套利监控安装手册.md) - 详细安装和配置指南
- [完成报告](COMPLETION_REPORT.md) - 测试结果和项目总结

## 🔧 本地编译 EXE

### 方法 1: 使用一键脚本（Windows）
```cmd
# 双击运行
build_windows.bat
```

### 方法 2: 手动编译
```cmd
pip install pyinstaller
pyinstaller --onefile --name LOF套利监控 lof_arbitrage_v3_real.py
```

## ⚠️ 风险提示

1. 数据存在延迟，实际交易价格可能变化
2. 套利需要 T+1 或 T+2 交割，存在价格波动风险
3. 大额交易可能产生更高的冲击成本
4. 请根据实际情况评估流动性风险

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📧 联系方式

如有问题，请提交 Issue。

---

**版本**: v3.0  
**更新日期**: 2025-01
