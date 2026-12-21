"""Bugs that the tests and the proofs have to find: a file, what it has once, and what to put there."""

BUGS = [
    ("hex.rt", "character < 103", "character < 104"),
    ("hex.rt", "character - 55", "character - 54"),
    ("hex.rt", "            return None;", "            return Some(bytes);"),
    ("hex.rt", "value < 10 {", "value < 9 {"),
    ("base64.rt", "if y % 4 != 0", "if y % 4 > 4"),
    ("base64.rt", "else if x % 16 != 0", "else if x % 16 > 16"),
    ("base64.rt", "character + 4", "character + 3"),
    ("base64.rt", "text.len() - i > 4", "text.len() - i > 8"),
    ("base64.rt", "if character == 43 {\n        MINUS", "if character == 43 {\n        43"),
    ("base64.rt", "} else if character == UNDERSCORE {\n        47", "} else if character == UNDERSCORE {\n        95"),
    ("base64.rt", "character == 43 || character == 47 || character == PAD", "character == 47 || character == PAD"),
    ("base64.rt", "if standard[index] != PAD {", "if standard[index] != 0 {"),
    ("base64.rt", "if text.len() % 4 == 2 {", "if text.len() % 4 == 1 {"),
    ("base64.rt", "} else if text.len() % 4 == 3 {", "} else if text.len() % 4 == 0 {"),
]
