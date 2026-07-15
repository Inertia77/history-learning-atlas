# 贡献指南

感谢参与 History Learning Atlas。公开仓库允许任何人浏览、Fork、提交 Issue 和 Pull Request，但只有维护者可以合并主分支。

## 史实纠错

请使用 `史实纠错` Issue 模板，并提供：

- 国家／政权与人物；
- 当前内容；
- 建议内容；
- 来源名称；
- 页码、章节或官方链接；
- 是否属于争议口径。

## 功能问题

请说明页面、浏览器、复现步骤、预期结果、实际结果及截图。

## Pull Request

- 一次 PR 尽量只解决一个主题。
- 事实修改必须附来源。
- 新增当代人物时更新核验日期。
- 新增国家时同时增加首页入口、来源文件、站点校验项和 sitemap。
- 不要引入远程统计、广告、用户跟踪或外部数据库。

## 提交信息建议

```text
feat: add a new country database
fix: repair mobile sorting controls
data: correct selected reign dates
docs: expand source notes
style: improve landing page layout
```

## 本地校验

```powershell
py scripts/validate_site.py
py -m http.server 8000 --directory docs
```
