# Downbeat setup

Four command groups. Source: `~/Developer/downbeat`.

- `downbeat midi`: drum arrangements and MIDI files. No app needed.
- `downbeat ezdrummer`: read saved EZdrummer 3 projects and survey drum MIDI. No app needed.
- `downbeat ezbass`: read bass articulations in EZbass MIDI files. No app needed.
- `downbeat logic`: control Logic Pro.

## Check for updates first

Once per session, before the first downbeat command:

```bash
~/.claude/skills/downbeat/scripts/check-update.sh
```

- Codex: the same script is in `~/.codex/skills/downbeat/scripts/`.
- This skill needs downbeat 0.4.0 or later.
- If it prints `update:` lines, show them and ask before running the commands. They pull, build and replace the installed binary.
- After an update to the skill, reread [SKILL.md](../SKILL.md) and the guide for the requested operation.
- A `note:` line means GitHub was not reached. Say so and continue.
