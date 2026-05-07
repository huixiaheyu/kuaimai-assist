# kuaimai-fuzhu

> 快麦 ERP 相关辅助工具集合，面向移动端辅助、网页脚本、自动化铺货、远程打印、会话刷新等场景。

## 项目简介

这个仓库整理了我围绕快麦 ERP 日常使用场景编写的一组辅助工具。

目标不是做成单体应用，而是把不同端、不同用途的脚本和小工具集中管理，覆盖这些高频需求：

- 商品查询与规格处理
- 规格编码打印
- 手机端触发远程打印
- 网页端重复操作辅助
- ERP 会话刷新与接口辅助

## 仓库结构

| 目录 | 说明 |
| --- | --- |
| [kuaimai-helper-app/](kuaimai-helper-app/) | 快麦辅助 App，基于 uni-app / Vue |
| [web-userscripts/](web-userscripts/) | 网页端辅助脚本（Tampermonkey `.user.js`） |
| [auto-listing/](auto-listing/) | Python + DrissionPage 自动化铺货脚本 |
| [remote-print/](remote-print/) | 远程打印服务与客户端示例 |
| [erp-session-tools/](erp-session-tools/) | 快麦 ERP 会话刷新辅助脚本 |

每个子目录已补充独立说明文档，便于单独查看：

- [kuaimai-helper-app/README.md](kuaimai-helper-app/README.md)
- [web-userscripts/README.md](web-userscripts/README.md)
- [auto-listing/README.md](auto-listing/README.md)
- [remote-print/README.md](remote-print/README.md)
- [erp-session-tools/README.md](erp-session-tools/README.md)

## 模块概览

### kuaimai-helper-app

路径：[kuaimai-helper-app/](kuaimai-helper-app/)

基于 uni-app 构建，当前页面入口定义见 [kuaimai-helper-app/pages.json](kuaimai-helper-app/pages.json)：

- 商品查询
- 规格编码打印
- 日志查看

关键文件：

- [kuaimai-helper-app/main.js](kuaimai-helper-app/main.js)
- [kuaimai-helper-app/manifest.json](kuaimai-helper-app/manifest.json)
- [kuaimai-helper-app/package.json](kuaimai-helper-app/package.json)
- [kuaimai-helper-app/components/custom-tab-bar.vue](kuaimai-helper-app/components/custom-tab-bar.vue)
- [kuaimai-helper-app/pages/sku-outer-id-print/index.vue](kuaimai-helper-app/pages/sku-outer-id-print/index.vue)

### web-userscripts

路径：[web-userscripts/](web-userscripts/)

当前仓库包含快麦相关网页辅助脚本：

- `kuaimai-erp-helper.user.js`
- `kuaimaitong-save-helper.user.js`

适合通过 Tampermonkey 等用户脚本管理器加载使用。

### auto-listing

路径：[auto-listing/](auto-listing/)

基于 Python 编写，核心脚本 [auto-listing/auto_listing.py](auto-listing/auto_listing.py) 使用 DrissionPage 驱动浏览器，对快麦 ERP 商品页面执行自动化编辑、保存、翻页等操作。

当前目录主要文件：

- [auto-listing/auto_listing.py](auto-listing/auto_listing.py)：主流程脚本
- [auto-listing/default_config.py](auto-listing/default_config.py)：默认配置示例
- [auto-listing/listing_demo.py](auto-listing/listing_demo.py)：演示脚本

当前可见能力包括：

- 登录商品中心页面
- 自动进入商品编辑流程
- 处理拼多多资料
- 处理闲鱼资料
- 预留抖音、淘宝资料编辑逻辑

### remote-print

路径：[remote-print/](remote-print/)

核心服务 [remote-print/print_server.py](remote-print/print_server.py) 基于 Flask，提供简单打印任务中转接口：

- `POST /register_computer`
- `POST /send_print_task`
- `GET /get_print_task`

目录内同时包含：

- [remote-print/pc_client.py](remote-print/pc_client.py)：电脑端示例
- [remote-print/android_client.py](remote-print/android_client.py)：移动端示例
- [remote-print/print_demo.py](remote-print/print_demo.py)：演示脚本

### erp-session-tools

路径：[erp-session-tools/](erp-session-tools/)

[erp-session-tools/refresh_session.py](erp-session-tools/refresh_session.py) 用于调用快麦相关接口刷新会话 token，适合作为 ERP 平台接入辅助脚本。

## 技术栈

- uni-app
- Vue
- JavaScript
- Python
- Flask
- DrissionPage
- Node.js

## 使用方式

仓库更偏向工具集合与脚本归档，未提供统一安装脚本或一键启动方案。建议按模块分别使用。

### 1. 移动端应用

- 使用 HBuilderX 或 uni-app 开发环境导入 [kuaimai-helper-app/](kuaimai-helper-app/)
- 依赖信息可参考 [kuaimai-helper-app/package.json](kuaimai-helper-app/package.json)

### 2. 网页端脚本

- 将 `.user.js` 文件导入 Tampermonkey 等脚本管理器
- 在目标网页环境中启用对应脚本

### 3. Python 工具脚本

适用目录：

- [auto-listing/](auto-listing/)
- [remote-print/](remote-print/)
- [erp-session-tools/](erp-session-tools/)

建议流程：

1. 准备本地 Python 环境
2. 按脚本内容补齐依赖与配置
3. 确认页面元素、接口参数、登录态与设备环境
4. 阅读源码后再执行

## 适用场景

- 快麦 ERP 日常运营辅助
- 商品资料批量处理
- 规格编码打印
- 手机端触发远程打印
- 网页端重复操作自动化

## 说明

- 仓库内相关账号、接口、设备信息应以脱敏方式保存
- 公开内容仅适用于学习、整理、研究或合法授权场景
- 本仓库更适合作为工具集合与方案归档，而非直接开箱即用产品

## License

本项目使用 [LICENSE](LICENSE) 中声明的许可证。

