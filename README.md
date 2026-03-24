# liukm-skills

这是我的个人 Codex skill 仓库，包含论文写作相关 workflow，也包含常用的通用开发 workflow。

## 当前包含的 skill

- `cs-paper-core`
- `cs-paper-audit`
- `cs-citation-grounding`
- `cs-venue-submission`
- `brainstorming`
- `systematic-debugging`
- `verification-before-completion`
- `writing-plans`

这些 skill 都放在 `skills/` 目录下，因此可以直接按 GitHub 路径安装。

## 在另一台机器上安装

执行下面的命令：

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo Liu-KM/liukm-skills \
  --path skills/cs-paper-core \
  --path skills/cs-paper-audit \
  --path skills/cs-citation-grounding \
  --path skills/cs-venue-submission \
  --path skills/brainstorming \
  --path skills/systematic-debugging \
  --path skills/verification-before-completion \
  --path skills/writing-plans
```

安装完成后，重启 Codex，让新 skill 生效。

## 本地 skill 更新后同步到这个仓库

这个仓库包含一个 `sync_skills.sh` 脚本，用来把本机 Codex skill 目录中的指定 skill 同步到当前仓库。

默认来源目录是：

```bash
~/.codex/skills
```

同步默认的全部常用 skill：

```bash
./sync_skills.sh
```

只同步指定的 skill：

```bash
./sync_skills.sh cs-paper-core cs-paper-audit
```

如果需要，也可以通过 `CODEX_HOME` 覆盖默认来源目录：

```bash
CODEX_HOME=/path/to/.codex ./sync_skills.sh
```

同步完成后，再执行正常的 git 提交和推送：

```bash
git add .
git commit -m "Update skills"
git push
```
