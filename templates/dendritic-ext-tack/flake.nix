{
  description = "Hydenix, dendritic pattern, with extensions, tack";

  # No flake inputs: versions are pinned by tack in .tack/.
  outputs =
    { self, ... }@args:
    let
      pins = (import ./.tack) { overrides = args.tackOverrides or { }; };
      # hydenix's own inputs (nixpkgs, home-manager, ...), overridden by your pins
      inputs = pins.hydenix.lib.inputs // pins // { inherit self; };
    in
    # Every file under ./modules is a flake-parts module; no manual imports.
    # Paths containing "/_" are skipped.
    inputs.flake-parts.lib.mkFlake { inherit inputs; } (inputs.import-tree ./modules);
}
