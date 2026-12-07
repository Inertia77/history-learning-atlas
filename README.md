<!-- INERTIA-LIFECYCLE:START -->
> **Project lifecycle / 项目生命周期：`MAINTENANCE` · 按需维护**  
> 保留历史学习网站；有资料纠错、学习内容扩充或功能需求时更新，重视可复核史料。  
> 状态确认日期：2026-12-08 (JST)。此标记为维护约定，不改变 GitHub 仓库设置。
<!-- INERTIA-LIFECYCLE:END -->

# History Learning Atlas

> 世界历史统治者与政府首脑学习图鉴

一个完全公开、无需账号、无需服务器、无需外部数据库的历史学习网站。项目使用原生 HTML、CSS 和 JavaScript，托管于 GitHub，并通过 GitHub Actions 自动部署到 GitHub Pages。

## 在线访问

- 网站：<https://inertia77.github.io/history-learning-atlas/>
- 仓库：<https://github.com/Inertia77/history-learning-atlas>

## 当前收录

| 版本 | 数量 | 时间范围 |
|---|---:|---|
| 中国历代帝王 | 343 | 秦汉至近现代 |
| 美国历任总统 | 47 个任期 | 1789—至今 |
| 英国君主与关键首相 | 64 | 1066—至今 |
| 法国国家元首与政权更替 | 46 | 843—至今 |
| 日本天皇与关键首相 | 44 | 1868—至今 |
| 俄罗斯统治者 | 34 | 1547—至今 |

合计 578 条人物或任期记录。

## 功能

- 全文搜索与多条件筛选
- 升序／降序及表头排序
- 卡片、表格与时间轴视图
- 人物横向比较
- 随机自测
- 收藏和个人笔记
- 当前结果导出 CSV
- 移动端适配
- 完全静态、可离线保存

## 技术与隐私

项目没有 Supabase、数据库服务器、登录系统、广告或统计脚本。收藏与笔记仅保存在访问者当前浏览器的 Local Storage 中，不会上传到 GitHub 或任何服务器。

## 本地预览

Windows PowerShell：

```powershell
py -m http.server 8000 --directory docs
```

浏览器打开 <http://localhost:8000>。停止服务使用 `Ctrl + C`。

也可以执行：

```powershell
.\scripts\serve.ps1
```

## 自动部署

`.github/workflows/deploy-pages.yml` 会在 `main` 分支更新后：

1. 检出仓库；
2. 运行 `scripts/validate_site.py`；
3. 上传 `docs/` 静态站点；
4. 部署到 GitHub Pages。

首次上传后，需要在仓库 **Settings → Pages → Source** 中选择 **GitHub Actions**。

## 资料与贡献

- [资料口径](DATA_POLICY.md)
- [贡献指南](CONTRIBUTING.md)
- [资料来源](sources/README.md)
- [更新记录](CHANGELOG.md)
- [中文建仓步骤](SETUP_GUIDE_CN.md)

史实纠错请提交 Issue，并附可复核来源。AI 可辅助整理和前端实现，但不作为历史事实来源。

## 许可证

- 代码：MIT License
- 原创历史整理文字、结构化学习内容：CC BY-SA 4.0
- 引用与第三方资料：仍归原权利人所有
