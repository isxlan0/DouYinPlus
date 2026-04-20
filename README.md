<div align="center">

「 简单的抖音增强脚本。 」

</div>

[![License](https://img.shields.io/github/license/isxlan0/DouYinPlus?style=flat-square)](https://github.com/isxlan0/DouYinPlus/blob/main/LICENSE)

[📦 安装](#安装)

[⚙ 功能](#功能)

## 功能

- 左 / 右侧 Dock 唤出菜单
- 解除未登录状态下的前端部分限制
  - 自动暂停拦截
  - 登录弹窗拦截
  - 倍速与部分画质项的前端限制绕过
- 视频过滤
  - 关键词黑名单
  - 作者黑名单
  - 时长上下限
- 自动跳过
  - 视频卡住时自动下一条
  - 检测到直播时自动下一条
- 倍速增强
  - 常驻默认倍速
  - 自定义倍速列表
  - 按住 `D` 临时加速
  - 按住 `A` 临时减速
  - 快捷切换倍速
- 播放区快捷按钮
  - 下一条
  - 倍速切换
  - 复制当前视频直链
- 外观设置
  - 主题色可配置
  - 亮色 / 暗色 / 跟随页面
  - Dock 位置可选
- 页面项目显示控制
  - 侧栏项目显示控制
  - 顶栏项目显示控制
  - 互动栏项目显示控制
- 其他
  - 画质偏好记忆
  - 配置导出复制

## 安装

### 前置条件

浏览器需要先安装以下任一用户脚本管理器：

| 管理器 | 下载地址 |
|---|---|
| [Tampermonkey](https://www.tampermonkey.net/) | [Chrome](https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo) / [Firefox](https://addons.mozilla.org/firefox/addon/tampermonkey/) / [Edge](https://microsoftedge.microsoft.com/addons/detail/tampermonkey/iikmkjmpaadaobahmlepeloendndfphd) |
| [Violentmonkey](https://violentmonkey.github.io/) | [Chrome](https://chrome.google.com/webstore/detail/violentmonkey/jinjaccalgkegednnccohejagnlnfdag) / [Firefox](https://addons.mozilla.org/firefox/addon/violentmonkey/) / [Edge](https://microsoftedge.microsoft.com/addons/detail/violentmonkey/eeagobfjdenobapbdmknaapelfpdmhkd) |

### 安装脚本

**方式一：直接安装**

点击下方链接，脚本管理器会自动弹出安装确认：

👉 [安装 DouYinPlus](https://github.com/isxlan0/DouYinPlus/raw/refs/heads/main/DouYinPlus.user.js)

**方式二：手动安装**

1. 打开脚本管理器，新建脚本
2. 把 [`DouYinPlus.user.js`](https://github.com/isxlan0/DouYinPlus/blob/main/DouYinPlus.user.js) 的内容全部贴进去保存
3. 打开 [https://www.douyin.com/](https://www.douyin.com/)

## 使用说明

- 点击左侧或右侧 Dock 按钮打开功能面板或设置面板
- 按住 `D`：临时加速
- 按住 `A`：临时减速
- 开启播放区快捷按钮后，可以直接在视频卡片上切换倍速、跳到下一条、复制当前视频直链

脚本启用后, 在网页左侧中央会有功能面板和设置面板的入口. 功能面板中显示一些信息, 设置面板中可以管理功能的开启/关闭等.


![预览 1](./img/1.png)

![预览 2](./img/2.png)

![预览 3](./img/3.png)

![预览 4](./img/4.png)


在关于面板中, 可以查看脚本的详细版本号, 以及进行设置导入 / 导出等快捷操作.

## 文件

| 文件 | 说明 |
|---|---|
| `DouYinPlus.user.js` | 主脚本 |

## 隐私说明

本脚本的大部分状态和配置都保存在本地，不上传用户数据，也不做行为收集

具体来说：

- 配置数据优先保存在脚本管理器的存储中；如果不可用，则回退到浏览器本地存储
- 脚本不会主动收集、上传或分析用户行为数据
- 脚本运行依赖第三方脚本资源时，可能会请求公开 CDN 上的依赖文件，例如 Vue
- 所有功能都在浏览器本地执行，不依赖项目自建服务器

## 第三方项目与依赖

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

## 已知情况

- 抖音经常改类名和接口结构，网页更新后脚本可能失效
- “前端解限”只处理页面上的弹层、遮罩、暂停和阻断，不会伪造账号状态
- 部分功能依赖当前页面结构，抖音改版后可能需要重新适配

## 许可证

[MIT License](LICENSE)

