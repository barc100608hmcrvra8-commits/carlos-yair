import subprocess 
from datetime import datetime, timedelta
from math import ceil

a=datetime.now()
h=a.replace(hour=22, minute=0, second=0, microsecond=0)
if h <= a:
    h += timedelta(days=1)
s=ceil((h - a).total_seconds())

subprocess.run(["shutdown", "/s", "/t", str(s)], check=True)
print(f"apagado programado para es: {h:%d/%m/%y a las %H:%M}.")