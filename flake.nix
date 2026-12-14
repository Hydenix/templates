{
  description = "Hydenix flake templates - starter configurations for Hydenix/shell";

  outputs = { self, ... }:
    let
      entries = builtins.readDir ./templates;

      dirs = builtins.filter
        (name: entries.${name} == "directory")
        (builtins.attrNames entries);

      mkTemplate = name: {
        inherit name;
        value = {
          path = ./templates/${name};
          # each template's own description, not the root one
          description = (import ./templates/${name}/flake.nix).description;
        };
      };
    in
    {
      templates = builtins.listToAttrs (map mkTemplate dirs);
    };
}