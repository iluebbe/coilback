//! Runs many cases in one process, for tests/differential.py.
//!
//! A case is an operation's byte, a length of four bytes, lowest first, and that many bytes.
//! An answer is 1, a length and the bytes, or just 0 where decoding gives `None`.

use std::io::{self, Read, Write};

use coilback::{base64, hex};

fn run(operation: u8, data: &[u8]) -> Option<Vec<u8>> {
    match operation {
        0 => Some(hex::encode(data)),
        1 => hex::decode(data),
        2 => Some(base64::encode(data)),
        3 => base64::decode(data),
        4 => Some(base64::encode_url(data)),
        5 => base64::decode_url(data),
        _ => panic!("unknown operation"),
    }
}

fn main() {
    let mut input = Vec::new();
    io::stdin().read_to_end(&mut input).unwrap();

    let mut output: Vec<u8> = Vec::new();
    let mut at = 0;
    while at < input.len() {
        let size = [input[at + 1], input[at + 2], input[at + 3], input[at + 4]];
        let start = at + 5;
        let end = start + u32::from_le_bytes(size) as usize;
        match run(input[at], &input[start..end]) {
            Some(answer) => {
                output.push(1);
                output.extend_from_slice(&(answer.len() as u32).to_le_bytes());
                output.extend_from_slice(&answer);
            }
            None => output.push(0),
        }
        at = end;
    }
    io::stdout().write_all(&output).unwrap();
}
