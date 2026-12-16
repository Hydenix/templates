{ ... }:

{
  imports = [
    # ./example.nix - add your modules here
  ];

  # home-manager options go here
  home.packages = [
    # pkgs.vscode - hydenix's vscode version
    # pkgs.userPkgs.vscode - your personal nixpkgs version
  ];

  # hydenix home-manager options go here
  hydenix.hm.enable = true;

  # Minimal preset: trim optional extras here.
  # Options: https://github.com/Hydenix/shell/blob/main/template/docs/options.md
}
