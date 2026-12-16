{
  inputs,
  pkgs,
  ...
}:

{
  imports = [
    inputs.home-manager.nixosModules.home-manager
    inputs.hydenix.nixosModules.default
    ./modules/system
    ./hardware-configuration.nix
  ];

  home-manager = {
    useGlobalPkgs = true;
    useUserPackages = true;
    extraSpecialArgs = { inherit inputs; };
    # Change "hydenix" to your user name, here and in users.users below.
    users."hydenix".imports = [
      inputs.hydenix.homeModules.default
      ./modules/hm
      ./modules/hm/extensions.nix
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
    hostname = "hydenix";
    timezone = "America/Vancouver"; # change me
    locale = "en_CA.UTF-8"; # change me
  };

  system.stateVersion = "26.05";
}
