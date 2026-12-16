{
  description = "Hydenix, dendritic pattern, with extensions, flake.lock";

  inputs = {
    hydenix.url = "github:Hydenix/shell";
    flake-parts.url = "github:hercules-ci/flake-parts";
    import-tree.url = "github:denful/import-tree";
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
    # Every file under ./modules is a flake-parts module; no manual imports.
    # Paths containing "/_" are skipped.
    inputs.flake-parts.lib.mkFlake { inherit inputs; } (inputs.import-tree ./modules);
}
