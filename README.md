# One Dark for OpenIDEA

Five dark themes with matching editor colors. This community port by [YuHangGit](https://github.com/YuHangGit) is based on [Mark Skelton’s One Dark Theme 6.2.5](https://github.com/one-dark/jetbrains-one-dark-theme/tree/1bd06dbd827b). It contains only theme data and requests no permissions.

![Color samples generated from the five theme files](https://raw.githubusercontent.com/YuHangGit/one-dark-openidea/v1.0.0/preview.svg)

| Theme | Workbench | Editor |
| --- | --- | --- |
| One Dark | Flat panels | Original One Dark palette |
| One Dark Islands | Rounded panels with gaps | Original One Dark palette |
| One Dark Vivid | Flat panels | Brighter greens, magentas, reds and cyan |
| One Dark Vivid Islands | Rounded panels with gaps | Vivid palette |
| One Dark Custom | Flat panels | Classic colors with green comments and bold matching brackets on a deep green background |

## Install

1. Download the signed `.oiplugin` file from [Releases](https://github.com/YuHangGit/one-dark-openidea/releases/latest). In **Settings → Plugins**, open the gear menu and choose **Install Plugin from Package File**. To install from source, choose **Install Plugin from Disk** and select the folder containing `plugin.toml`.
2. In **Settings → Appearance**, choose a theme under **One Dark for OpenIDEA**. Set **Editor color scheme** to **Theme default** to follow the selected theme.
3. To mix palettes, choose a specific scheme under **Editor → Color Scheme**. Choose a built-in theme and **Theme default** to switch back.

OpenIDEA and JetBrains IDEs expose different styling options. Closely related syntax scopes share a color where OpenIDEA offers one setting. Native window controls, icons, fonts, and platform-specific spacing remain under the IDE’s control. The preview illustrates the colors using sample code.

## 中文说明

这是 YuHangGit 移植的社区版，包含原版四款主题及新增的 Custom。Islands 使用有间距的圆角面板，Vivid 提高部分语法颜色的鲜艳度，Custom 使用绿色注释和深绿色加粗配对括号。插件不包含可执行代码，无需授权。

从[发布页](https://github.com/YuHangGit/one-dark-openidea/releases/latest)下载 `.oiplugin`，在「设置 → 插件」的齿轮菜单里选择从插件包文件安装。也可以从磁盘安装包含 `plugin.toml` 的源码目录。在「设置 → 外观」中选好主题后，把编辑器配色设为「主题默认」，切换主题时配色就会跟随变化。

## Development and license

The files in `themes/` are the editable plugin source. Run `python3 tests/check.py` with Python 3.11 or later, then `openidea-plugin check .` with the [OpenIDEA plugin CLI](https://github.com/l0ng-ai/openidea-plugins#publishing-a-plugin). No compilation is needed.

[ISC license](LICENSE). Original theme © 2025–2026 Mark Skelton. OpenIDEA adaptation and icon © 2026 YuHangGit. This is an unofficial port, independent of the upstream authors, JetBrains and OpenIDEA.
