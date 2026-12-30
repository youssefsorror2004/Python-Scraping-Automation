## 1. What is a Cron Job?
A Cron Job is a scheduled task in Unix/Linux operating systems that runs a command or script automatically at specified times, dates, or intervals in the background using the `cron` daemon.

## 2. Why are Cron Jobs Used?
- Automate repetitive system maintenance without human intervention.
- Ensure critical tasks (like backups, log rotation, and reports) run reliably on time.
- Save time and eliminate the risk of forgetting scheduled operations.

## 3. Difference Between a Cron Job and a Normal Script
- **Normal Script:** A file containing commands/code that only runs when a user manually executes it.
- **Cron Job:** A scheduling rule managed by the `cron` service that automatically triggers a command or script on a defined schedule.

## 4. What is the `crontab`?
`crontab` (short for *cron table*) is both the configuration file that stores a user's scheduled cron jobs and the command-line tool used to manage them (`crontab -e` to edit, `crontab -l` to list, `crontab -r` to remove).

## 5. The Five Parts of a Cron Expression
A standard Cron expression has 5 space-separated fields: `* * * * *`

| Position | Field | Allowed Values | Meaning |
| :--- | :--- | :--- | :--- |
| **1** | **Minute** | `0–59` | Exact minute of the hour |
| **2** | **Hour** | `0–23` | Hour of the day (24-hour format) |
| **3** | **Day of Month** | `1–31` | Day number in the month |
| **4** | **Month** | `1–12` | Month of the year |
| **5** | **Day of Week** | `0–7` (`0` and `7` = Sunday) | Day of the week |

*(Note: `*` means "every possible value", and `*/5` means "every 5 units".)*

## 6. Three Real-World Examples of Cron Jobs
1. **Daily Database Backup at 2:00 AM:**
   `0 2 * * * /usr/local/bin/backup_db.sh`
2. **Delete Temporary Files Every Sunday at Midnight:**
   `0 0 * * 0 find /tmp -type f -mtime +7 -delete`
3. **Run a Python Monitoring Script Every 15 Minutes:**
   `*/15 * * * * /usr/bin/python3 /home/user/monitor.py`