# multi-host-ext

Hydenix, several machines in one flake, with extensions, flake.lock.

## Use

```sh
nix flake init -t github:Hydenix/templates#multi-host-ext
git init && git add .   # flakes only see tracked files
```

Try it in a VM before installing:

```sh
nix run github:Hydenix/templates -- multi-host-ext
```

Then change the user, timezone and locale, replace the placeholder hardware configuration, and:

```sh
sudo nixos-rebuild switch --flake .#desktop   # or .#laptop
```

To add a machine, create `hosts/<name>/` and add its name in `flake.nix`.

## Updating

`flake.lock` is created on the first build. Commit it to keep those versions.

```sh
nix flake update
```
