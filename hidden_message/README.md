# Hidden Message Binary Generator

Generate a binary file filled with random data and a hidden ASCII message that can be recovered with the Unix `strings` command.

## Requirements

- Python 3.7+
- `strings` (usually provided by `binutils` on Linux)

No third-party Python packages are required.

## Setup

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Upgrade pip and install the listed requirements:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

This project uses only the Python standard library, so the requirements file is effectively empty and the install step completes immediately.

## Usage

Generate the default output file (`challenge.bin`, 64 KiB):

```bash
python3 create_hidden_message.py
```

Custom output path and file size:

```bash
python3 create_hidden_message.py -o secret.dat -s 1048576
```

### Options

| Option | Description | Default |
|--------|-------------|---------|
| `-o`, `--output` | Output file path | `challenge.bin` |
| `-s`, `--size` | Total file size in bytes | `65536` (64 KiB) |

## Finding the Hidden Message

Run `strings` against the generated file:

```bash
strings challenge.bin
```

You should see:

```
congratulations, you found me. The Password is 4WngCadetsRule
```

The script embeds the message at a random offset and surrounds it with null bytes so `strings` treats it as a distinct printable sequence within the random binary data.
