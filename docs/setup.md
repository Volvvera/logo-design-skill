# Setup / 安装

1. Extract the release. Copy only the inner `logo-design` folder to your assistant’s skill directory, e.g. `~/.codex/skills/logo-design/` in a local Codex setup. Back up any existing skill first. Restart the session. / 解压后只复制内层技能目录，先备份同名目录，再开启新对话。
2. Ask `$logo-design` to review a fictional brief. No catalog is required for manual comparison. Copy `templates/设计研究库` to a private workspace under `logo设计/` if needed. Never fill worksheets in a public checkout. / 无库时可用自己的授权参考。模板另存到私有工作区后填写。
3. Optional search: Python 3.10+ and the first [source](sources.md). No pip dependencies. From your home directory, use Git to fetch the pinned catalog separately. / 仅需检索时安装独立目录，在用户主目录执行：

```sh
git clone --no-checkout https://github.com/kaankiziltug/logo-design-skill.git .codex/logo-sources/kaankiziltug/logo-design-skill
git -C .codex/logo-sources/kaankiziltug/logo-design-skill checkout --detach 9e92d677c1c4b971c13f492d62d81a3de7d27442
```

Skip cloning if already installed. Do not overwrite a modified checkout. From the installed skill folder run / 已有目录请勿覆盖。在技能目录执行：

```sh
python scripts/match.py --list
python scripts/match.py negative-space wordmark --limit 3
python scripts/match.py wordmark --exclude example --limit 3
```

Use python3 or py -3 if needed. For custom locations add `--library DIR` pointing to the directory with catalog.json and svg/. Results are paths, not rendered previews. Inspect images before making claims. The script reads local files only; downloads and assistant sessions may use the network.

自定义路径用 --library 指定包含 catalog.json 与 svg/ 的目录。结果是候选路径，仍需看图。其他仓库可通过来源表按需查阅；如已有授权的本地副本，按 ~/.codex/logo-sources/作者/仓库名 放置。无需运行上游脚本。离线提案请复制 assets/proposal.html 后填充，保留原模板。
