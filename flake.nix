{
  description = "Hydenix flake templates - starter configurations for Hydenix/shell";

  outputs =
    { self, ... }:
    let
      inherit (builtins)
        readDir
        attrNames
        filter
        removeAttrs
        mapAttrs
        readFile
        substring
        stringLength
        ;
      entries = readDir (self + "/templates");
      # keep directories only (drops stray files like editor leftovers)
      onlyDirs = removeAttrs entries (
        filter (name: entries.${name} != "directory") (attrNames entries)
      );
    in
    {
      templates = mapAttrs (
        name: _:
        {
          path = self + "/templates/${name}";
          description = self.description;
        }
      ) onlyDirs;
    }
}
