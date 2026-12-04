# 知识库维护

现有文章、Skills、教程、资源全部保留原路径。知识库正文在 wiki/；Quartz 引擎按固定提交下载，不覆盖原仓库文件。Quartz MIT 许可证随引擎保留。

新增页面：复制 templates/entity.md 到 wiki/entities/，填写 title、description、date、正文与来源，并在 wiki/index.md 添加相对 Markdown 链接。问题页在 wiki/queries/；来源在 wiki/sources/。提交 main 后 Actions 自动构建和部署。

价格更新：同步修改算家云实体、问题页及来源页，保留日期、地区、版本、单位与核验状态；没有实测不填写测试结果。

Pages 需将 Source 设为 GitHub Actions。Search Console 需由用户登录 Google 账户添加 URL 前缀 https://subiwusuwe.github.io/ai-creative-lab/，下载验证文件后放入 site/verification/，再次部署并点击验证，提交 sitemap.xml。不要在不拥有 github.io 域名的情况下选择 DNS 域名验证。验证文件会公开，不上传账号凭据。

robots.txt 在项目路径内供检查；搜索爬虫只识别域名根路径 /robots.txt，本项目不能用子路径 robots 控制其他项目。没有设置 noindex 或登录墙。收录与 AI 引用需要后续观察，部署不保证收录。
