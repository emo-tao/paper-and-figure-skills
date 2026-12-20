# 为 ARS-Codex 3.24.2 增加稿件检查

本目录只提供一段[稿件检查说明](manuscript-checks.md)和离线安装脚本，不包含完整的 [Academic Research Suite 3.24.2](https://github.com/Imbad0202/academic-research-skills-codex/tree/v3.24.2/skills/academic-research-suite)。已安装该版本的用户可按需添加。检查涵盖论文主张、证据与图表，沿用原有流程和输出格式，不增加评分或投稿门槛。

## 预览和安装

在本目录运行以下命令，把示例路径换成 **ARS 自己的 `SKILL.md`**。需要 Python 3.8 或以上版本，只用标准库。若本机命令是 `python3` 或 `py -3`，请相应替换 `python`。

```sh
python apply.py "/path/to/academic-research-suite/SKILL.md"
```

默认仅预览，不写文件。确认内容后运行

```sh
python apply.py "/path/to/academic-research-suite/SKILL.md" --apply
```

脚本会在目标旁保存原件 `SKILL.md.before-manuscript-checks.bak`，然后在 `## Output Defaults` 前插入一次检查段。它保留 UTF-8 BOM（如有）和原来的 LF 或 CRLF 换行。再次运行不会重复插入，已有备份也不会被覆盖。

## 冲突和撤销

脚本会核对版本、插入位置与原文校验值。版本不同、正文另有修改、换行混杂或备份冲突时会停止。此时可对照 [manuscript-checks.md](manuscript-checks.md) 手工合并，保留已有调整。

如需撤销，先比对当前文件与备份。如果差异只有新增段，可用备份恢复 `SKILL.md`。若后来另有修改，只删除本次新增段。

## 来源

上游 ARS-Codex 为 Copyright (c) 2026 Cheng-I Wu，采用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 许可。此处提供的改动仅在稿件规划、起草、修订和评审阶段加入检查提示。段落末尾列出了参考的 Zhuang Liu Lab 写作与图表指南。
