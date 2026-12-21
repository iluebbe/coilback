# coilback

Hex and Base64 from [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648), written in [Rattle](https://github.com/anthropics/rattle), with contracts that say exactly what each function returns.

The name is a snake that coils back into place: decoding what was encoded gives back exactly what was there before. That is proved, and part of the contracts.

> [!WARNING]
> **Rattle proves every contract here, but Rattle itself is an unaudited research preview with known holes.** Its front end is trusted and not verified, and these specifications have had no independent review.

| Function | Promises |
|---|---|
| `hex::encode`, `base64::encode` | The result equals `encode` in [`specs/`](coilback/specs), and `decode` there gives back the bytes. Hex has two characters for each byte, and Base64 four for each three that are begun |
| `hex::decode`, `base64::decode` | The result equals `decode` there, which is `None` for every other input. Base64's takes nothing but what `encode` writes, and hex gives a byte for each two characters |
| `base64::encode_url`, `base64::decode_url` | The same with the alphabet of RFC 4648 that is safe in URLs and file names, `-` and `_` for `+` and `/`, and without the padding, as [`Base64Url`](coilback/specs/Base64Url.antt) says. `decode_url` refuses `=`, takes nothing but what `encode_url` writes, and gives its bytes back |

Hex is written in lower case, and read in both. Base64 is strict: it requires the padding, takes no line breaks, and refuses unused bits that aren't 0, so each value has exactly one encoding.

## To do

- [x] Prove the contracts of all functions
- [x] Prove that the specifications fit together: `decode (encode x) ≡ some x` for [Hex](coilback/proofs/HexLaws.antt) and [Base64](coilback/proofs/Base64Laws.antt), and that Base64's `decode` takes nothing but what `encode` writes
- [x] Plant the bugs of [`bugs.py`](tests/bugs.py), and require that the proofs refuse each ([`refused.py`](tests/refused.py))
- [x] State that round trip in the contracts of the code too, and how long the result is
- [x] Read and write the URL-safe alphabet too, without padding ([`UrlLaws`](coilback/proofs/UrlLaws.antt))
- [x] Publish the compiler as a [release](https://github.com/iluebbe/coilback/releases/tag/toolchain-3237c14), with [`pack_toolchain.sh`](ci/pack_toolchain.sh)

## Checks

`ci/verify.sh` runs the first four. GitHub [runs all five](.github/workflows/ci.yml) where its machine has enough memory for Rattle, and [`prove_locally.sh`](ci/prove_locally.sh) does on your own, and can show the result at the commit. [`logic.py`](tests/logic.py) needs no Rattle: it takes the contracts out, tests what is left as ordinary Rust, and plants bugs that the tests have to find.

1. [`check_policy.py`](ci/check_policy.py) refuses build files that skip proofs, assume axioms or call foreign code, and proofs that nothing checks.
2. `bazel build //...` checks the proofs.
3. `bazel test //...` runs the RFC's vectors.
4. [`differential.py`](tests/differential.py) compares the executable with Python's encoders. The proofs don't replace this, since Rattle's front end is trusted and not verified.
5. [`refused.py`](tests/refused.py) plants bugs in the source, and fails unless the proofs refuse each. `prove_locally.sh` and GitHub run it after the others, in their own copy, since it changes files.

## Using it

Rattle itself has no package registry. Copy the folder `coilback/` to your own Bazel workspace, and add `//coilback` to the `deps` of your crate. The build then checks the proofs on your side too.

## Building

You need x86-64 Linux with AVX2 and 16 GiB of memory.

```sh
ci/install_toolchain.sh ~/rattle   # gets Rattle, its compiler and Bazel, and writes user.bazelrc
ci/verify.sh
```

Rattle has no releases yet, so the compiler is [our build](https://github.com/iluebbe/coilback/releases/tag/toolchain-3237c14) of the commit in [`toolchain/pin.env`](toolchain/pin.env), which also has its hash. To trust nobody, [bootstrap it](https://github.com/anthropics/rattle/blob/main/rattle/README.md#building-from-source) yourself, in hours and with 32 GiB of memory, put it in `~/rattle/rattle/build/rattle`, and write its hash there.

## License

[Apache License 2.0](LICENSE), the same as Rattle. [`NOTICE`](NOTICE) says whose work this is. This project isn't by Anthropic.
