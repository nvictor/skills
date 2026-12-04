# MIDI

## Drum arrangements

Format, drum map and edit rules: `~/Developer/downbeat/docs/arrangements.md`. Read it before writing a file.
Example: `~/Developer/downbeat/examples/artemis.json`.

- Take grooves from the song's diary (GUS) and the form from PAL. For Atalanta, follow `~/Projects/atalanta/AGENTS.md`.
- GUS gives positions only. Ask about velocities, flams and articulations the diary does not state.
- Repeat a groove with `use`, so it is edited in one place.

```bash
downbeat midi build song.json --output song-midi --per part
```

- `--per section` (default) writes one file per section. `--per part` writes `<section>/<clip>.mid`.
- `--replace` updates an earlier build. It stops if a built file was changed.
- Report the files it prints.

```bash
downbeat midi inspect song-midi/chorus/*.mid --arrangement song.json
```

- Check the result before the handoff. Positions count beats from 1: 3.5 is 3&. `f` marks a flam.
- Add `--json` for `sameAs`, which names a repeated bar.

```bash
downbeat midi edit song.json operations.json --dry-run
```

- Run the dry run first, then without `--dry-run`. Build again afterwards.
- If parts sharing a source would differ, the edit is refused. Ask the user: `"shared": "source"` or `"detach"`.

```bash
downbeat midi humanize song.json --section chorus --seed 7 --timing 0.01 --velocity 6
```

- Only when asked. Leave `--drop` out unless the user wants hits left out.
- `--clear` removes the rules of a section.

## MIDI ports

```bash
downbeat midi ports --json
```

Works without Logic Pro or `downbeat logic check`. A `source` is read from, a `destination` is written to.
