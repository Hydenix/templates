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

Then follow the `FOLLOW THE BELOW INSTRUCTIONS` comments in the generated `configuration.nix` line by line (username, hostname, timezone, locale, hardware modules).

## Available templates

Templates are automatically discovered from `templates/`.
Descriptions come from each template's `flake.nix`.
Contributors are determined from Git history.

<!-- templates-table:start -->
| Template | Description | Contributors |
| -------- | ----------- | ------------ |
| `default` | Hydenix starter configuration (full desktop) | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) ⭐ **Creator**<br><img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `minimal` | Hydenix starter configuration (minimal) | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) ⭐ **Creator**<br><img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
<!-- templates-table:end -->

## Adding a template

Adding a template requires no flake edits - it is auto-discovered:

```bash
cp -r templates/default templates/mysetup
git add templates/mysetup && git commit -m "feat: add mysetup template" && git push
```

Rules:

- every template directory must contain a self-contained `flake.nix`
- pin your template against a released tag for stability if you like:
  `hydenix.url = "github:Hydenix/shell/v1.2.3";` (default: `github:Hydenix/shell`)
- keep per-template `flake.lock` out of git unless the template is meant to be frozen (users lock on first build)
- the README table between the `templates-table` markers is bot-maintained - don't edit it by hand, CI will overwrite your change

## CI

`.github/workflows/ci.yml` discovers every template directory and runs
`nix flake check` on each (evaluation only, no build). Add a heavier build
matrix later only if your templates start roting - eval catches module
renames and typos, which is most of the drift risk.
