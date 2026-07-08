# GitHub 上传命令

## 上传整个作品集为一个仓库
```powershell
cd D:\linux-project\job-projects
git init
git add .
git commit -m "init ops and it support portfolio"
gh repo create ops-it-support-portfolio --public --source=. --remote=origin --push
```

## 分项目上传示例
```powershell
cd D:\linux-project\job-projects\it-helpdesk-assets-system
git init
git add .
git commit -m "init it helpdesk assets system"
gh repo create it-helpdesk-assets-system --public --source=. --remote=origin --push
```

## 上传前检查敏感信息
```powershell
cd D:\linux-project\job-projects
rg -n "(AKIA|secret|password|passwd|token|api_key|apikey|AccessKey|私钥|BEGIN RSA|BEGIN OPENSSH|MYSQL_ROOT_PASSWORD)" . -g "!**/.venv/**"
```

如果出现示例密码，如 `ops_lab_123456`，这是 Docker 本地演示密码，README 里要注明不要用于生产环境。
