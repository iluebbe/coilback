# coilback

Hex and Base64 from [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648), written in [Rattle](https://github.com/anthropics/rattle), with contracts that say exactly what each function returns.

The name is a snake that coils back into place: decoding what was encoded has to give back exactly what was there before. That is the theorem this library is after.

> [!WARNING]
> **The proofs are not finished, and nothing here has been checked by Rattle yet.** So far only the logic is tested, as ordinary Rust. Rattle itself is an unaudited research preview with known holes.

| Function | Promises |
|---|---|
| `hex::encode`, `base64::encode` | The result equals `encode` in [`specs/`](coilback/specs) |
| `hex::decode`, `base64::decode` | The result equals `decode` there, and is `None` for every other input |

Hex is written in lower case, and read in both. Base64 is strict: it requires the padding, takes no line breaks, and refuses unused bits that aren't 0, so each value has exactly one encoding.

## To do

- [ ] Prove the contracts
- [ ] Prove `decode (encode x) ≡ Some x`, and for Base64 that `decode` takes nothing but what `encode` writes
- [ ] Pin the compiler's hash in [`toolchain/pin.env`](toolchain/pin.env) and publish it as a release. Until then CI fails.
- [ ] Plant bugs each night, and require that the proofs refuse them

## Checks

`ci/verify.sh` runs them all, here as in CI.

1. [`check_policy.py`](ci/check_policy.py) refuses build files that skip proofs, assume axioms or call foreign code.
2. `bazel build //...` checks the proofs.
3. `bazel test //...` runs the RFC's vectors.
4. [`differential.py`](tests/differential.py) compares the executable with Python's encoders. The proofs don't replace this, since Rattle's front end is trusted and not verified.

## Building

You need x86-64 Linux with AVX2 and 16 GiB of memory, and Rattle at the commit in `toolchain/pin.env`. Once that file has the compiler's hash:

```sh
ci/install_toolchain.sh ~/rattle   # writes user.bazelrc
ci/verify.sh
```

Without a release, [bootstrap the compiler](https://github.com/anthropics/rattle/blob/main/rattle/README.md#building-from-source) first, which takes hours and 32 GiB of memory.

## License

[Apache License 2.0](LICENSE), the same as Rattle.
