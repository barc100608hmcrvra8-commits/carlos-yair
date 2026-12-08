from datetime import datetime, timedelta

a=datetime.now()
h=a.replace(hour=22, minute=0, second=0, microsecond=0)
if h <= a:
    h += timedelta(days=1)

s=int((h - a).total_seconds())
print(f"apagado programado para es: {s}.")