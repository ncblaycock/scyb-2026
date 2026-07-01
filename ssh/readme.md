# SSH Hardening Exercise

## Scenario

Your team has found an insecure Raspberry Pi used as a training device on a local lab network. The Pi allows weak SSH access and uses settings that would make password guessing much easier.

For this exercise, you will not edit the live SSH service at first. Instead, you will receive a weak SSH configuration file, harden the copy, and run a checker script to see whether your changes meet the security requirements.

After cadets complete the configuration task, the instructor will demonstrate the difference between an unsecured SSH target and a secured SSH target in a controlled lab.

## Lab Equipment

- Kali Linux workstation
- Raspberry Pi or spare laptop used only as a lab target
- Local isolated network
- This exercise folder

Do not run password guessing tools against devices you do not own or do not have explicit permission to test.

## Files

| File | Purpose |
|---|---|
| `weak_sshd_config` | The unsafe SSH configuration cadets will fix. It is not live. |
| `check_ssh_config.py` | Checker script that reviews the file and reports pass/fail results. |

## Cadet Task

1. Open the weak configuration file:

```bash
nano weak_sshd_config
```

2. Harden the file so it meets these requirements:

| Setting | Required secure value |
|---|---|
| `PermitRootLogin` | `no` |
| `PasswordAuthentication` | `no` |
| `PubkeyAuthentication` | `yes` |
| `PermitEmptyPasswords` | `no` |
| `MaxAuthTries` | `3` or lower |
| `X11Forwarding` | `no` |
| `AllowTcpForwarding` | `no` |
| `ClientAliveInterval` | `300` or lower, but greater than `0` |
| `ClientAliveCountMax` | `2` or lower |
| `LoginGraceTime` | `30` seconds or lower |
| `AllowUsers` | Present, with at least one allowed username |

3. Run the checker:

```bash
python3 check_ssh_config.py weak_sshd_config
```

4. Keep editing and checking until all tests pass.

## Optional Live Raspberry Pi Setup

Only do this part if your instructor tells you to use the Raspberry Pi as the live target.

1. Make a backup on the Pi:

```bash
sudo cp /etc/ssh/sshd_config /etc/ssh/sshd_config.backup
```

2. Test any candidate config before restarting SSH:

```bash
sudo sshd -t -f /path/to/your/sshd_config
```

3. If the syntax test passes, copy the hardened config into place:

```bash
sudo cp /path/to/your/sshd_config /etc/ssh/sshd_config
```

4. Restart SSH:

```bash
sudo systemctl restart ssh
```

5. Keep one existing SSH session open while testing a new login, so you do not lock yourself out.

## Instructor Demonstration

The instructor can demonstrate why the settings matter by comparing two lab targets:

- Unsecured target: password login enabled, root login allowed, weak test password, high authentication retry limit.
- Secured target: key-based login only, root login disabled, low authentication retry limit, restricted allowed users.

Recommended flow:

1. Show that normal SSH login works against both targets when the user has valid credentials.
2. Demonstrate that repeated password guessing is practical against the unsecured target.
3. Demonstrate that the same approach fails quickly or cannot start against the secured target because password login is disabled and the allowed user list is restricted.
4. Discuss which configuration lines caused the behavior change.

Keep the demonstration on an isolated network with lab-only accounts and test passwords.

## Restore The Pi

After the live demonstration, restore the original SSH configuration if needed:

```bash
sudo cp /etc/ssh/sshd_config.backup /etc/ssh/sshd_config
sudo systemctl restart ssh
```
