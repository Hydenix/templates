# PLACEHOLDER so that the template evaluates and the VM builds.
# Before installing on real hardware, replace this file:
#   sudo nixos-generate-config --show-hardware-config > modules/hosts/hydenix/_hardware-configuration.nix
{
  fileSystems."/" = {
    device = "/dev/null";
    fsType = "ext4";
  };
  boot.loader.grub.device = "/dev/null";
}
