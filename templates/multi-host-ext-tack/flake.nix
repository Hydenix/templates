{
  description = "Hydenix, several machines in one flake, with extensions, tack";

  # No flake inputs: versions are pinned by tack in .tack/.
  outputs =
    { self, ... }@args:
    let
      pins = (import ./.tack) { overrides = args.tackOverrides or { }; };
      # hydenix's own inputs (nixpkgs, home-manager, ...), overridden by your pins
      inputs = pins.hydenix.lib.inputs // pins // { inherit self; };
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
