# 任务1：Pandas 数据清洗与特征工程
# 读取 orders_raw.csv。
# 删除完全重复的行。
# 删除 amount 为空的行。
# 利用 clip 函数，将 amount 大于 5000 的金额强行截断为 5000。
# 利用 to_datetime 转换 order_date，并新增一列 day_of_week（提取星期几，注意 pandas 里周一是 0，周日是 6）。
import pandas as pd

df = pd.read_csv(r'D:\python-learning\第2次大作业\Sales-Analysis-Project\data\orders_raw.csv')
df = df.drop_duplicates(keep='first',ignore_index=True)\
    .dropna(subset='amount', ignore_index=True)
df['amount'] = df['amount'].clip(upper=5000)
df['order_date'] = pd.to_datetime(df['order_date'])
df['day_of_week'] = df['order_date'].dt.day_of_week
print(df)

# 任务2：SQLite 数据库联动
# 使用 sqlite3 连接一个本地数据库 sales.db。
# 把清洗干净的数据，全量写入数据库表 orders 中（用 to_sql 方法）。
# 写至少 1 个 SQL 查询，找出“各店铺的有效销售额（只算已支付），且按销售额降序”。（用 pd.read_sql_query 执行）。
import sqlite3

connection = sqlite3.connect('sales.db')

df.to_sql('orders', con=connection, if_exists='replace', index=False)
result = pd.read_sql_query(
    """select store_id,sum(amount) AS total_sales 
    from orders 
    where status='已支付' 
    group by store_id 
    order by total_sales DESC;""",
    con=connection)
print(result)

# 任务3：多表分析（进阶：动手合并） (注：因为只有一张表，我们可以人为造一张店铺表)
# 用代码生成一个表格 store_info（S01=桂林店，S02=广州店，S03=深圳店），并存入数据库。
# 用 SQL 的 JOIN 或者 Pandas 的 merge，把销售数据和店铺表连起来。
# 最后，计算每个店铺的订单总数、客单价（平均金额），输出一张汇总表。
store_info = pd.DataFrame(
    {"store_id":("S01","S02","S03"),
     "store_name":("桂林店","广州店","深圳店")}
)
store_info.to_sql('store_info', con=connection, if_exists='replace', index=False)
df_com = pd.read_sql_query(
    """SELECT o.store_id,s.store_name,COUNT(*) AS order_count,AVG(o.amount) AS avg_amount 
    FROM orders o
    JOIN store_info s ON o.store_id=s.store_id
    GROUP BY o.store_id;""",
    con=connection)
connection.close()
# 任务4：导出与验证 把清洗后的原始数据、以及任务3的汇总表，用 pd.ExcelWriter 导出到一个 report.xlsx 的不同 Sheet 里。
with pd.ExcelWriter('report.xlsx') as writer:
    df.to_excel(writer,sheet_name='清洗后数据',index=False)
    df_com.to_excel(writer,sheet_name='店内汇总表',index=False)
