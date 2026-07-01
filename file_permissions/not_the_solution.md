# File Permissions Answer Key

This file is the instructor answer key. Cadets should solve the case study from `README.md` before looking here.

## Expected Permissions

| Path | Mode | Command |
|---|---:|---|
| `README.md` | `644` | `chmod 644 README.md` |
| `operations/public_notice.txt` | `644` | `chmod 644 operations/public_notice.txt` |
| `operations/daily_roster.csv` | `664` | `chmod 664 operations/daily_roster.csv` |
| `operations/incident_log.txt` | `660` | `chmod 660 operations/incident_log.txt` |
| `operations/quartermaster_inventory.csv` | `644` | `chmod 644 operations/quartermaster_inventory.csv` |
| `operations/radio_script.sh` | `774` | `chmod 774 operations/radio_script.sh` |
| `bin/generate_report.sh` | `755` | `chmod 755 bin/generate_report.sh` |
| `bin/nightly_backup.sh` | `700` | `chmod 700 bin/nightly_backup.sh` |
| `secure/admin_keys.txt` | `600` | `chmod 600 secure/admin_keys.txt` |
| `secure/cadet_medical_contacts.csv` | `640` | `chmod 640 secure/cadet_medical_contacts.csv` |
| `secure/vpn_config.ovpn` | `640` | `chmod 640 secure/vpn_config.ovpn` |
| `archive/2026_term2_attendance.csv` | `444` | `chmod 444 archive/2026_term2_attendance.csv` |
| `dropbox` | `755` | `chmod 755 dropbox` |
| `dropbox/submissions` | `733` | `chmod 733 dropbox/submissions` |

## One-Shot Setup

From inside `file_permissions`, the expected solution can be applied with:

```bash
chmod 644 README.md
chmod 644 operations/public_notice.txt
chmod 664 operations/daily_roster.csv
chmod 660 operations/incident_log.txt
chmod 644 operations/quartermaster_inventory.csv
chmod 774 operations/radio_script.sh
chmod 755 bin/generate_report.sh
chmod 700 bin/nightly_backup.sh
chmod 600 secure/admin_keys.txt
chmod 640 secure/cadet_medical_contacts.csv
chmod 640 secure/vpn_config.ovpn
chmod 444 archive/2026_term2_attendance.csv
chmod 755 dropbox
chmod 733 dropbox/submissions
```

## Notes For Instructors

- `dropbox/submissions` uses write and execute without read for group/others so cadets can create files if they know the path, but cannot list the directory.
- Git only tracks the executable bit for regular files, not every numeric mode. Reapply the setup commands before class if the folder has been freshly cloned.
