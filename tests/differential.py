#!/usr/bin/env python3
"""Compares the built program with Python's own encoders, which share no code with it.

The proofs are about MIR, and the front end that writes MIR is trusted. So this tests the executable.
"""

import argparse
import base64
import binascii
import random
import struct
import subprocess
import sys

HEX_ENCODE, HEX_DECODE, BASE64_ENCODE, BASE64_DECODE = range(4)
NAMES = ["hex encode", "hex decode", "base64 encode", "base64 decode"]
ALPHABET = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def expected(operation, data):
    if operation == HEX_ENCODE:
        return binascii.hexlify(data)
    if operation == BASE64_ENCODE:
        return base64.b64encode(data)
    try:
        if operation == HEX_DECODE:
            return binascii.unhexlify(data)
        decoded = base64.b64decode(data, validate=True)
    except binascii.Error:
        return None
    # Python ignores the unused bits of the last digit. Strict decoding takes only what encoding writes.
    return decoded if base64.b64encode(decoded) == data else None


def fixed_cases():
    """Every input of up to two bytes, and every last group's third and second digit."""
    yield from ((operation, b"") for operation in range(4))
    for first in range(256):
        for operation in range(4):
            yield operation, bytes([first])
        for second in range(256):
            for operation in range(4):
                yield operation, bytes([first, second])
            yield BASE64_DECODE, b"Zm9v" + bytes([first, second]) + b"=="
            yield BASE64_DECODE, b"Z" + bytes([first, second]) + b"="


def random_cases(source, count):
    for _ in range(count):
        data = source.randbytes(source.choice([source.randrange(8), source.randrange(200)]))
        yield HEX_ENCODE, data
        yield BASE64_ENCODE, data
        for operation, text in [(HEX_DECODE, binascii.hexlify(data)), (BASE64_DECODE, base64.b64encode(data))]:
            yield operation, text
            yield operation, broken(source, text)


def broken(source, text):
    """Changes, adds, removes or repeats a little. The result may still be valid."""
    text = bytearray(text)
    at = source.randrange(len(text) + 1)
    character = source.choice([source.randrange(256), source.choice(ALPHABET), ord("=")])
    change = source.randrange(4)
    if change == 0 and at < len(text):
        text[at] = character
    elif change == 1:
        text.insert(at, character)
    elif change == 2:
        del text[at : at + source.randrange(1, 4)]
    else:
        text += text[at:]
    return bytes(text)


def answers(program, cases):
    sent = b"".join(struct.pack("<BI", operation, len(data)) + data for operation, data in cases)
    output = subprocess.run([program], input=sent, stdout=subprocess.PIPE, check=True).stdout
    at = 0
    for _ in cases:
        if output[at] == 0:
            at += 1
            yield None
            continue
        (size,) = struct.unpack_from("<I", output, at + 1)
        yield output[at + 5 : at + 5 + size]
        at += 5 + size
    if at != len(output):
        raise SystemExit(f"the program wrote {len(output) - at} bytes too many")


def compare(program, cases):
    for (operation, data), answer in zip(cases, answers(program, cases), strict=True):
        right = expected(operation, data)
        if answer != right:
            raise SystemExit(f"{NAMES[operation]} of {data!r}\n  gives    {answer!r}\n  expected {right!r}")
    return len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program")
    parser.add_argument("--cases", type=int, default=20_000, help="random inputs, each of which makes six cases")
    parser.add_argument("--seed", type=int, default=random.SystemRandom().randrange(2**32))
    options = parser.parse_args()
    print(f"seed {options.seed}", flush=True)

    total = compare(options.program, list(fixed_cases()))
    source = random.Random(options.seed)
    left = options.cases
    while left > 0:
        batch = min(left, 20_000)
        total += compare(options.program, list(random_cases(source, batch)))
        left -= batch
    print(f"{total} cases agree")


if __name__ == "__main__":
    sys.exit(main())
