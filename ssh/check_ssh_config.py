#!/usr/bin/env python3
"""Check a training sshd_config file against basic hardening requirements."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_EXACT = {
    "permitrootlogin": ("no", "Disable direct root SSH login."),
    "passwordauthentication": ("no", "Disable password login."),
    "pubkeyauthentication": ("yes", "Enable public key authentication."),
    "permitemptypasswords": ("no", "Reject empty passwords."),
    "x11forwarding": ("no", "Disable X11 forwarding."),
    "allowtcpforwarding": ("no", "Disable TCP forwarding."),
}


def strip_inline_comment(line: str) -> str:
    """Remove comments while preserving # characters inside quoted values."""
    in_single = False
    in_double = False

    for index, char in enumerate(line):
        if char == "'" and not in_double:
            in_single = not in_single
        elif char == '"' and not in_single:
            in_double = not in_double
        elif char == "#" and not in_single and not in_double:
            return line[:index]

    return line


def parse_config(path: Path) -> dict[str, list[tuple[int, str]]]:
    settings: dict[str, list[tuple[int, str]]] = {}

    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = strip_inline_comment(raw_line).strip()
        if not line:
            continue

        parts = re.split(r"\s+", line, maxsplit=1)
        keyword = parts[0].lower()
        value = parts[1].strip() if len(parts) == 2 else ""
        settings.setdefault(keyword, []).append((line_number, value))

    return settings


def latest_value(settings: dict[str, list[tuple[int, str]]], key: str) -> tuple[int, str] | None:
    values = settings.get(key)
    if not values:
        return None
    return values[-1]


def parse_duration_seconds(value: str) -> int | None:
    value = value.strip().lower()
    match = re.fullmatch(r"(\d+)([smh]?)", value)
    if not match:
        return None

    amount = int(match.group(1))
    suffix = match.group(2)
    if suffix == "m":
        return amount * 60
    if suffix == "h":
        return amount * 3600
    return amount


def check_exact(settings: dict[str, list[tuple[int, str]]]) -> list[tuple[bool, str]]:
    results = []

    for key, (expected, reason) in REQUIRED_EXACT.items():
        found = latest_value(settings, key)
        label = canonical_name(key)
        if found is None:
            results.append((False, f"{label} is missing. {reason}"))
            continue

        line_number, value = found
        actual = value.split()[0].lower() if value else ""
        if actual == expected:
            results.append((True, f"{label} is {expected} on line {line_number}."))
        else:
            results.append((False, f"{label} should be {expected}, found {value!r} on line {line_number}."))

    return results


def check_numeric_max(
    settings: dict[str, list[tuple[int, str]]],
    key: str,
    maximum: int,
    reason: str,
    minimum: int | None = None,
) -> tuple[bool, str]:
    found = latest_value(settings, key)
    label = canonical_name(key)
    if found is None:
        return False, f"{label} is missing. {reason}"

    line_number, value = found
    token = value.split()[0] if value else ""
    try:
        number = int(token)
    except ValueError:
        return False, f"{label} should be a number, found {value!r} on line {line_number}."

    if minimum is not None and number < minimum:
        return False, f"{label} should be at least {minimum}, found {number} on line {line_number}."
    if number > maximum:
        return False, f"{label} should be {maximum} or lower, found {number} on line {line_number}."
    return True, f"{label} is {number} on line {line_number}."


def check_login_grace_time(settings: dict[str, list[tuple[int, str]]]) -> tuple[bool, str]:
    found = latest_value(settings, "logingracetime")
    if found is None:
        return False, "LoginGraceTime is missing. Limit how long unauthenticated sessions can wait."

    line_number, value = found
    token = value.split()[0] if value else ""
    seconds = parse_duration_seconds(token)
    if seconds is None:
        return False, f"LoginGraceTime should be a duration such as 30 or 30s, found {value!r} on line {line_number}."
    if seconds > 30:
        return False, f"LoginGraceTime should be 30 seconds or lower, found {value!r} on line {line_number}."
    return True, f"LoginGraceTime is {value!r} on line {line_number}."


def check_allow_users(settings: dict[str, list[tuple[int, str]]]) -> tuple[bool, str]:
    found = latest_value(settings, "allowusers")
    if found is None:
        return False, "AllowUsers is missing. Restrict SSH to expected lab users."

    line_number, value = found
    users = value.split()
    if not users:
        return False, f"AllowUsers is present but has no users on line {line_number}."
    return True, f"AllowUsers restricts login to: {', '.join(users)}."


def canonical_name(key: str) -> str:
    names = {
        "allowtcpforwarding": "AllowTcpForwarding",
        "allowusers": "AllowUsers",
        "clientalivecountmax": "ClientAliveCountMax",
        "clientaliveinterval": "ClientAliveInterval",
        "logingracetime": "LoginGraceTime",
        "maxauthtries": "MaxAuthTries",
        "passwordauthentication": "PasswordAuthentication",
        "permitemptypasswords": "PermitEmptyPasswords",
        "permitrootlogin": "PermitRootLogin",
        "pubkeyauthentication": "PubkeyAuthentication",
        "x11forwarding": "X11Forwarding",
    }
    return names.get(key, key)


def run_checks(config_path: Path) -> int:
    settings = parse_config(config_path)
    results: list[tuple[bool, str]] = []

    results.extend(check_exact(settings))
    results.append(check_numeric_max(settings, "maxauthtries", 3, "Reduce repeated login guesses.", minimum=1))
    results.append(
        check_numeric_max(
            settings,
            "clientaliveinterval",
            300,
            "Set an idle timeout interval.",
            minimum=1,
        )
    )
    results.append(
        check_numeric_max(
            settings,
            "clientalivecountmax",
            2,
            "Limit idle keepalive misses.",
            minimum=0,
        )
    )
    results.append(check_login_grace_time(settings))
    results.append(check_allow_users(settings))

    passed = 0
    for ok, message in results:
        marker = "PASS" if ok else "FAIL"
        print(f"[{marker}] {message}")
        if ok:
            passed += 1

    print()
    print(f"Score: {passed}/{len(results)} checks passed")

    if passed == len(results):
        print("Result: configuration meets the exercise requirements.")
        return 0

    print("Result: keep hardening the configuration and run the checker again.")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a training sshd_config file.")
    parser.add_argument("config", type=Path, help="Path to the sshd_config file to check")
    args = parser.parse_args()

    if not args.config.exists():
        print(f"Error: {args.config} does not exist.", file=sys.stderr)
        return 2
    if not args.config.is_file():
        print(f"Error: {args.config} is not a file.", file=sys.stderr)
        return 2

    return run_checks(args.config)


if __name__ == "__main__":
    raise SystemExit(main())
