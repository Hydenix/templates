#!/usr/bin/env python3
"""Write the generated templates under templates/.

Edit this file, not the generated templates, then run:  python3 scripts/gen_templates.py
`default` and `minimal` are written by hand and are not touched.
"""

from pathlib import Path
import json
import shutil

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
TACK = ROOT / "scripts" / "tack" / ".tack"

LAYOUTS = {
    "flake": "plain flake",
    "flake-parts": "flake-parts",
    "dendritic": "dendritic pattern",
    "deploy-rs": "remote deploys with deploy-rs",
    "multi-host": "several machines in one flake",
}

# input name -> (url, which templates use it)
INPUTS = {
    "hydenix": "github:Hydenix/shell",
    "flake-parts": "github:hercules-ci/flake-parts",
    "import-tree": "github:denful/import-tree",
    "deploy-rs": "github:serokell/deploy-rs",
    "extra-pkgs": "github:Hydenix/extra-pkgs",
    "wallbash": "github:Hydenix/wallbash",
}


def input_names(layout, ext):
    names = ["hydenix"]
    if layout in ("flake-parts", "dendritic"):
        names.append("flake-parts")
    if layout == "dendritic":
        names.append("import-tree")
    if layout == "deploy-rs":
        names.append("deploy-rs")
    if ext:
        names += ["extra-pkgs", "wallbash"]
    return names


def fill(text, **values):
    for key, value in values.items():
        text = text.replace(f"@{key}@", value)
    return text


def indent(text, n):
    return "\n".join(" " * n + line if line else "" for line in text.split("\n"))


# ---------------------------------------------------------------- shared files

HARDWARE = """\
# PLACEHOLDER so that the template evaluates and the VM builds.
# Before installing on real hardware, replace this file:
#   sudo nixos-generate-config --show-hardware-config > @path@
{
  fileSystems."/" = {
    device = "/dev/null";
    fsType = "ext4";
  };
  boot.loader.grub.device = "/dev/null";
}
"""

SYSTEM_MODULE = """\
{ ... }:

{
  environment.systemPackages = [
    # pkgs.vscode - hydenix's vscode version
    # pkgs.userPkgs.vscode - your personal nixpkgs version
  ];
}
"""

HM_MODULE = """\
{ ... }:

{
  # hydenix options: https://github.com/Hydenix/shell/blob/main/template/docs/options.md
  hydenix.hm.enable = true;
}
"""

EXT_MODULE = """\
# Optional hydenix extensions. Remove what you don't want.
{ inputs, ... }:

{
  imports = [
    inputs.extra-pkgs.homeModules.default
    inputs.wallbash.homeModules.default
  ];

  hydenix.extensions = {
    browser.clients = [ "firefox" ];
    comma.enable = true;
    git = {
      enable = true;
      # name = "Your Name";
      # email = "you@example.com";
    };

    terminal-emulators = {
      enable = true;
      terminals = [ "kitty" ];
    };
    zed.enable = true;
  };
}
"""

# Settings every host shares. `@host@` and `@imports@` differ per layout.
SYSTEM_SETTINGS = """\
home-manager = {
  useGlobalPkgs = true;
  useUserPackages = true;
  extraSpecialArgs = { inherit inputs; };
  # Change "hydenix" to your user name, here and in users.users below.
  users."hydenix".imports = [
    inputs.hydenix.homeModules.default
@hm@
  ];
};

users.users.hydenix = {
  isNormalUser = true;
  initialPassword = "hydenix"; # change it after first login with `passwd`
  extraGroups = [
    "wheel"
    "networkmanager"
    "video"
  ];
  shell = pkgs.zsh;
};

hydenix = {
  enable = true;
@host@  timezone = "America/Vancouver"; # change me
  locale = "en_CA.UTF-8"; # change me
};

system.stateVersion = "26.05";"""


def settings(host, hm):
    line = f"  hostname = {host};\n" if host else ""
    return fill(SYSTEM_SETTINGS, host=line, hm=indent("\n".join(hm), 4))


def configuration(args, imports, host, hm):
    return (
        f"{args}:\n\n{{\n  imports = [\n"
        + indent("\n".join(["inputs.home-manager.nixosModules.home-manager",
                            "inputs.hydenix.nixosModules.default"] + imports), 4)
        + "\n  ];\n\n"
        + indent(settings(host, hm), 2)
        + "\n}\n"
    )


