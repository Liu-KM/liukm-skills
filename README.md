# liukm-skills

Personal Codex skills repository for paper writing and paper review workflows.

## Included skills

- `cs-paper-core`
- `cs-paper-audit`
- `cs-citation-grounding`
- `cs-venue-submission`

These skills live under `skills/` so they can be installed from GitHub by path.

## Install on another machine

Run:

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo Liu-KM/liukm-skills \
  --path skills/cs-paper-core \
  --path skills/cs-paper-audit \
  --path skills/cs-citation-grounding \
  --path skills/cs-venue-submission
```

After installation, restart Codex so the new skills are picked up.

## Update this repo after editing local skills

This repository includes `sync_skills.sh`, which copies selected skills from the local Codex skills directory into this repo.

Default source directory:

```bash
~/.codex/skills
```

Sync the default paper-writing skill set:

```bash
./sync_skills.sh
```

Sync only specific skills:

```bash
./sync_skills.sh cs-paper-core cs-paper-audit
```

If needed, override the source root with `CODEX_HOME`:

```bash
CODEX_HOME=/path/to/.codex ./sync_skills.sh
```

Then commit and push:

```bash
git add .
git commit -m "Update skills"
git push
```
