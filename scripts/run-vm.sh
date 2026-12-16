# Run a template in a VM. Wrapped by flake.nix, which sets $TEMPLATES.
usage() {
  cat <<EOF
Usage: nix run github:Hydenix/templates -- <template> [options]

Options:
  --host <name>   machine to boot, for multi-host templates (desktop, laptop)
  --build         build the VM but don't start it
  --list          list the templates
  -h, --help      show this help
EOF
}

list() {
  for dir in "$TEMPLATES"/*/; do basename "$dir"; done
}

template="" host="" build_only=0
while [ $# -gt 0 ]; do
  case "$1" in
    --host)
      [ $# -ge 2 ] || { echo "--host needs a name" >&2; exit 2; }
      host="$2"
      shift 2
      ;;
    --build) build_only=1; shift ;;
    --list) list; exit 0 ;;
    -h | --help) usage; exit 0 ;;
    -*) echo "unknown option: $1" >&2; usage >&2; exit 2 ;;
    *)
      [ -z "$template" ] || { echo "only one template at a time" >&2; exit 2; }
      template="$1"
      shift
      ;;
  esac
done

if [ -z "$template" ]; then
  usage
  echo
  echo "Templates:"
  list | sed 's/^/  /'
  exit 0
fi

# Only accept a name from the list, never a path.
if ! list | grep -Fx -- "$template" >/dev/null; then
  echo "no such template: $template (see --list)" >&2
  exit 2
fi

attr="vm"
if [ -n "$host" ]; then
  case "$template" in
    multi-host*) attr="vm-$host" ;;
    *) echo "--host only applies to multi-host templates" >&2; exit 2 ;;
  esac
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r "$TEMPLATES/$template/." "$work/"
chmod -R u+w "$work"

nix --extra-experimental-features "nix-command flakes" \
  build "path:$work#$attr" --out-link "$work/result"

if [ "$build_only" = 1 ]; then
  echo "built: $(readlink -f "$work/result")"
  exit 0
fi

# Keep the disk next to where you ran the command; delete it to start fresh.
export NIX_DISK_IMAGE="${NIX_DISK_IMAGE:-$PWD/$template${host:+-$host}.qcow2}"
"$work"/result/bin/run-*-vm
