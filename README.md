# openvps-disk-alert

أداة صغيرة تنبهك لما مساحة القرص تعدّي نسبة معينة. تفحص مسار أو أكتر، وترجع كود خروج 1 لو أي مسار فوق الحد، وتقدر ترسل تنبيه اختياري لرابط webhook. بايثون 3 بدون مكتبات.

A small disk usage alert. Pure Python 3, no dependencies. Checks one or more paths, exits with code 1 when any is over the limit, optional webhook.

## التثبيت / Install

```bash
git clone https://github.com/OpenVPS/openvps-disk-alert.git
cd openvps-disk-alert
```

## الاستخدام / Usage

```bash
python3 disk_alert.py
python3 disk_alert.py --warn 80 / /var/lib/docker
python3 disk_alert.py --warn 90 --webhook https://example.com/hook /
```

مثال / Example:

```
OK   / 42.3% used
WARN /var/lib/docker 88.1% used
```

## كل ساعة بـ cron / Hourly cron

```bash
0 * * * * python3 /opt/openvps-disk-alert/disk_alert.py --warn 85 --webhook https://example.com/hook /
```

الـ webhook بيستقبل POST بصيغة `{"text": "Disk alert: ..."}`.

## الترخيص / License

MIT
