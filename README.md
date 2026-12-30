# Linux Health Monitor

A Python script that logs CPU, memory and disk usage, uptime and
load average on Linux, and flags high CPU, memory or disk usage.

## Requirements
Linux and Python 3. No extra packages needed.

## Run it
    python3 monitor.py

## Run it every 5 minutes with cron
Run `crontab -e` and add this line with your own path:

    */5 * * * * /usr/bin/python3 /path/to/monitor.py

## Warning limits
CPU 85%, memory 85%, disk 80%. Change them in `LIMITS` in monitor.py.

## Screenshots
Normal run and automatic cron logging:

![Normal run and cron log](screenshots/normal-and-cron.png)

Warning when a limit is reached (disk limit lowered for this test):

![Warning test](screenshots/warning.png)

## What I learned
- Linux exposes live system data through `/proc`, and CPU usage has to
  be worked out by comparing two readings over time.
- Scheduling with cron taught me to check automated jobs: I added the
  same job twice and found the duplicate entries in the log.
- Setting warning limits showed me why cloud servers need monitoring:
  problems should be caught before they affect users.

## Next steps
- Run this on an AWS EC2 instance and store the logs in Amazon S3.
- Compare it with Amazon CloudWatch, AWS's own monitoring service.
- Add a warning for high load average.
