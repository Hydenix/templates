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

  # Minimal preset - trim optional extras
  hydenix.hm.social.enable = false; # discord / telegram / vesktop bundle
  hydenix.hm.comma.enable = false; # nix-index comma integration
  # Add more overrides below as needed - full option list in ./docs/options.md
}
