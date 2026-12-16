{
  description = "Hydenix flake templates - starter configurations for Hydenix/shell";

  # Only used by the `nix run` VM launcher; templates bring their own inputs.
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/release-26.05";

  outputs =
    { self, nixpkgs, ... }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};

      entries = builtins.readDir ./templates;
      names = builtins.filter (name: entries.${name} == "directory") (builtins.attrNames entries);

      mkTemplate = name: {
        inherit name;
        value = {
          path = ./templates/${name};
          # each template's own description, not the root one
          description = (import ./templates/${name}/flake.nix).description;
        };
      };

      vm = pkgs.writeShellApplication {
        name = "hydenix-template-vm";
        runtimeInputs = [
          pkgs.coreutils
          pkgs.git
        ];
        runtimeEnv.TEMPLATES = "${./templates}";
        text = builtins.readFile ./scripts/run-vm.sh;
      };

      app = args: {
        type = "app";
        program = "${pkgs.writeShellScript "run" ''exec ${vm}/bin/hydenix-template-vm ${args} "$@"''}";
        meta.description = "Run a Hydenix template in a VM";
      };
    in
    {
      templates = builtins.listToAttrs (map mkTemplate names);

      # `nix run .` takes a name as an argument; `nix run .#<template>` also works.
      apps.${system} =
        builtins.listToAttrs (
          map (name: {
            inherit name;
            value = app name;
          }) names
        )
        // {
          default = app "";
        };
    };
}
