{ inputs, self, ... }:
{
  perSystem = _: {
    packages.vm =
      (inputs.hydenix.lib.vmConfig {
        inherit inputs;
        nixosConfiguration = self.nixosConfigurations.hydenix;
      }).config.system.build.vm;
  };
}
