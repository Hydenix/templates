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
