# File Permissions Case Study

## Case Study: Field Operations Folder

The Southern Coast Youth Brigade has just finished a weekend cyber safety exercise. During the activity, several cadets and adult staff used one shared Linux workstation to prepare rosters, scripts, notices, and sensitive support documents.

The exercise folder has been copied from that workstation. Your job is to inspect the files and directories, decide who should be able to read, write, or run each item, then update the permissions to match the operational requirements below.

Assume these Linux groups exist:

- `staff`: adult supervisors and administrators
- `cadets`: cadet team members
- `ops`: operations team members

You do not need to change file ownership for this activity unless your instructor asks you to. Focus on permissions with `chmod`.

## Your Task

Use commands such as `ls -l`, `ls -ld`, `chmod`, and `stat` to review and update the permissions in this folder.

Do not delete, rename, or edit the contents of the files. Only change permissions.

## Permission Requirements

| Path | Requirement |
|---|---|
| `README.md` | Everyone may read it. Only the owner may edit it. It must not be executable. |
| `operations/public_notice.txt` | Public information. Everyone may read it. Only the owner may edit it. |
| `operations/daily_roster.csv` | Operations working file. Owner and group may read and edit it. Others may read it. |
| `operations/incident_log.txt` | Staff working file. Owner and group may read and edit it. Others must have no access. |
| `operations/quartermaster_inventory.csv` | Shared equipment list. Owner may read and edit it. Group may read it. Others may read it. |
| `operations/radio_script.sh` | Script template. Everyone may read it. Owner and group may run it. Others must not run it. |
| `bin/generate_report.sh` | Utility script. Everyone may read and run it. Only the owner may edit it. |
| `bin/nightly_backup.sh` | Admin script. Only the owner may read, edit, and run it. |
| `secure/admin_keys.txt` | Highly sensitive. Only the owner may read and edit it. It must not be executable. |
| `secure/cadet_medical_contacts.csv` | Sensitive support information. Owner may read and edit it. Group may read it. Others must have no access. |
| `secure/vpn_config.ovpn` | Connection profile. Owner may read and edit it. Group may read it. Others must have no access. |
| `archive/2026_term2_attendance.csv` | Historical record. Everyone may read it. Nobody should edit it during the exercise. |
| `dropbox` | Cadets need to enter this folder and see its contents. Only the owner may add or remove entries. |
| `dropbox/submissions` | Cadets need to enter this folder and add submissions, but they should not list other submissions. |

## Success Check

When finished, run:

```bash
ls -l README.md operations secure bin archive
ls -ld dropbox dropbox/submissions
```

Compare the permissions you see with the case study requirements. Your instructor may also run an automated check.
