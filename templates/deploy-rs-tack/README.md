# deploy-rs-tack

Hydenix, remote deploys with deploy-rs, no extensions, tack.

## Use

```sh
nix flake init -t github:Hydenix/templates#deploy-rs-tack
git init && git add .   # flakes only see tracked files
```

Try it in a VM before installing:

```sh
nix run github:Hydenix/templates -- deploy-rs-tack
```

Then change the user, timezone and locale, replace the placeholder hardware configuration, and:

```sh
# set `hostname` in flake.nix and your SSH key in deploy-target.nix
nix run github:serokell/deploy-rs -- .#hydenix
```

## Updating

Versions are pinned by tack in `.tack/`.

```sh
tack update
```