def modules_tree(ext, base="modules"):
    files = {f"{base}/system/default.nix": SYSTEM_MODULE, f"{base}/hm/default.nix": HM_MODULE}
    if ext:
        files[f"{base}/hm/extensions.nix"] = EXT_MODULE
    return files


def hm_imports(ext, base="./modules"):
    return [f"{base}/hm"] + ([f"{base}/hm/extensions.nix"] if ext else [])


# ---------------------------------------------------------------- flake.nix

def flake(desc, layout, ext, tack, body):
    """Wrap `body` (an expression using `inputs`) for flake.lock or tack."""
    if tack:
        return fill("""\
{
  description = "@desc@";

  # No flake inputs: versions are pinned by tack in .tack/.
  outputs =
    { self, ... }@args:
    let
      pins = (import ./.tack) { overrides = args.tackOverrides or { }; };
      # hydenix's own inputs (nixpkgs, home-manager, ...), overridden by your pins
      inputs = pins.hydenix.lib.inputs // pins // { inherit self; };
    in
@body@;
}
""", desc=desc, body=indent(body, 4))

    lines = "\n".join(f'    {n}.url = "{INPUTS[n]}";' for n in input_names(layout, ext))
    return fill("""\
{
  description = "@desc@";

  inputs = {
@lines@
    # nixpkgs, home-manager and nixos-hardware come with hydenix.
  };

  outputs =
    { hydenix, ... }@args:
    let
      # hydenix's inputs, overridden by anything declared above
      inputs = hydenix.lib.inputs // args;
    in
@body@;
}
""", desc=desc, lines=lines, body=indent(body, 4))


PLAIN_BODY = """\
let
  hydenixConfig = inputs.nixpkgs.lib.nixosSystem {
    system = "x86_64-linux";
    specialArgs = { inherit inputs; };
    modules = [ ./configuration.nix ];
  };
  vmConfig = inputs.hydenix.lib.vmConfig {
    inherit inputs;
    nixosConfiguration = hydenixConfig;
  };
in
{
  nixosConfigurations.hydenix = hydenixConfig;
  nixosConfigurations.default = hydenixConfig;
  packages.x86_64-linux.vm = vmConfig.config.system.build.vm;
}"""

DEPLOY_BODY = """\
let
  system = "x86_64-linux";
  hydenixConfig = inputs.nixpkgs.lib.nixosSystem {
    inherit system;
    specialArgs = { inherit inputs; };
    modules = [
      ./configuration.nix
      ./deploy-target.nix
    ];
  };
  vmConfig = inputs.hydenix.lib.vmConfig {
    inherit inputs;
    nixosConfiguration = hydenixConfig;
  };
in
{
  nixosConfigurations.hydenix = hydenixConfig;
  nixosConfigurations.default = hydenixConfig;
  packages.${system}.vm = vmConfig.config.system.build.vm;

  deploy.nodes.hydenix = {
    hostname = "hydenix.local"; # change me: address of the target machine
    sshUser = "hydenix";
    interactiveSudo = true; # asks for the sudo password
    profiles.system = {
      user = "root";
      path = inputs.deploy-rs.lib.${system}.activate.nixos hydenixConfig;
    };
  };

  checks.${system} = inputs.deploy-rs.lib.${system}.deployChecks inputs.self.deploy;
}"""

DEPLOY_TARGET = """\
# What the target needs so that deploy-rs can reach it.
{
  services.openssh.enable = true;
  nix.settings.trusted-users = [
    "root"
    "@wheel"
  ];
  # Add your key:
  # users.users.hydenix.openssh.authorizedKeys.keys = [ "ssh-ed25519 AAAA..." ];
}
"""

MULTI_BODY = """\
let
  mkHost =
    name:
    inputs.nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      specialArgs = { inherit inputs; };
      modules = [
        ./hosts/common.nix
        ./hosts/${name}
      ];
    };

  # One directory under ./hosts per machine.
  hosts = inputs.nixpkgs.lib.genAttrs [ "desktop" "laptop" ] mkHost;

  vms = builtins.mapAttrs (
    _: host:
    (inputs.hydenix.lib.vmConfig {
      inherit inputs;
      nixosConfiguration = host;
    }).config.system.build.vm
  ) hosts;
in
{
  nixosConfigurations = hosts;
  packages.x86_64-linux = {
    vm = vms.desktop;
    vm-desktop = vms.desktop;
    vm-laptop = vms.laptop;
  };
}"""

