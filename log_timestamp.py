from datetime import datetime, timezone

now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
message = f"Cron Job executed successfully at: {now}\n"

with open("cron_log.txt", "a", encoding="utf-8") as f:
    f.write(message)

print(message)