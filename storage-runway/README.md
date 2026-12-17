# Storage Runway

Estimate how long a volume has before it fills up. This Python demo reads a CSV file locally. It uses fictional volumes and needs no credentials, cloud account or third-party packages.

## Run the example

From the repository root with Python 3.9 or later, run

```sh
cd storage-runway
python3 runway.py example.csv
```

Expected output

```text
reports | REVIEW | 36.0 h
backups | OK | 456.0 h
cache | NO GROWTH | unknown
```

The example intentionally exits with code 1. The reports volume grew from 70 to 82 GiB in 24 hours. At 0.5 GiB per hour, its remaining 18 GiB will last 36 hours, inside the default 48-hour review window.

## Change the threshold and run tests

```sh
python3 runway.py example.csv --horizon 24
python3 -m unittest -v
```

The shorter threshold changes reports to OK and the exit code to 0. An invalid input returns 2. A full volume always triggers review, even when both readings are identical.

## Input and limits

Use the column names in [example.csv](example.csv). Both used-space readings must be in GiB, measured against the same positive capacity. Supply the positive elapsed time in hours.

The forecast assumes constant growth. Flat or falling usage gives no time estimate. A large scheduled write or cleanup can change the result, so check the trend and free space before acting. The script never modifies storage.
