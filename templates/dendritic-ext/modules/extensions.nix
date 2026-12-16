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
