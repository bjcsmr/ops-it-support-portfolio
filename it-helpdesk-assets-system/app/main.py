from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
import sqlite3
from pathlib import Path
from datetime import datetime
BASE = Path(__file__).resolve().parent.parent
DB = BASE / 'helpdesk.db'
templates = Jinja2Templates(directory=str(BASE / 'app' / 'templates'))
app = FastAPI(title='IT Helpdesk Assets System')

def conn():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c

def init_db():
    c=conn()
    c.executescript('''
    CREATE TABLE IF NOT EXISTS tickets(id INTEGER PRIMARY KEY AUTOINCREMENT,user_name TEXT,department TEXT,category TEXT,priority TEXT,description TEXT,status TEXT,handler TEXT,result TEXT,created_at TEXT);
    CREATE TABLE IF NOT EXISTS assets(id INTEGER PRIMARY KEY AUTOINCREMENT,asset_no TEXT,asset_type TEXT,owner TEXT,department TEXT,ip TEXT,status TEXT,spec TEXT,remark TEXT);
    CREATE TABLE IF NOT EXISTS kb(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT,category TEXT,symptom TEXT,steps TEXT,solution TEXT);
    ''')
    if c.execute('select count(*) from tickets').fetchone()[0]==0:
        for t in [('张三','财务部','网络故障','高','无法访问共享盘','已解决','梁文康','检查IP/DNS后发现网关配置错误，重新获取地址恢复'),('李四','行政部','打印机','中','打印机无法打印','已解决','梁文康','重启打印服务并重新添加网络打印机'),('王五','人事部','账号权限','高','新员工账号无法登录OA','处理中','梁文康','已记录账号和部门，待管理员授权'),('赵六','仓储部','软件安装','低','需要安装数据库客户端','已解决','梁文康','安装客户端并配置连接参数')]:
            c.execute('insert into tickets(user_name,department,category,priority,description,status,handler,result,created_at) values(?,?,?,?,?,?,?,?,?)', (*t, datetime.now().strftime('%Y-%m-%d %H:%M')))
        for a in [('PC-001','台式机','张三','财务部','192.168.10.21','在用','i5/16G/512G','办公电脑'),('NB-002','笔记本','李四','行政部','192.168.10.35','在用','i7/16G/1T','会议使用'),('PR-003','打印机','公共','行政部','192.168.10.50','在用','HP LaserJet','网络打印机')]:
            c.execute('insert into assets(asset_no,asset_type,owner,department,ip,status,spec,remark) values(?,?,?,?,?,?,?,?)', a)
        for k in [('电脑无法联网','网络','浏览器打不开网页','检查网线/WiFi、IP、网关、DNS、ping网关、ping外网','修复IP/DNS或联系网络管理员'),('打印机无法打印','打印机','队列卡住或提示脱机','检查电源、网络、驱动、打印服务、队列','重启打印服务或重新添加打印机'),('VPN连接失败','账号/网络','无法连接公司VPN','检查账号、密码、网络、客户端版本、防火墙','更新客户端或重置账号权限')]:
            c.execute('insert into kb(title,category,symptom,steps,solution) values(?,?,?,?,?)', k)
    c.commit(); c.close()
@app.on_event('startup')
def startup(): init_db()
@app.get('/')
def index(request: Request):
    c=conn(); stats={'tickets':c.execute('select count(*) from tickets').fetchone()[0],'assets':c.execute('select count(*) from assets').fetchone()[0],'kb':c.execute('select count(*) from kb').fetchone()[0],'open':c.execute("select count(*) from tickets where status!='已解决'").fetchone()[0]}; recent=c.execute('select * from tickets order by id desc limit 8').fetchall(); c.close(); return templates.TemplateResponse(request, 'index.html', {'stats':stats,'recent':recent})
@app.get('/tickets')
def tickets(request: Request):
    c=conn(); rows=c.execute('select * from tickets order by id desc').fetchall(); c.close(); return templates.TemplateResponse(request, 'tickets.html', {'rows':rows})
@app.post('/tickets')
def create_ticket(user_name: str=Form(...), department: str=Form(...), category: str=Form(...), priority: str=Form(...), description: str=Form(...)):
    c=conn(); c.execute('insert into tickets(user_name,department,category,priority,description,status,handler,result,created_at) values(?,?,?,?,?,?,?,?,?)', (user_name,department,category,priority,description,'待处理','梁文康','',datetime.now().strftime('%Y-%m-%d %H:%M'))); c.commit(); c.close(); return RedirectResponse('/tickets', status_code=303)
@app.get('/assets')
def assets(request: Request):
    c=conn(); rows=c.execute('select * from assets order by id desc').fetchall(); c.close(); return templates.TemplateResponse(request, 'assets.html', {'rows':rows})
@app.get('/knowledge')
def knowledge(request: Request):
    c=conn(); rows=c.execute('select * from kb order by id desc').fetchall(); c.close(); return templates.TemplateResponse(request, 'knowledge.html', {'rows':rows})

