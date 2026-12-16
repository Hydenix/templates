# dendritic-ext

Hydenix, dendritic pattern, with extensions, flake.lock.

## Use

```sh
nix flake init -t github:Hydenix/templates#dendritic-ext
git init && git add .   # flakes only see tracked files
```

Try it in a VM before installing:

```sh
nix run github:Hydenix/templates -- dendritic-ext
```

Then change the user, timezone and locale, replace the placeholder hardware configuration, and:

```sh
sudo nixos-rebuild switch --flake .#hydenix
```

## Updating

`flake.lock` is created on the first build. Commit it to keep those versions.

```sh
nix flake update
```