PARTS_BODY = """\
inputs.flake-parts.lib.mkFlake { inherit inputs; } {
  systems = [ "x86_64-linux" ];
  imports = [
    ./parts/hosts.nix
    ./parts/vm.nix
  ];
}"""

PARTS_HOSTS = """\
{ inputs, ... }:
{
  flake.nixosConfigurations = rec {
    hydenix = inputs.nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      specialArgs = { inherit inputs; };
      modules = [ ../configuration.nix ];
    };
    default = hydenix;
  };
}
"""

PARTS_VM = """\
{ inputs, self, ... }:
{
  perSystem = _: {
    packages.vm =
      (inputs.hydenix.lib.vmConfig {
        inherit inputs;
        nixosConfiguration = self.nixosConfigurations.hydenix;
      }).config.system.build.vm;
  };
}
"""

DENDRITIC_BODY = """\
# Every file under ./modules is a flake-parts module; no manual imports.
# Paths containing "/_" are skipped.
inputs.flake-parts.lib.mkFlake { inherit inputs; } (inputs.import-tree ./modules)"""

D_PARTS = """\
{ inputs, ... }:
{
  # Provides `flake.modules.<class>.<name>`.
  imports = [ inputs.flake-parts.flakeModules.modules ];
  systems = [ "x86_64-linux" ];
}
"""

D_DESKTOP = """\
# One feature, one file: the system and user parts of the desktop live together.
{ inputs, ... }:
{
  flake.modules.nixos.desktop = {
    imports = [ inputs.hydenix.nixosModules.default ];
    hydenix.enable = true;
  };

  flake.modules.homeManager.desktop = {
    imports = [ inputs.hydenix.homeModules.default ];
    # options: https://github.com/Hydenix/shell/blob/main/template/docs/options.md
    hydenix.hm.enable = true;
  };
}
"""

D_USER = """\
{ inputs, self, ... }:
{
  flake.modules.nixos.user =
    { pkgs, ... }:
    {
      imports = [ inputs.home-manager.nixosModules.home-manager ];

      home-manager = {
        useGlobalPkgs = true;
        useUserPackages = true;
        extraSpecialArgs = { inherit inputs; };
        # Change "hydenix" to your user name, here and in users.users below.
        users."hydenix".imports = [
@hm@
        ];
      };

      users.users.hydenix = {
        isNormalUser = true;
        initialPassword = "hydenix"; # change it after first login with `passwd`
        extraGroups = [
          "wheel"
          "networkmanager"
          "video"
        ];
        shell = pkgs.zsh;
      };
    };
}
"""

D_EXT = """\
# Optional hydenix extensions. Delete this file and its line in user.nix to drop them.
{ inputs, ... }:
{
  flake.modules.homeManager.extensions = {
    imports = [
      inputs.extra-pkgs.homeModules.default
      inputs.wallbash.homeModules.default
    ];

    hydenix.extensions = {
      browser.clients = [ "firefox" ];
      comma.enable = true;
      git.enable = true;
      terminal-emulators = {
        enable = true;
        terminals = [ "kitty" ];
      };
      zed.enable = true;
    };
  };
}
"""

D_HOST = """\
{ inputs, self, ... }:
{
  flake.nixosConfigurations = rec {
    hydenix = inputs.nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      specialArgs = { inherit inputs; };
      modules = [
        self.modules.nixos.desktop
        self.modules.nixos.user
        ./_hardware-configuration.nix
        {
          hydenix = {
            hostname = "hydenix";
            timezone = "America/Vancouver"; # change me
            locale = "en_CA.UTF-8"; # change me
          };
          system.stateVersion = "26.05";
        }
      ];
    };
    default = hydenix;
  };
}
"""


