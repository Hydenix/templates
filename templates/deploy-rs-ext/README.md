# deploy-rs-ext

Hydenix, remote deploys with deploy-rs, with extensions, flake.lock.

## Use

```sh
nix flake init -t github:Hydenix/templates#deploy-rs-ext
git init && git add .   # flakes only see tracked files
```

Try it in a VM before installing:

```sh
nix run github:Hydenix/templates -- deploy-rs-ext
```

Then change the user, timezone and locale, replace the placeholder hardware configuration, and:

```sh
# set `hostname` in flake.nix and your SSH key in deploy-target.nix
nix run github:serokell/deploy-rs -- .#hydenix
```

## Updating

`flake.lock` is created on the first build. Commit it to keep those versions.

```sh
nix flake update
```
