<div align="center">

「 简单的抖音增强脚本。 」

</div>

[![License](https://img.shields.io/github/license/isxlan0/DouYinPlus?style=flat-square)](https://github.com/isxlan0/DouYinPlus/blob/main/LICENSE)

[📦 安装](#安装)

[⚙ 功能](#功能)

## 功能

- 左/右侧侧栏唤出菜单
- 解锁不登录的情况下某些限制
- 视频卡片过滤
  - 关键词黑名单
  - 作者黑名单
  - 时长上下限
- 更高倍速
  - 常驻自定义倍速
  - 按住左右键临时加速，默认 2x，可在设置面板自行里改
- 播放区快捷按钮
  - 下一条
  - 倍速切换
- 外观设置
  - 主题色可配置
  - 亮色 / 暗色模式
  - Dock 位置可选

## 安装

### 前置条件

浏览器需要先安装以下任一用户脚本管理器：

| 管理器 | 下载地址 |
|---|---|
| [Tampermonkey](https://www.tampermonkey.net/) | [Chrome](https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo) / [Firefox](https://addons.mozilla.org/firefox/addon/tampermonkey/) / [Edge](https://microsoftedge.microsoft.com/addons/detail/tampermonkey/iikmkjmpaadaobahmlepeloendndfphd) |
| [Violentmonkey](https://violentmonkey.github.io/) | [Chrome](https://chrome.google.com/webstore/detail/violentmonkey/jinjaccalgkegednnccohejagnlnfdag) / [Firefox](https://addons.mozilla.org/firefox/addon/violentmonkey/) / [Edge](https://microsoftedge.microsoft.com/addons/detail/violentmonkey/eeagobfjdenobapbdmknaapelfpdmhkd) |

### 安装脚本

**方式一：直接安装（推荐）**

点击下方链接，脚本管理器会自动弹出安装确认：

👉 [安装 DouYinPlus](https://github.com/isxlan0/DouYinPlus/raw/main/DouYinPlus.user.js)

**方式二：手动安装**

1. 打开脚本管理器，新建脚本
2. 把 [`DouYinPlus.user.js`](https://github.com/isxlan0/DouYinPlus/blob/main/DouYinPlus.user.js) 的内容全部贴进去保存
3. 打开 [https://www.douyin.com/](https://www.douyin.com/)

## 使用说明

- 点击左/右侧 Dock 按钮打开功能面板或设置面板
- 按住 `←` 或 `→`：临时加速

## 文件

| 文件 | 说明 |
|---|---|
| `DouYinPlus.user.js` | 主脚本 |

## 隐私声明

本脚本以及本仓库中提供的所有功能，是完全匿名的。用户数据的使用均在本地完成，不会存储到任何服务器，也不会有任何跟踪、分析或收集用户数据的行为。

具体来说：

- 所有配置数据（过滤规则、倍速设置、主题色等）仅存储在浏览器本地的 `localStorage` 中
- 脚本不会向任何第三方服务器发送请求
- 脚本不会收集、上传或分析任何用户行为数据
- 视频下载功能仅使用抖音自身的视频源地址，不经过任何中间服务器

## 第三方开源组件

本项目在开发过程中参考和使用了多个开源项目，在此一并致谢。

| 项目 | 作者 / 组织 | 说明 |
|---|---|---|
| [Bilibili-Evolved](https://github.com/the1812/Bilibili-Evolved) | [the1812](https://github.com/the1812) | UI 视觉风格参考来源，包括 Dock 侧边栏、设置面板、SwitchBox 开关、按钮 / 输入框 / 下拉框样式、Tab 标签侧栏、主题色系统以及亮暗色模式。基于 [MIT License](https://github.com/the1812/Bilibili-Evolved/blob/master/LICENSE)。 |
| [Vue.js](https://cn.vuejs.org/index.html) | Vue.js Team | 前端框架。 |
| [JSZip](https://stuk.github.io/jszip/) | Stuart Knightley 等 | 用于 ZIP 文件处理。 |
| [StreamSaver.js](https://github.com/jimmywarting/StreamSaver.js) | jimmywarting | 用于流式文件保存。 |
| [bilibili API collect](https://github.com/SocialSisterYi/bilibili-API-collect) | SocialSisterYi | 提供哔哩哔哩相关 API 收集与参考。 |
| [popper-core](https://github.com/popperjs/popper-core) | Popper Team | 用于浮层定位。 |
| [Tippy.js](https://github.com/atomiks/tippyjs) | atomiks | 用于提示框与浮层交互。 |
| [Sortable](https://github.com/SortableJS/Sortable) | SortableJS Team | 用于拖拽排序。 |
| [color](https://github.com/Qix-/color) | Qix- | 用于颜色处理。 |
| [Lodash](https://lodash.com/) | OpenJS Foundation | 提供常用工具函数。 |
| [marked](https://github.com/markedjs/marked) | markedjs | 用于 Markdown 解析。 |
| [MDI](https://materialdesignicons.com) | Material Design Icons | 提供图标资源。 |

## UI 参考与致谢

本项目的 UI **视觉风格完全参考** [Bilibili-Evolved](https://github.com/the1812/Bilibili-Evolved)（作者：[the1812](https://github.com/the1812)），此项目基于 **MIT License**。

### License 信息
见 [LICENCE.md](./LICENCE.md).

## 已知情况

- 抖音经常改类名和接口结构，网页更新后脚本可能失效
- "前端解限"只处理页面上的弹层、遮罩、暂停和阻断，不会伪造账号状态

## 许可证

[MIT License](LICENSE)

