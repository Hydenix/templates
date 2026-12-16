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
