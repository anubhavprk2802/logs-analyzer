# Log Analyzer (Python)

A lightweight, generator-based log analyzer written in pure Python.  
It reads a `.log` file lazily (line-by-line), parses log entries, and prints a clean report with:

- Total / valid / invalid line counts
- INFO / WARNING / ERROR counts
- Error rate (%)
- Top N most frequent ERROR messages

## Features
- ✅ Lazy file reading using a generator (memory efficient)
- ✅ Robust parsing (`timestamp | level | message | optional meta`)
- ✅ Summary metrics + error-rate
- ✅ Top-N ERROR message frequency
- ✅ CLI support

## Project Structure

├── main.py
├── log_analyzer.py
├── log_analyzer_cli.py
└── logs/
└── sample.log

## Requirements
- Python 3.10+ (uses modern type hints)

## Log Format
Expected format:

Supported levels (for counting):
- INFO
- WARNING
- ERROR

## Usage

### 1) Run using default sample file
```bash
python main.py

python main.py --path "logs/sample.log"

