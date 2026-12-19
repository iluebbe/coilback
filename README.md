# coilback

Hex and Base64 from [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648), written in [Rattle](https://github.com/anthropics/rattle), with contracts that say exactly what each function returns.

The name is a snake that coils back into place: decoding what was encoded gives back exactly what was there before. That is proved, and part of the contracts.

> [!WARNING]
> **Rattle proves every contract here, but Rattle itself is an unaudited research preview with known holes.** Its front end is trusted and not verified, and these specifications have had no independent review.

| Function | Promises |
|---|---|
| `hex::encode`, `base64::encode` | The result equals `encode` in [`specs/`](coilback/specs), and `decode` there gives back the bytes |
| `hex::decode`, `base64::decode` | The result equals `decode` there, which is `None` for every other input. Base64's takes nothing but what `encode` writes |

Hex is written in lower case, and read in both. Base64 is strict: it requires the padding, takes no line breaks, and refuses unused bits that aren't 0, so each value has exactly one encoding.

## To do

- [x] Prove the contracts of all functions
- [x] Prove that the specifications fit together: `decode (encode x) ≡ some x` for [Hex](coilback/proofs/HexLaws.antt) and [Base64](coilback/proofs/Base64Laws.antt), and that Base64's `decode` takes nothing but what `encode` writes
- [x] Plant the bugs of [`bugs.py`](tests/bugs.py), and require that the proofs refuse each ([`refused.py`](tests/refused.py))
- [x] State that round trip in the contracts of the code too
- [ ] Publish the compiler as a release, with [`pack_toolchain.sh`](ci/pack_toolchain.sh). Its hash is in [`toolchain/pin.env`](toolchain/pin.env), but for now you have to build it yourself.

## Checks

`ci/verify.sh` runs the first four. GitHub's machines are too small for Rattle while this repository is private, so [`prove_locally.sh`](ci/prove_locally.sh) runs it on your own, and can show the result at the commit. [`logic.py`](tests/logic.py) needs no Rattle: it takes the contracts out, tests what is left as ordinary Rust, and plants bugs that the tests have to find.

1. [`check_policy.py`](ci/check_policy.py) refuses build files that skip proofs, assume axioms or call foreign code, and proofs that nothing checks.
2. `bazel build //...` checks the proofs.
3. `bazel test //...` runs the RFC's vectors.
4. [`differential.py`](tests/differential.py) compares the executable with Python's encoders. The proofs don't replace this, since Rattle's front end is trusted and not verified.
5. [`refused.py`](tests/refused.py) plants bugs in the source, and fails unless the proofs refuse each. `prove_locally.sh` and GitHub run it after the others, in their own copy, since it changes files.

## Building

You need x86-64 Linux with AVX2 and 16 GiB of memory, and Rattle at the commit in `toolchain/pin.env`.

```sh
ci/install_toolchain.sh ~/rattle   # writes user.bazelrc
ci/verify.sh
```

Without a release, [bootstrap the compiler](https://github.com/anthropics/rattle/blob/main/rattle/README.md#building-from-source) first, which takes hours and 32 GiB of memory.

## License

[Apache License 2.0](LICENSE), the same as Rattle.
