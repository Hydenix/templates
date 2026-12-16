# PLACEHOLDER so that the template evaluates and the VM builds.
# Before installing on real hardware, replace this file:
#   sudo nixos-generate-config --show-hardware-config > hosts/desktop/hardware-configuration.nix
{
  fileSystems."/" = {
    device = "/dev/null";
    fsType = "ext4";
  };
  boot.loader.grub.device = "/dev/null";
}
