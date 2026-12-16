{
  description = "Hydenix, remote deploys with deploy-rs, with extensions, flake.lock";

  inputs = {
    hydenix.url = "github:Hydenix/shell";
    deploy-rs.url = "github:serokell/deploy-rs";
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
