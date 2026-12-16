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
