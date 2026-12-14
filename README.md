# Hydenix Templates

Starter configurations for [Hydenix/shell](https://github.com/Hydenix/shell), the NixOS implementation of HyDE.

## Usage

Pick a template and initialize your flake from it:

```bash
# full desktop
nix flake init -t github:Hydenix/templates#default

# lighter system (social, comma disabled)
nix flake init -t github:Hydenix/templates#minimal
```

Then follow the `FOLLOW THE BELOW INSTRUCTIONS` comments in the generated `configuration.nix` line by line (username, hostname, timezone, locale, hardware modules). The full option reference ships inside each template at `docs/options.md`.

## Available templates

Auto-discovered from the `templates/` directory - the list below is what
`nix flake show github:Hydenix/templates` reports.

| Template  | Description                                               |
| --------- | --------------------------------------------------------- |
| `default` | Full Hydenix desktop - the official starter configuration |
| `minimal` | Lighter Hydenix - optional extras (social, comma) disabled |

## Adding a template

Adding a template requires no flake edits - it is auto-discovered:

```bash
cp -r templates/default templates/mysetup
# customize mysetup/, then write its one-line description (no trailing newline):
printf '%s' "My setup: hydenix + spicetify + nvidia" > templates/mysetup/description.txt
git add templates/mysetup && git commit -m "feat: add mysetup template" && git push
```

Rules:

- every template directory must contain a `description.txt` (single line, no trailing newline) and a self-contained `flake.nix`
- pin your template against a released tag for stability if you like:
  `hydenix.url = "github:Hydenix/shell/v1.2.3";` (default: `github:Hydenix/shell`)
- keep per-template `flake.lock` out of git unless the template is meant to be frozen (users lock on first build)

## CI

`.github/workflows/ci.yml` discovers every template directory and runs
`nix flake check` on each (evaluation only, no build). Add a heavier build
matrix later only if your templates start roting - eval catches module
renames and typos, which is most of the drift risk.
