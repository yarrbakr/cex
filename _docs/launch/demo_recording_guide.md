# Recording the README hero GIF (5 min)

The hero GIF on `README.md` is generated from `_docs/launch/demo_60s.sh`.
This guide walks through capture + conversion + embed.

## Tools needed

| Tool | Why | Install |
|------|-----|---------|
| `asciinema` | record terminal as `.cast` | `pip install asciinema` |
| `agg` | convert `.cast` -> `.gif` | `cargo install --git https://github.com/asciinema/agg` |
| `gifsicle` | optimize `.gif` size | `apt install gifsicle` / `brew install gifsicle` / `choco install gifsicle` |

If you can install only one tool, install `asciinema` and use the
[asciicast SVG fallback](#fallback-no-gif-tools-installed) at the bottom.

## Steps

1. **Resize terminal to 80x24.** The script targets 80 cols; wider terminals
   leave dead space on the right of the GIF.
2. **Use a clean prompt.** Prefer `PS1='$ '` for the recording shell so the
   bash agent banner / hostname / cwd do not leak personal info.
3. Start recording:
   ```bash
   asciinema rec _docs/launch/demo.cast
   ```
4. Inside the recording shell:
   ```bash
   bash _docs/launch/demo_60s.sh
   ```
5. When the script returns, press **Ctrl-D** to stop the recording.
6. Convert the cast to a GIF:
   ```bash
   agg _docs/launch/demo.cast _docs/launch/demo.gif
   ```
7. Optimize the GIF (target <= 2 MB so GitHub keeps the animation):
   ```bash
   gifsicle --optimize=3 --colors 64 \
            _docs/launch/demo.gif > _docs/launch/demo_opt.gif
   ```
8. Move it to the docs assets directory and embed it in the README hero:
   ```bash
   mkdir -p docs/assets
   mv _docs/launch/demo_opt.gif docs/assets/cexai-demo.gif
   # Then edit README.md:
   #   ![CEXAI demo](docs/assets/cexai-demo.gif)
   ```
9. Commit:
   ```bash
   git add docs/assets/cexai-demo.gif README.md
   git commit -m "docs: README hero GIF (60s asciinema demo)"
   ```

## Quality gates

| Check | Threshold | How to verify |
|-------|-----------|---------------|
| Final GIF size | <= 2 MB | `du -h docs/assets/cexai-demo.gif` |
| Duration | 60s +/- 3s | `asciinema play _docs/launch/demo.cast` and time it |
| Width | <= 80 cols | watch for line wrap on first frame |
| No personal info | path prefixes / usernames / API keys not visible | review frame-by-frame |
| Animates on GitHub | confirm in the rendered README | open the PR and inspect |

## Fallback (no GIF tools installed)

`asciinema` casts render directly on github.com. Skip steps 6-9 and embed
the cast as an SVG link instead:

```bash
asciinema upload _docs/launch/demo.cast
# copy the asciicast id from the upload output
```

Then add to README:

```markdown
[![asciicast](https://asciinema.org/a/<id>.svg)](https://asciinema.org/a/<id>)
```

The `.svg` thumbnail loads instantly; clicking opens the full cast on
asciinema.org without leaving the browser tab.

## Re-recording

If `demo_60s.sh` changes, delete the old assets and rerun:

```bash
rm -f _docs/launch/demo.cast _docs/launch/demo.gif docs/assets/cexai-demo.gif
# then repeat steps 3-9
```
