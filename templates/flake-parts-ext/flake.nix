{
  description = "Hydenix, flake-parts, with extensions, flake.lock";

  inputs = {
    hydenix.url = "github:Hydenix/shell";
    flake-parts.url = "github:hercules-ci/flake-parts";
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
    inputs.flake-parts.lib.mkFlake { inherit inputs; } {
      systems = [ "x86_64-linux" ];
      imports = [
        ./parts/hosts.nix
        ./parts/vm.nix
      ];
    };
}
