# LOF 基金套利监控系统 - 安装与部署手册

## 文档信息
- **项目名称**: LOF 基金套利监控系统
- **版本**: v3.0
- **更新日期**: 2025-01
- **适用平台**: macOS, Linux, Windows

---

## 目录
1. [系统要求](#1-系统要求)
2. [快速安装](#2-快速安装)
3. [详细安装步骤](#3-详细安装步骤)
4. [配置说明](#4-配置说明)
5. [验证安装](#5-验证安装)
6. [常见问题](#6-常见问题)
7. [卸载说明](#7-卸载说明)
8. [附录](#8-附录)

---

## 1. 系统要求

### 1.1 硬件要求
- **CPU**: 1 核心及以上
- **内存**: 512 MB 及以上
- **磁盘空间**: 100 MB 及以上
- **网络**: 稳定的互联网连接

### 1.2 软件要求

#### 必需软件
- **Python**: 3.9 或更高版本
- **pip**: Python 包管理器（通常随 Python 安装）

#### 依赖库
- `requests` >= 2.31.0 - HTTP 请求库
- `pandas` >= 2.0.0 - 数据处理库
- `numpy` >= 1.24.0 - 数值计算库

### 1.3 操作系统支持
- ✅ macOS 10.15+
- ✅ Linux (Ubuntu 20.04+, CentOS 8+, Debian 11+)
- ✅ Windows 10/11

### 1.4 网络要求
- 能够访问以下 API 服务：
  - `push2.eastmoney.com` (东方财富)
  - `fundgz.1234567.com.cn` (天天基金)
  - `hq.sinajs.cn` (新浪财经)

---

## 2. 快速安装

### 2.1 一键安装（推荐）

#### macOS / Linux
```bash
# 1. 下载并解压项目文件
unzip LOF套利监控完整包.zip
cd lof-arbitrage

# 2. 安装依赖
pip3 install -r requirements.txt

# 3. 运行测试
python3 lof_arbitrage_v3_real.py 161128

# 4. 查看帮助
python3 lof_arbitrage_v3_real.py --help
```

#### Windows
```cmd
# 1. 解压项目文件到 C:\lof-arbitrage

# 2. 打开命令提示符（CMD）或 PowerShell
cd C:\lof-arbitrage

# 3. 安装依赖
pip install -r requirements.txt

# 4. 运行测试
python lof_arbitrage_v3_real.py 161128

# 5. 查看帮助
python lof_arbitrage_v3_real.py --help
```

### 2.2 预期结果
如果安装成功，你应该看到类似以下输出：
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

---

## 3. 详细安装步骤

### 3.1 检查 Python 环境

#### 3.1.1 检查 Python 版本
```bash
python3 --version
# 或
python --version
```

**预期输出**: `Python 3.9.x` 或更高版本

**如果版本过低或未安装**:
- **macOS**: `brew install python@3.9`
- **Ubuntu/Debian**: `sudo apt install python3.9 python3-pip`
- **CentOS/RHEL**: `sudo yum install python39 python39-pip`
- **Windows**: 从 [python.org](https://www.python.org/downloads/) 下载安装

#### 3.1.2 检查 pip 版本
```bash
pip3 --version
# 或
pip --version
```

**预期输出**: `pip 23.x.x from ...`

**如果未安装 pip**:
```bash
# macOS / Linux
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python3 get-pip.py

# Windows
python -m ensurepip --upgrade
```

### 3.2 创建虚拟环境（推荐）

使用虚拟环境可以避免依赖冲突：

#### macOS / Linux
```bash
# 1. 创建虚拟环境
python3 -m venv lof-env

# 2. 激活虚拟环境
source lof-env/bin/activate

# 3. 升级 pip
pip install --upgrade pip
```

#### Windows
```cmd
# 1. 创建虚拟环境
python -m venv lof-env

# 2. 激活虚拟环境
lof-env\Scripts\activate

# 3. 升级 pip
pip install --upgrade pip
```

**激活成功标志**: 命令提示符前出现 `(lof-env)`

### 3.3 安装依赖库

#### 3.3.1 使用 requirements.txt（推荐）
```bash
pip install -r requirements.txt
```

**requirements.txt 内容**:
```
requests>=2.31.0
pandas>=2.0.0
numpy>=1.24.0
```

#### 3.3.2 手动安装
```bash
pip install requests pandas numpy
```

#### 3.3.3 验证安装
```bash
pip list | grep -E "requests|pandas|numpy"
```

**预期输出**:
```
numpy         1.24.3
pandas        2.0.2
requests      2.31.0
```

### 3.4 下载项目文件

#### 方式 1: 解压完整包
```bash
unzip LOF套利监控完整包.zip -d ~/lof-arbitrage
cd ~/lof-arbitrage
```

#### 方式 2: 手动创建目录结构
```bash
mkdir -p ~/lof-arbitrage
cd ~/lof-arbitrage

# 将以下文件复制到该目录：
# - lof_arbitrage_v3_real.py
# - test_real_data.py
# - README.md
# - COMPLETION_REPORT.md
# - LOF套利监控技术方案.md
# - LOF套利监控需求文档.md
# - LOF套利监控安装手册.md
```

### 3.5 设置文件权限（macOS / Linux）

```bash
# 给主程序添加执行权限
chmod +x lof_arbitrage_v3_real.py

# 给测试脚本添加执行权限
chmod +x test_real_data.py
```

---

## 4. 配置说明

### 4.1 基本配置

系统默认配置已优化，通常无需修改。如需自定义，可编辑 `lof_arbitrage_v3_real.py`：

#### 4.1.1 套利阈值配置
```python
# 在 identify_arbitrage_opportunity() 函数中
PREMIUM_THRESHOLD = 1.5   # 溢价套利阈值 (%)
DISCOUNT_THRESHOLD = -1.0  # 折价套利阈值 (%)
```

#### 4.1.2 成本模型配置
```python
# 在 calculate_arbitrage_profit() 函数中
COMMISSION_RATE = 0.00025  # 佣金率 (0.025%)
IMPACT_COST_RATE = 0.001   # 冲击成本率 (0.1%)
```

#### 4.1.3 网络超时配置
```python
# 在 get_lof_price() 和 get_fund_nav() 函数中
timeout = 10  # 请求超时时间（秒）
```

### 4.2 高级配置

#### 4.2.1 数据源优先级
默认优先级：东方财富 > 新浪财经 > 天天基金

如需调整，修改 `get_lof_price()` 函数中的数据源顺序。

#### 4.2.2 日志级别
```python
import logging

# 在文件开头添加
logging.basicConfig(
    level=logging.INFO,  # 可选: DEBUG, INFO, WARNING, ERROR
    format='%(asctime)s - %(levelname)s - %(message)s'
)
```

### 4.3 环境变量（可选）

```bash
# 设置代理（如需要）
export HTTP_PROXY=http://proxy.example.com:8080
export HTTPS_PROXY=http://proxy.example.com:8080

# 设置 Python 路径
export PYTHONPATH=$PYTHONPATH:~/lof-arbitrage
```

---

## 5. 验证安装

### 5.1 运行单元测试

```bash
cd ~/lof-arbitrage
python3 test_real_data.py
```

**预期输出**:
```
test_calculate_arbitrage_profit (__main__.TestLOFArbitrage) ... ok
test_calculate_premium_discount (__main__.TestLOFArbitrage) ... ok
test_get_fund_nav (__main__.TestLOFArbitrage) ... ok
test_get_lof_price (__main__.TestLOFArbitrage) ... ok
test_identify_arbitrage_opportunity (__main__.TestLOFArbitrage) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.123s

OK
```

### 5.2 运行功能测试

#### 测试 1: 查询单个基金
```bash
python3 lof_arbitrage_v3_real.py 161128
```

#### 测试 2: 查询多个基金
```bash
python3 lof_arbitrage_v3_real.py 161128 501018 161725
```

#### 测试 3: 查看帮助信息
```bash
python3 lof_arbitrage_v3_real.py --help
```

### 5.3 验证数据源连接

```bash
# 测试东方财富 API
curl "http://push2.eastmoney.com/api/qt/stock/get?secid=1.161128&fields=f58"

# 测试天天基金 API
curl "http://fundgz.1234567.com.cn/js/161128.js"

# 测试新浪财经 API
curl "http://hq.sinajs.cn/list=sz161128"
```

### 5.4 性能测试

```bash
# 测试响应时间
time python3 lof_arbitrage_v3_real.py 161128
```

**预期结果**: 总耗时 < 5 秒

---

## 6. 常见问题

### 6.1 安装问题

#### Q1: pip install 失败，提示权限错误
**错误信息**: `Permission denied` 或 `Access is denied`

**解决方案**:
```bash
# macOS / Linux
pip3 install --user -r requirements.txt

# 或使用 sudo（不推荐）
sudo pip3 install -r requirements.txt

# Windows（以管理员身份运行 CMD）
pip install -r requirements.txt
```

#### Q2: 找不到 pip 命令
**错误信息**: `pip: command not found`

**解决方案**:
```bash
# 使用 python -m pip 代替
python3 -m pip install -r requirements.txt
```

#### Q3: 依赖库版本冲突
**错误信息**: `ERROR: Cannot install ... because these package versions have conflicting dependencies`

**解决方案**:
```bash
# 创建新的虚拟环境
python3 -m venv lof-env-clean
source lof-env-clean/bin/activate  # Windows: lof-env-clean\Scripts\activate
pip install -r requirements.txt
```

### 6.2 运行问题

#### Q4: 无法获取数据，提示网络错误
**错误信息**: `Failed to get data from all sources`

**可能原因**:
1. 网络连接问题
2. API 服务暂时不可用
3. 防火墙或代理设置

**解决方案**:
```bash
# 1. 检查网络连接
ping push2.eastmoney.com

# 2. 测试 API 可用性
curl "http://fundgz.1234567.com.cn/js/161128.js"

# 3. 设置代理（如需要）
export HTTP_PROXY=http://your-proxy:port
python3 lof_arbitrage_v3_real.py 161128

# 4. 稍后重试
```

#### Q5: 基金代码无效
**错误信息**: `Invalid fund code` 或返回空数据

**解决方案**:
- 确认基金代码是 6 位数字
- 确认该基金是 LOF 类型（可在场内交易）
- 尝试其他已知有效代码：161128, 501018, 161725

#### Q6: 数据不准确或过时
**问题描述**: 显示的价格与实际不符

**解决方案**:
- 检查数据更新时间（输出中会显示）
- 交易时间外数据可能不是最新的
- 尝试多次查询，使用最新数据

### 6.3 性能问题

#### Q7: 查询速度慢
**问题描述**: 单次查询超过 10 秒

**解决方案**:
```bash
# 1. 检查网络延迟
ping push2.eastmoney.com

# 2. 减少超时时间（编辑代码）
# 将 timeout=10 改为 timeout=5

# 3. 使用缓存（批量查询时）
```

#### Q8: 内存占用高
**问题描述**: 运行时内存占用超过 500 MB

**解决方案**:
- 正常情况下内存占用应 < 100 MB
- 如果过高，检查是否有内存泄漏
- 重启程序

### 6.4 兼容性问题

#### Q9: Windows 下中文乱码
**问题描述**: 输出的中文显示为乱码

**解决方案**:
```cmd
# 设置控制台编码为 UTF-8
chcp 65001

# 或在代码中添加
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
```

#### Q10: macOS 下 SSL 证书错误
**错误信息**: `SSL: CERTIFICATE_VERIFY_FAILED`

**解决方案**:
```bash
# 安装证书
/Applications/Python\ 3.9/Install\ Certificates.command

# 或临时禁用 SSL 验证（不推荐）
# 在代码中添加: verify=False
```

---

## 7. 卸载说明

### 7.1 卸载依赖库

#### 如果使用虚拟环境
```bash
# 直接删除虚拟环境目录
rm -rf lof-env
```

#### 如果全局安装
```bash
pip uninstall requests pandas numpy
```

### 7.2 删除项目文件

```bash
# macOS / Linux
rm -rf ~/lof-arbitrage

# Windows
rmdir /s /q C:\lof-arbitrage
```

### 7.3 清理环境变量

```bash
# 删除 .bashrc 或 .zshrc 中添加的环境变量
# 如: export PYTHONPATH=...
```

---

## 8. 附录

### 8.1 目录结构

```
lof-arbitrage/
├── lof_arbitrage_v3_real.py      # 主程序
├── test_real_data.py              # 测试程序
├── requirements.txt               # 依赖列表
├── README.md                      # 使用文档
├── COMPLETION_REPORT.md           # 完成报告
├── LOF套利监控技术方案.md         # 技术方案
├── LOF套利监控需求文档.md         # 需求文档
├── LOF套利监控安装手册.md         # 本文档
└── test_data/                     # 测试数据（可选）
    ├── 161128_cached.json
    ├── 501018_cached.json
    └── 161725_cached.json
```

### 8.2 命令速查表

| 操作 | 命令 |
|------|------|
| 安装依赖 | `pip install -r requirements.txt` |
| 运行测试 | `python3 test_real_data.py` |
| 查询基金 | `python3 lof_arbitrage_v3_real.py 161128` |
| 查看帮助 | `python3 lof_arbitrage_v3_real.py --help` |
| 激活虚拟环境 | `source lof-env/bin/activate` |
| 退出虚拟环境 | `deactivate` |
| 检查 Python 版本 | `python3 --version` |
| 检查依赖版本 | `pip list` |

### 8.3 系统要求检查清单

- [ ] Python 3.9+ 已安装
- [ ] pip 已安装并可用
- [ ] 网络连接正常
- [ ] 可访问东方财富、天天基金、新浪财经 API
- [ ] 磁盘空间 > 100 MB
- [ ] 内存 > 512 MB

### 8.4 测试基金代码列表

| 基金代码 | 基金名称 | 类型 | 推荐用途 |
|---------|---------|------|---------|
| 161128 | 标普信息科技LOF | 指数型 | 功能测试 |
| 501018 | 南方原油LOF | 商品型 | 波动性测试 |
| 161725 | 招商中证白酒LOF | 行业型 | 流动性测试 |
| 160416 | 石油基金LOF | 商品型 | 备用测试 |
| 501021 | 香港中小LOF | 指数型 | 备用测试 |

### 8.5 技术支持

**问题反馈**:
- 查看 README.md 中的常见问题
- 查看 COMPLETION_REPORT.md 中的测试结果
- 查看 LOF套利监控技术方案.md 了解技术细节

**日志收集**:
```bash
# 运行时保存日志
python3 lof_arbitrage_v3_real.py 161128 > output.log 2>&1

# 查看日志
cat output.log
```

### 8.6 更新说明

**检查更新**:
- 查看项目文档中的版本号
- 对比 COMPLETION_REPORT.md 中的功能列表

**升级步骤**:
1. 备份当前版本
2. 下载新版本文件
3. 重新安装依赖（如有变化）
4. 运行测试验证

### 8.7 性能基准

**参考性能指标**（在标准配置下）:
- 单次查询响应时间: 2-3 秒
- 数据获取成功率: > 95%
- 内存占用: < 100 MB
- CPU 占用: < 10%

### 8.8 安全建议

1. **不要在公共网络运行**: 避免在不安全的 WiFi 下使用
2. **定期更新依赖**: `pip install --upgrade -r requirements.txt`
3. **检查数据来源**: 确保 API 地址未被篡改
4. **保护日志文件**: 日志可能包含查询历史

---

## 安装完成检查清单

安装完成后，请确认以下项目：

- [ ] Python 3.9+ 运行正常
- [ ] 所有依赖库已安装
- [ ] 单元测试全部通过（5/5）
- [ ] 能够成功查询至少一个基金
- [ ] 输出格式正确，数据完整
- [ ] 响应时间在可接受范围内（< 5 秒）
- [ ] 已阅读 README.md 和技术方案文档

**恭喜！安装完成，可以开始使用了。**

---

**文档版本**: v3.0  
**最后更新**: 2025-01  
**维护者**: LOF 套利监控系统开发团队
