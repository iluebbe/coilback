#!/bin/bash
# pack_toolchain.sh RATTLE FOLDER packs the compiler that was bootstrapped from RATTLE_REV in the checkout RATTLE, and
# the licenses that Rattle's bootstrap/notices.sh collected next to it. It writes the hash to toolchain/pin.env, and
# prints the command that publishes both. The other coil libraries take the compiler from that release too.
set -euo pipefail
rattle=$(realpath "${1:?usage: pack_toolchain.sh RATTLE FOLDER}")
out=$(realpath -m "${2:?usage: pack_toolchain.sh RATTLE FOLDER}")
cd "$(dirname "$0")/.."
source toolchain/pin.env
compiler=$rattle/rattle/build/rattle
notices=$rattle/rattle/build/notices

[ "$(git -C "$rattle" rev-parse HEAD)" = "$RATTLE_REV" ] || { echo "error: $rattle isn't at $RATTLE_REV" >&2; exit 1; }
[ -s "$notices/README.md" ] || { echo "error: run bootstrap/notices.sh first, the licenses have to go with it" >&2; exit 1; }
mkdir -p "$out"
hash=$(sha256sum < "$compiler" | cut -d ' ' -f 1)
zstd --quiet --force -19 --threads=0 "$compiler" -o "$out/rattle.zst"
[ "$(zstd --decompress --quiet --stdout "$out/rattle.zst" | sha256sum | cut -d ' ' -f 1)" = "$hash" ]
tar --create --gzip --file "$out/notices.tar.gz" --sort=name --owner=0 --group=0 --numeric-owner --mtime=@0 -C "${notices%/*}" notices
sed -i "s/^RATTLE_SHA256=.*/RATTLE_SHA256=$hash/" toolchain/pin.env

release=$(basename "$(dirname "$RATTLE_URL")")
cat > "$out/notes.md" <<END
The compiler of [Rattle](https://github.com/anthropics/rattle), built from its commit [\`${RATTLE_REV:0:7}\`](https://github.com/anthropics/rattle/tree/$RATTLE_REV) with its own \`bootstrap.sh\`, and not changed. **This build is unofficial and not by Anthropic.** It is for x86-64 Linux with AVX2.

\`ci/install_toolchain.sh\` gets it and checks its hash. The SHA-256 of the unpacked file is \`$hash\`.

Rattle is under the Apache License 2.0. \`notices.tar.gz\` has its license, and those of everything else in the file.
END
echo "packed $(stat --format %s "$compiler") bytes into $(stat --format %s "$out/rattle.zst"), $hash"
echo "gh release create $release '$out/rattle.zst' '$out/notices.tar.gz' --title 'Compiler of Rattle ${RATTLE_REV:0:7} (unofficial build)' --notes-file '$out/notes.md'"
