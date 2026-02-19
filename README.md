# Prayer Notification Messages

A collection of prayer reminder notification messages for the five daily Islamic prayers (Salah) in Bahasa Indonesia. These messages are designed to be used as push notification content in prayer reminder applications.

## Summary

| Prayer Time | Files | Messages |
|-------------|-------|----------|
| Subuh (Fajr)       | 12 | 360 |
| Dzuhur (Dhuhr)     | 12 | 360 |
| Ashar (Asr)        | 12 | 360 |
| Maghrib (Maghrib)  | 12 | 360 |
| Isya (Isha)        | 12 | 360 |
| **Total**          | **60** | **1,800** |

## Folder Structure

```
praynotification/
├── data/                          # Merged CSV files (1 file per prayer time)
│   ├── notification-for-pray-subuh-merged.csv
│   ├── notification-for-pray-dzuhur-merged.csv
│   ├── notification-for-pray-ashar-merged.csv
│   ├── notification-for-pray-maghrib-merged.csv
│   └── notification-for-pray-isya-merged.csv
├── original_data/                 # Original CSV files (12 files per prayer time)
│   ├── subuh/
│   ├── dzuhur/
│   ├── ashar/
│   ├── maghrib/
│   └── isya/
├── merge.py                       # Python script to merge CSV files
└── README.md
```

## CSV Format

Each CSV file uses the following format:

```csv
title, body
Notification Title, Motivational message reminding to perform prayer on time.
```

| Column | Description |
|--------|-------------|
| `title` | Short notification title |
| `body`  | Motivational and Islamic-themed prayer reminder message |

## Usage

### Using Merged Files

Files in the `data/` folder already contain all 360 messages per prayer time in a single file. Use these directly for your application needs.

### Re-merging from Original Files

To re-merge from the original files, run the Python script:

```bash
python3 merge.py
```

> **Note:** Adjust the `FILES` and `OUTPUT_FILE` variables in `merge.py` to match the prayer time you want to merge.

## Message Characteristics

- **Language:** Bahasa Indonesia
- **Format:** Plain text (no emojis or special characters)
- **Theme:** Motivational, reminder, and Islamic advice about prayer
- **Variety:** Each message is unique with different perspectives and writing styles
- **Contextual:** Messages are tailored to each prayer time:
  - **Subuh (Fajr)** – Waking up early, starting the day, and the virtue of praying at dawn
  - **Dzuhur (Dhuhr)** – Midday break, pausing from work to pray
  - **Ashar (Asr)** – Afternoon fatigue, staying motivated before sunset
  - **Maghrib (Maghrib)** – Transition from day to night, short prayer window, family togetherness
  - **Isya (Isha)** – Closing the day, preparing for sleep, and nighttime worship