def files_for(layout, ext):
    """Every file of one template except flake.nix, and the flake body."""
    if layout == "dendritic":
        hm = ["self.modules.homeManager.desktop"]
        if ext:
            hm.append("self.modules.homeManager.extensions")
        files = {
            "modules/parts.nix": D_PARTS,
            "modules/desktop.nix": D_DESKTOP,
            "modules/user.nix": fill(D_USER, hm=indent("\n".join(hm), 10)),
            "modules/vm.nix": PARTS_VM,
            "modules/hosts/hydenix/default.nix": D_HOST,
            "modules/hosts/hydenix/_hardware-configuration.nix":
                fill(HARDWARE, path="modules/hosts/hydenix/_hardware-configuration.nix"),
        }
        if ext:
            files["modules/extensions.nix"] = D_EXT
        return files, DENDRITIC_BODY

    files = modules_tree(ext)
    if layout == "multi-host":
        files["hosts/common.nix"] = configuration(
            "{\n  inputs,\n  pkgs,\n  ...\n}",
            ["../modules/system"],
            None,  # each host sets its own
            hm_imports(ext, "../modules"),
        )
        for host in ("desktop", "laptop"):
            extra = "" if host == "desktop" else "\n  services.upower.enable = true; # battery status\n"
            files[f"hosts/{host}/default.nix"] = (
                "{\n  imports = [\n    ./hardware-configuration.nix\n"
                "    # inputs.nixos-hardware modules for this machine go here\n  ];\n\n"
                f'  hydenix.hostname = "{host}";\n{extra}}}\n'
            )
            files[f"hosts/{host}/hardware-configuration.nix"] = fill(
                HARDWARE, path=f"hosts/{host}/hardware-configuration.nix")
        return files, MULTI_BODY

    files["configuration.nix"] = configuration(
        "{\n  inputs,\n  pkgs,\n  ...\n}",
        ["./modules/system", "./hardware-configuration.nix"],
        '"hydenix"',
        hm_imports(ext),
    )
    files["hardware-configuration.nix"] = fill(HARDWARE, path="hardware-configuration.nix")
    if layout == "flake-parts":
        files["parts/hosts.nix"] = PARTS_HOSTS
        files["parts/vm.nix"] = PARTS_VM
        return files, PARTS_BODY
    if layout == "deploy-rs":
        files["deploy-target.nix"] = DEPLOY_TARGET
        return files, DEPLOY_BODY
    return files, PLAIN_BODY


def readme(name, desc, layout, tack):
    lines = [f"# {name}", "", desc + ".", "", "## Use", "", "```sh",
             f"nix flake init -t github:Hydenix/templates#{name}",
             "git init && git add .   # flakes only see tracked files",
             "```", "", "Try it in a VM before installing:", "", "```sh",
             f"nix run github:Hydenix/templates -- {name}", "```", "",
             "Then change the user, timezone and locale, replace the placeholder hardware configuration, and:", ""]
    if layout == "deploy-rs":
        lines += ["```sh", "# set `hostname` in flake.nix and your SSH key in deploy-target.nix",
                  "nix run github:serokell/deploy-rs -- .#hydenix", "```"]
    elif layout == "multi-host":
        lines += ["```sh", "sudo nixos-rebuild switch --flake .#desktop   # or .#laptop", "```", "",
                  "To add a machine, create `hosts/<name>/` and add its name in `flake.nix`."]
    else:
        lines += ["```sh", "sudo nixos-rebuild switch --flake .#hydenix", "```"]
    lines += ["", "## Updating", ""]
    lines += (["Versions are pinned by tack in `.tack/`.", "", "```sh", "tack update", "```"] if tack
              else ["`flake.lock` is created on the first build. Commit it to keep those versions.",
                    "", "```sh", "nix flake update", "```"])
    return "\n".join(lines) + "\n"


def write_tack(target, names):
    lock = json.loads((TACK / "pins.lock.json").read_text())
    out = target / ".tack"
    out.mkdir(parents=True)
    shutil.copy(TACK / "default.nix", out / "default.nix")
    toml = "# tack update          move every pin\n# tack update <name>   move one\n"
    toml += "".join(f'\n[inputs.{n}]\nurl = "{INPUTS[n]}"\n' for n in names)
    (out / "pins.toml").write_text(toml)
    (out / "pins.lock.json").write_text(json.dumps({n: lock[n] for n in sorted(names)}, indent=2) + "\n")


def main():
    for layout, label in LAYOUTS.items():
        for ext in (False, True):
            for tack in (False, True):
                name = layout + ("-ext" if ext else "") + ("-tack" if tack else "")
                desc = f"Hydenix, {label}, {'with' if ext else 'no'} extensions, {'tack' if tack else 'flake.lock'}"
                files, body = files_for(layout, ext)
                files["flake.nix"] = flake(desc, layout, ext, tack, body)
                files["README.md"] = readme(name, desc, layout, tack)
                target = TEMPLATES / name
                shutil.rmtree(target, ignore_errors=True)
                for path, text in files.items():
                    (target / path).parent.mkdir(parents=True, exist_ok=True)
                    (target / path).write_text(text)
                if tack:
                    write_tack(target, input_names(layout, ext))
                print(name)


if __name__ == "__main__":
    main()
