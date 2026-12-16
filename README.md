<p align="center">
  <img alt="header" src="https://shieldcn.dev/header/glow.svg?title=templates&amp;subtitle=starter+configs+for+hydenix&amp;logo=https%3A%2F%2Fraw.githubusercontent.com%2FHydenix%2F.github%2Fmain%2Fimg%2Fhydenix-icon-snowflake-hex-dark.svg&amp;mode=dark" />
</p>

<p align="center">
  <a href="https://github.com/Hydenix/templates"><img alt="GitHub stars" src="https://shieldcn.dev/github/Hydenix/templates/stars.svg" /></a>
  <a href="https://github.com/Hydenix/templates/commits"><img alt="Last commit" src="https://shieldcn.dev/github/Hydenix/templates/last-commit.svg" /></a>
  <a href="https://github.com/Hydenix/templates/actions/workflows/ci.yml"><img alt="CI status" src="https://github.com/Hydenix/templates/actions/workflows/ci.yml/badge.svg" /></a>
</p>

## Overview

Starter configurations for [Hydenix/shell](https://github.com/Hydenix/shell), the NixOS implementation of HyDE.

- 🚀 One command to start a config
- 🖥️ Full desktop or minimal
- 🔍 New templates are discovered automatically

## Try one in a VM

```bash
nix run github:Hydenix/templates                      # help and the list of templates
nix run github:Hydenix/templates -- flake-parts-ext   # boot that template
nix run github:Hydenix/templates#dendritic            # same thing, as an app
nix run github:Hydenix/templates -- multi-host --host laptop
```

Needs x86_64 Linux with KVM and a graphical session. The disk image (`<template>.qcow2`) is written
to the current directory; delete it to start fresh. Log in as `hydenix` / `hydenix`.

## Use one

```bash
mkdir hydenix && cd hydenix
nix flake init -t github:Hydenix/templates#<template>
git init && git add .
```

Then change the user, timezone, locale and hardware configuration before switching.

## Pick a template

Names are `<layout>[-ext][-tack]`.

| Layout | For |
| ------ | --- |
| `flake` | a normal flake, one machine |
| `flake-parts` | outputs split with flake-parts |
| `dendritic` | one feature per file, all loaded by import-tree |
| `deploy-rs` | deploying to a remote machine |
| `multi-host` | several machines (multi-machine) sharing one config |

| Suffix | Meaning |
| ------ | ------- |
| none | versions locked in `flake.lock`, no extensions |
| `-ext` | adds [extra-pkgs](https://github.com/Hydenix/extra-pkgs) and [wallbash](https://github.com/Hydenix/wallbash) |
| `-tack` | versions pinned in `.tack/` instead of `flake.lock` |

`default` (full desktop) and `minimal` are the two hand-written starters.

## Available templates

Templates are automatically discovered from `templates/`.
Descriptions come from each template's `flake.nix`.
Contributors are determined from Git history.

<!-- templates-table:start -->
| Template | Description | Contributors |
| -------- | ----------- | ------------ |
| `default` | Hydenix starter configuration (full desktop) | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) ⭐ **Creator**<br><img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `dendritic` | Hydenix, dendritic pattern, no extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `dendritic-ext` | Hydenix, dendritic pattern, with extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `dendritic-ext-tack` | Hydenix, dendritic pattern, with extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `dendritic-tack` | Hydenix, dendritic pattern, no extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `deploy-rs` | Hydenix, remote deploys with deploy-rs, no extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `deploy-rs-ext` | Hydenix, remote deploys with deploy-rs, with extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `deploy-rs-ext-tack` | Hydenix, remote deploys with deploy-rs, with extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `deploy-rs-tack` | Hydenix, remote deploys with deploy-rs, no extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `flake` | Hydenix, plain flake, no extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `flake-ext` | Hydenix, plain flake, with extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `flake-ext-tack` | Hydenix, plain flake, with extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `flake-parts` | Hydenix, flake-parts, no extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `flake-parts-ext` | Hydenix, flake-parts, with extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `flake-parts-ext-tack` | Hydenix, flake-parts, with extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `flake-parts-tack` | Hydenix, flake-parts, no extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `flake-tack` | Hydenix, plain flake, no extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `minimal` | Hydenix starter configuration (minimal) | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) ⭐ **Creator**<br><img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `multi-host` | Hydenix, several machines in one flake, no extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `multi-host-ext` | Hydenix, several machines in one flake, with extensions, flake.lock | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `multi-host-ext-tack` | Hydenix, several machines in one flake, with extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
| `multi-host-tack` | Hydenix, several machines in one flake, no extensions, tack | <img src="https://github.com/ClementBobin.png?size=40" width="20" height="20" alt="@ClementBobin" /> [@ClementBobin](https://github.com/ClementBobin) |
<!-- templates-table:end -->

## Adding or changing a template

Everything except `default` and `minimal` is generated. Edit `scripts/gen_templates.py`, then:

```bash
python3 scripts/gen_templates.py
git add templates
```

To move the versions used by the `-tack` templates:

```bash
(cd scripts/tack && tack update)
python3 scripts/gen_templates.py
```

A hand-written template is just a new directory under `templates/` with its own `flake.nix`;
it is discovered automatically.

The table between the `templates-table` markers is bot-maintained.

## CI

`.github/workflows/ci.yml` checks that the generated templates match the generator and runs
`nix flake check --no-build` on each one (evaluation only).

<p align="center">
  <a href="https://github.com/Hydenix/templates/graphs/contributors"><img alt="contributors" src="https://shieldcn.dev/contributors/Hydenix/templates.svg?mode=dark" /></a>
</p>
