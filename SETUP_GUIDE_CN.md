# 从零建立并发布 GitHub 仓库

本项目预设仓库：`Inertia77/history-learning-atlas`。

## 一、在 GitHub 创建空仓库

1. 登录 GitHub。
2. 右上角点击 `+` → `New repository`。
3. Owner 选择 `Inertia77`。
4. Repository name 填 `history-learning-atlas`。
5. Visibility 选择 `Public`。
6. **不要勾选** Add a README、.gitignore 或 License，因为项目包里已经全部准备好。
7. 点击 `Create repository`。

## 二、解压项目包

把 `history-learning-atlas-ready.zip` 解压到：

```text
C:\Users\你的用户名\GitHub\history-learning-atlas
```

确保解压后目录根部能直接看到 `README.md`、`docs`、`.github`，不要多套一层同名文件夹。

## 三、初始化并推送

建议先在 GitHub 的 `Settings → Emails` 开启邮箱隐私，并使用 GitHub 提供的 noreply 地址，避免公开提交暴露私人邮箱。

在项目根目录打开 PowerShell：

```powershell
git init
git config user.name "Inertia77"
git config user.email "你的 GitHub noreply 邮箱"
git add .
git commit -m "feat: publish initial history learning atlas"
git branch -M main
git remote add origin https://github.com/Inertia77/history-learning-atlas.git
git push -u origin main
```

如果远程地址已经存在：

```powershell
git remote set-url origin https://github.com/Inertia77/history-learning-atlas.git
```

## 四、开启 GitHub Pages

1. 打开仓库。
2. 点击 `Settings`。
3. 左侧点击 `Pages`。
4. `Build and deployment` → `Source` 选择 `GitHub Actions`。
5. 打开 `Actions` 标签，查看 `Deploy static site to GitHub Pages`。
6. 部署成功后访问：

```text
https://inertia77.github.io/history-learning-atlas/
```

## 五、建议的公开仓库设置

### About

- Description：`Interactive history learning databases for rulers, monarchs, presidents and heads of government.`
- Website：`https://inertia77.github.io/history-learning-atlas/`
- Topics：`history`, `world-history`, `chinese-history`, `education`, `timeline`, `github-pages`, `html`, `javascript`

### 主分支保护

进入 `Settings → Rules → Rulesets → New branch ruleset`：

- 名称：`Protect main`
- Target branch：`main`
- 开启 Block force pushes
- 开启 Restrict deletions
- 需要多人协作时再开启 Require a pull request before merging

## 六、以后更新网站

```powershell
git switch main
git pull
# 修改文件
git add .
git commit -m "data: update historical records"
git push
```

推送到 `main` 后 Actions 会自动校验并重新发布。
