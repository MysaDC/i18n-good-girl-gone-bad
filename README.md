# 乖乖女学坏记 · 简中补丁

适用于 **Good Girl Gone Bad 1.2** Windows 版（Ren’Py 7.1.3.1092），含贾丝敏 DLC。本作含成人内容，译稿涉及剧情剧透，仅供成年人查阅。

主篇与 DLC 共 113,558 处对白或旁白、872 组菜单、2,104 个选项。另含界面、帮助、手机与电脑消息、杂志、广告、转场及片尾。保留玩家选择、原脚本节点、旧存档位置、品牌标志和署名。

## 构建与安装

在仓库根目录用 Python 3.11 标准库运行：

```sh
python -X utf8 localization/build.py
```

1. 退出游戏并备份 `game/presplash.png` 和存档。
2. 将 `.local/GoodGirlGoneBad-1.2-zh_CN.zip` 中的 `game` 文件夹合并到 `GoodGirlGoneBad.exe` 所在目录。要保留原启动画面，只复制 `game/gggb_zh`。
3. 启动原版 EXE。主菜单显示“开始游戏”和“读取存档”即安装成功。无需切换语言或安装字体。

卸载时移走整个 `game/gggb_zh`，需要时还原已备份的启动图。请保留 `.rpa` 文件与存档。[完整使用说明](localization/使用说明.txt)

## 修改一句话

- **只改某次出现**：编辑 [context.tsv](localization/edits/context.tsv)。每行三列，以制表符分隔：`script` 或 `dlc`、原脚本行号、包含格式标签的完整译文。已有条目直接修改。
- **修改所有共用位置**：在 [行号索引](localization/anchors) 查译稿编号。例如 `script.json` 的 `746` 指向 `A00001`，对应 [A 组首份译稿](localization/parts/A/00001.txt) 的第一行。索引中的二元数组表示“译稿编号、所属菜单行号”。逐行修订优先于共用译文。
- **同一句随路线变化**：查看 [gggb.rpy](localization/patch/gggb.rpy) 的 `wording`。译名与人物关系见[用语指南](localization/GUIDE.md)。

编辑时保留变量和标签。剧情与选项中的半角百分号写成 `%%`。如修改启动排版，在 Windows 运行 `pwsh -NoProfile -STA -File localization/build_boot.ps1`，再重新构建。

## 许可

汉化新增内容采用 [MITNC-1.0](LICENSE)。原作归 Eva Kiss 及相关权利人所有。[Noto Sans SC](localization/assets/OFL.txt) 采用 SIL OFL 1.1。这里提供中文译稿、位置索引和覆盖脚本，不提供原作剧本、原图、引擎或游戏本体。
