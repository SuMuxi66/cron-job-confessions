"""Cron Job Confessions - make.fun entry."""
import os
LINE='Sorry — I saw * * * * * and assumed the schedule was applauding, so I took a bow every minute.'
assert 1 <= len(LINE) <= 140 and "\n" not in LINE
os.makedirs("/output",exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(LINE+"\n")
