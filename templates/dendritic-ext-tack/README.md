# dendritic-ext-tack

Hydenix, dendritic pattern, with extensions, tack.

## Use

```sh
nix flake init -t github:Hydenix/templates#dendritic-ext-tack
git init && git add .   # flakes only see tracked files
```

Try it in a VM before installing:

```sh
nix run github:Hydenix/templates -- dendritic-ext-tack
```

Then change the user, timezone and locale, replace the placeholder hardware configuration, and:

```sh
sudo nixos-rebuild switch --flake .#hydenix
```

## Updating

Versions are pinned by tack in `.tack/`.

```sh
tack update
```
