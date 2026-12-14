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
      # trim one trailing newline, if present
      descriptionOf =
        name:
        let
          raw = readFile (self + "/templates/${name}/description.txt");
          len = stringLength raw;
        in
        if len > 0 && substring (len - 1) 1 raw == "\n" then substring 0 (len - 1) raw else raw;
    in
    {
      templates = mapAttrs (
        name: _:
        let path = self + "/templates/${name}";
        in {
          inherit path;
          description = descriptionOf name;
        }
      ) onlyDirs;
    };
}
