{
  description = "Hydenix, remote deploys with deploy-rs, with extensions, tack";

  # No flake inputs: versions are pinned by tack in .tack/.
  outputs =
    { self, ... }@args:
    let
      pins = (import ./.tack) { overrides = args.tackOverrides or { }; };
      # hydenix's own inputs (nixpkgs, home-manager, ...), overridden by your pins
      inputs = pins.hydenix.lib.inputs // pins // { inherit self; };
    in
    let
      system = "x86_64-linux";
      hydenixConfig = inputs.nixpkgs.lib.nixosSystem {
        inherit system;
        specialArgs = { inherit inputs; };
        modules = [
          ./configuration.nix
          ./deploy-target.nix
        ];
      };
      vmConfig = inputs.hydenix.lib.vmConfig {
        inherit inputs;
        nixosConfiguration = hydenixConfig;
      };
    in
    {
      nixosConfigurations.hydenix = hydenixConfig;
      nixosConfigurations.default = hydenixConfig;
      packages.${system}.vm = vmConfig.config.system.build.vm;

      deploy.nodes.hydenix = {
        hostname = "hydenix.local"; # change me: address of the target machine
        sshUser = "hydenix";
        interactiveSudo = true; # asks for the sudo password
        profiles.system = {
          user = "root";
          path = inputs.deploy-rs.lib.${system}.activate.nixos hydenixConfig;
        };
      };

      checks.${system} = inputs.deploy-rs.lib.${system}.deployChecks inputs.self.deploy;
    };
}
