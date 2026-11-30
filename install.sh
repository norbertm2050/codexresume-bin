#!/bin/sh
set -eu

die() {
    printf '%s\n' "$*" >&2
    exit 1
}

[ "$#" -le 1 ] || die 'Usage: sh install.sh [release-tag]'
[ "$(uname -s)" = Linux ] || die 'This installer requires Linux.'
case $(uname -m) in
    x86_64) arch=x86_64 ;;
    aarch64|arm64) arch=aarch64 ;;
    *) die "Unsupported architecture: $(uname -m)" ;;
esac

release_base=https://github.com/norbertm2050/codexresume-bin/releases
if [ "$#" -eq 0 ]; then
    release_url=$release_base/latest/download
else
    case $1 in
        *[!a-zA-Z0-9.-]*|.*|*-|v) die "Invalid release tag: $1" ;;
        v[0-9]*) release_url=$release_base/download/$1 ;;
        *) die "Invalid release tag: $1" ;;
    esac
fi

asset=codexresume-linux-$arch.tar.gz
work=$(mktemp -d)
stage=
cleanup() {
    rm -f -- "$work/$asset" "$work/$asset.sha256" "$work/codexresume"
    rmdir -- "$work"
    if [ -n "$stage" ]; then
        rm -f -- "$stage"
    fi
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM

curl -fLsS --retry 3 "$release_url/$asset" -o "$work/$asset"
curl -fLsS --retry 3 "$release_url/$asset.sha256" -o "$work/$asset.sha256"
checksum=$(awk -v wanted="$asset" '$2 == wanted { print $1 }' "$work/$asset.sha256")
case $checksum in
    ''|*[!0123456789abcdefABCDEF]*) die 'Missing or malformed SHA-256 checksum.' ;;
esac
[ "${#checksum}" -eq 64 ] || die 'Malformed SHA-256 checksum.'
(cd "$work" && printf '%s  %s\n' "$checksum" "$asset" | sha256sum -c -)
tar -xOzf "$work/$asset" codexresume > "$work/codexresume"

bin_dir=${CODEXRESUME_INSTALL_DIR:-"$HOME/.local/bin"}
mkdir -p -- "$bin_dir"
stage=$(mktemp "$bin_dir/.codexresume.XXXXXX")
install -m 0755 -- "$work/codexresume" "$stage"
"$stage" --version
mv -fT -- "$stage" "$bin_dir/codexresume"
stage=
printf 'Installed %s\n' "$bin_dir/codexresume"
case :$PATH: in
    *:"$bin_dir":*) ;;
    *) printf 'Add %s to PATH, or run %s/codexresume directly.\n' "$bin_dir" "$bin_dir" ;;
esac
