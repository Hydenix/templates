{
  description = "Hydenix, several machines in one flake, with extensions, flake.lock";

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
      mkHost =
        name:
        inputs.nixpkgs.lib.nixosSystem {
          system = "x86_64-linux";
          specialArgs = { inherit inputs; };
          modules = [
            ./hosts/common.nix
            ./hosts/${name}
          ];
        };

      # One directory under ./hosts per machine.
      hosts = inputs.nixpkgs.lib.genAttrs [ "desktop" "laptop" ] mkHost;

      vms = builtins.mapAttrs (
        _: host:
        (inputs.hydenix.lib.vmConfig {
          inherit inputs;
          nixosConfiguration = host;
        }).config.system.build.vm
      ) hosts;
    in
    {
      nixosConfigurations = hosts;
      packages.x86_64-linux = {
        vm = vms.desktop;
        vm-desktop = vms.desktop;
        vm-laptop = vms.laptop;
      };
    };
}
