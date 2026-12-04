# EZdrummer and EZbass

## EZdrummer

```bash
downbeat ezdrummer inspect "$HOME/Music/EZdrummer 3/song.ezd3p" --notes
```

- Reads the saved file only. Ask the user to save first.

```bash
downbeat ezdrummer survey "/Library/Application Support/EZDrummer/Midi" --json
```

- Counts articulations, flams and chokes per library. Details: `~/Developer/downbeat/docs/ezdrummer.md`.
- Do not copy library MIDI into a repo.
- No command operates EZdrummer. Import clips, set the tempo and save in its window.
- Delete the staging folder only after the saved project reopens correctly, and the user agrees.

## EZbass

```bash
downbeat ezbass inspect clip.mid
```

```bash
downbeat ezbass survey "/Library/Application Support/EZbass/MIDI" --json
```

- How events are read: `~/Developer/downbeat/docs/ezbass.md`.
- `key 12` and `key 18` have no known meaning. Do not guess one.
- Do not copy library MIDI into a repo.
