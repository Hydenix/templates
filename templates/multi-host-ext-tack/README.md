# multi-host-ext-tack

Hydenix, several machines in one flake, with extensions, tack.

## Use

```sh
nix flake init -t github:Hydenix/templates#multi-host-ext-tack
git init && git add .   # flakes only see tracked files
```

Try it in a VM before installing:

```sh
nix run github:Hydenix/templates -- multi-host-ext-tack
```

Then change the user, timezone and locale, replace the placeholder hardware configuration, and:

```sh
sudo nixos-rebuild switch --flake .#desktop   # or .#laptop
```

To add a machine, create `hosts/<name>/` and add its name in `flake.nix`.

## Updating

Versions are pinned by tack in `.tack/`.

```sh
tack update
```
