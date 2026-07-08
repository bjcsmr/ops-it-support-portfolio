import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parents[1] / 'helpdesk.db'
conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row

for table in ['tickets', 'assets', 'kb']:
    count = conn.execute(f'select count(*) c from {table}').fetchone()['c']
    print(f'{table}: {count}')

print('\n未解决工单：')
rows = conn.execute("""
    select id,user_name,department,category,priority,description,status,handler
    from tickets
    where status != '已解决'
    order by id
""").fetchall()
if not rows:
    print('暂无')
for row in rows:
    print(f"#{row['id']} [{row['priority']}] {row['department']} {row['user_name']} - {row['category']}：{row['description']} / {row['status']} / {row['handler']}")
