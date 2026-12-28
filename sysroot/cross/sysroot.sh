sudo apt update && sudo apt install -y clang lld llvm symlinks qemu-user-binfmt binfmt-support

SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" &> /dev/null && pwd)
SYSROOT=$(pwd)/musl

# Build the SYSROOT
sudo podman build --platform "$TARGET_PLATFORM" -t ahqrt-sysroot:latest $SCRIPT_DIR
ahqsysroot=$(sudo podman create --platform "$TARGET_PLATFORM" ahqrt-sysroot:latest)
sudo podman export $ahqsysroot -o $HOME/sysroot.tar.gz
sudo podman rm $ahqsysroot

# Extract sysroot
rm -rf $SYSROOT || true
mkdir $SYSROOT || true

tar -xf $HOME/sysroot.tar.gz -C $SYSROOT

python3 "$(pwd)/sysroot/fix_sysroots.py" "$SYSROOT"
sudo chown -R $(whoami):$(whoami) $SYSROOT

tar -czf "sysroot_$TRIPLE.tar.gz" -C "$(pwd)/musl" .
