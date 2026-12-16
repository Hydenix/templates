{
  description = "Hydenix, plain flake, with extensions, tack";

  # No flake inputs: versions are pinned by tack in .tack/.
  outputs =
    { self, ... }@args:
    let
      pins = (import ./.tack) { overrides = args.tackOverrides or { }; };
      # hydenix's own inputs (nixpkgs, home-manager, ...), overridden by your pins
      inputs = pins.hydenix.lib.inputs // pins // { inherit self; };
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
