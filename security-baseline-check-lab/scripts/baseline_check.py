from datetime import datetime
assets = [
    {"name":"Web服务器","ip":"192.168.56.10","os":"Ubuntu","ports":"22,80,3306"},
    {"name":"数据库","ip":"192.168.56.11","os":"MySQL","ports":"3306"},
    {"name":"办公终端","ip":"192.168.56.20","os":"Windows 10","ports":"3389"},
]
risks = [
    ("R001","高","MySQL弱口令","数据库root密码复杂度不足","修改为复杂密码并限制远程登录"),
    ("R002","中","高危端口暴露","3306端口对测试网段开放","通过防火墙限制访问来源"),
    ("R003","中","SSH安全配置","root远程登录未禁用","禁止root远程登录，使用普通用户+sudo"),
]
md = ["# 安全基线检查报告", "", f"生成时间：{datetime.now():%Y-%m-%d %H:%M}", "", "## 资产清单", "", "|资产|IP|系统|开放端口|", "|---|---|---|---|"]
for a in assets:
    md.append(f"|{a['name']}|{a['ip']}|{a['os']}|{a['ports']}|")
md += ["", "## 风险清单", "", "|编号|等级|类型|问题描述|整改建议|", "|---|---|---|---|---|"]
for r in risks:
    md.append("|"+"|".join(r)+"|")
(sec_path := __import__('pathlib').Path('reports')).mkdir(exist_ok=True)
open('reports/baseline-report.md','w',encoding='utf-8').write('\n'.join(md))
print('reports/baseline-report.md generated')
