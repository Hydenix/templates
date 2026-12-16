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
