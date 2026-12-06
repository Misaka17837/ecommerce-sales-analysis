# 电商店铺销售与风控分析

这是一个使用 Python 与 SQL 进行电商店铺销售数据清洗与分析的项目。

## 🛠️ 技术栈
- **Python** (pandas, sqlite3)
- **SQL** (数据查询与聚合)
- **Excel** (结果导出)

## 📂 项目结构
- `main.py`：核心数据清洗与分析的 Python 脚本。
- `orders_raw.csv`：原始模拟数据集（包含脏数据）。
- `report.xlsx`：清洗后的数据与店铺汇总报表。

## 🚀 如何运行
1. 确保安装了 Python 环境及 pandas。
2. 运行脚本：
   ```bash
   python main.py

## 📊 分析结果展示

以下是各店铺经过数据清洗后的销售表现汇总：

<img width="522" height="192" alt="店内汇总表" src="https://github.com/user-attachments/assets/fefab0b6-f818-4ede-91fb-7ff74803a782" />
<img width="886" height="767" alt="清洗后数据" src="https://github.com/user-attachments/assets/4d43d264-de49-4ac3-a6cc-24a148c9e970" />

**结论**桂林店（S01）的客单价最高，桂林店（S01）的订单总量也是最大的，建议优化广州和深圳店的连带销售策略以提升客单价。
