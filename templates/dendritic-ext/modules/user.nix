{ inputs, self, ... }:
{
  flake.modules.nixos.user =
    { pkgs, ... }:
    {
      imports = [ inputs.home-manager.nixosModules.home-manager ];

      home-manager = {
        useGlobalPkgs = true;
        useUserPackages = true;
        extraSpecialArgs = { inherit inputs; };
        # Change "hydenix" to your user name, here and in users.users below.
        users."hydenix".imports = [
          self.modules.homeManager.desktop
          self.modules.homeManager.extensions
        ];
      };

      users.users.hydenix = {
        isNormalUser = true;
        initialPassword = "hydenix"; # change it after first login with `passwd`
        extraGroups = [
          "wheel"
          "networkmanager"
          "video"
        ];
        shell = pkgs.zsh;
      };
    };
}
