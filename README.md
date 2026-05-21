# File Integrity Monitor

A Python-based cybersecurity project that monitors file integrity using SHA-256 hashing.

## Features

- SHA-256 file hashing
- Detects modified files
- Detects new files
- Detects deleted files
- Logging system with timestamps
- JSON-based hash storage

## Technologies Used

- Python
- hashlib
- json
- os
- datetime

## Project Structure

```bash
file-integrity-monitor/
│
├── monitor.py
├── hashes.json
├── logs.txt
├── README.md
└── test_folder/
```

## How It Works

1. Scans files inside `test_folder`
2. Generates SHA-256 hashes
3. Stores hashes in `hashes.json`
4. Compares hashes on next execution
5. Detects:
   - modified files
   - deleted files
   - new files
6. Stores alerts inside `logs.txt`

## How to Run

```bash
python monitor.py
```

## Example Output

```bash
WARNING: file1.txt was modified!
NEW FILE DETECTED: file3.txt
FILE DELETED: file2.txt
```

## Future Improvements

- Real-time monitoring using watchdog
- Email alerts
- GUI dashboard
- Database integration
- Malware detection basics


## Demo

![Demo](screenshot/demo.png)

## Author

Rahada E
