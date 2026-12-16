{
  description = "Hydenix, flake-parts, with extensions, tack";

  # No flake inputs: versions are pinned by tack in .tack/.
  outputs =
    { self, ... }@args:
    let
      pins = (import ./.tack) { overrides = args.tackOverrides or { }; };
      # hydenix's own inputs (nixpkgs, home-manager, ...), overridden by your pins
      inputs = pins.hydenix.lib.inputs // pins // { inherit self; };
    in
    inputs.flake-parts.lib.mkFlake { inherit inputs; } {
      systems = [ "x86_64-linux" ];
      imports = [
        ./parts/hosts.nix
        ./parts/vm.nix
      ];
    };
}
