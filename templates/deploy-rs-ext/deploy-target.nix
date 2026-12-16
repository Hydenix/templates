# What the target needs so that deploy-rs can reach it.
{
  services.openssh.enable = true;
  nix.settings.trusted-users = [
    "root"
    "@wheel"
  ];
  # Add your key:
  # users.users.hydenix.openssh.authorizedKeys.keys = [ "ssh-ed25519 AAAA..." ];
}
