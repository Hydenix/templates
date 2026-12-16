{
  description = "Hydenix, plain flake, with extensions, flake.lock";

  inputs = {
    hydenix.url = "github:Hydenix/shell";
    extra-pkgs.url = "github:Hydenix/extra-pkgs";
    wallbash.url = "github:Hydenix/wallbash";
    # nixpkgs, home-manager and nixos-hardware come with hydenix.
  };

  outputs =
    { hydenix, ... }@args:
    let
      # hydenix's inputs, overridden by anything declared above
      inputs = hydenix.lib.inputs // args;
    in
    let
      hydenixConfig = inputs.nixpkgs.lib.nixosSystem {
        system = "x86_64-linux";
        specialArgs = { inherit inputs; };
        modules = [ ./configuration.nix ];
      };
      vmConfig = inputs.hydenix.lib.vmConfig {
        inherit inputs;
        nixosConfiguration = hydenixConfig;
      };
    in
    {
      nixosConfigurations.hydenix = hydenixConfig;
      nixosConfigurations.default = hydenixConfig;
      packages.x86_64-linux.vm = vmConfig.config.system.build.vm;
    };
}
