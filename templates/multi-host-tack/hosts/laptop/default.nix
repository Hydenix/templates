{
  imports = [
    ./hardware-configuration.nix
    # inputs.nixos-hardware modules for this machine go here
  ];

  hydenix.hostname = "laptop";

  services.upower.enable = true; # battery status
}
