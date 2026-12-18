"""Bugs that the tests have to find, and later the proofs: a file, what it has once, and what to put there."""

BUGS = [
    ("hex.rt", "character < 103", "character < 104"),
    ("hex.rt", "character - 55", "character - 54"),
    ("hex.rt", "            return None;", "            return Some(bytes);"),
    ("hex.rt", "value < 10 {", "value < 9 {"),
    ("base64.rt", "if y % 4 != 0", "if y % 4 > 4"),
    ("base64.rt", "else if x % 16 != 0", "else if x % 16 > 16"),
    ("base64.rt", "character + 4", "character + 3"),
    ("base64.rt", "text.len() - i > 4", "text.len() - i > 8"),
]
