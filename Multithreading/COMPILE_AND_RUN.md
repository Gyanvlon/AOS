# Compilation and Execution Instructions

## System Requirements

- **Python**: 3.12 or higher
- **OS**: Windows, Linux, or macOS
- **RAM**: 256 MB minimum

## Installation Steps

### Windows

1. **Open Command Prompt or PowerShell**

2. **Verify Python Installation**
   ```bash
   python --version
   ```
   Should show version 3.12 or higher. If not, download from https://www.python.org/

3. **Navigate to Project Directory**
   ```bash
   cd path\to\Lab1
   ```

4. **(Optional) Create Virtual Environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

5. **Install Dependencies** (if using venv or pipenv)
   ```bash
   pip install -e .
   ```
   Or just run directly without installation (no external dependencies required)

### Linux / macOS

1. **Open Terminal**

2. **Verify Python Installation**
   ```bash
   python3 --version
   ```

3. **Navigate to Project Directory**
   ```bash
   cd /path/to/Lab1
   ```

4. **(Optional) Create Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. **Install Dependencies** (if using venv)
   ```bash
   pip install -e .
   ```

## Running the Program

### Option 1: Default Execution (Uses sample_text.txt with 4 threads)

**Windows:**
```bash
python main.py
```

**Linux/macOS:**
```bash
python3 main.py
```

### Option 2: Custom File and Thread Count

**Windows:**
```bash
python main.py <input_file> <num_threads>
```

**Linux/macOS:**
```bash
python3 main.py <input_file> <num_threads>
```

### Examples

**Process sample_text.txt with 4 threads:**
```bash
python main.py sample_text.txt 4
```

**Process another_file.txt with 8 threads:**
```bash
python main.py my_document.txt 8
```

**Process with single thread (sequential for baseline comparison):**
```bash
python main.py sample_text.txt 1
```

**Process with 2 threads:**
```bash
python main.py sample_text.txt 2
```

## Expected Output

The program will display:

1. **Startup Information**
   - File name and segment count
   - File size in characters

2. **Initialization Logs**
   - File read confirmation
   - Segment partition details (position ranges)
   - Thread creation confirmation

3. **Execution Logs**
   - Each thread starting and completing its segment
   - Word counts for each segment

4. **Intermediate Results Section**
   - Per-thread statistics:
     - Segment boundaries
     - Total words in segment
     - Unique words in segment
     - Top 10 most frequent words

5. **Final Results Section**
   - Total words processed
   - Total unique words
   - Top 20 most frequent words with:
     - Rank number
     - Word
     - Absolute count
     - Percentage of total

6. **Completion Message**
   - Success confirmation

## Running on Different Systems

### Using Different File Encodings

If your text file uses a different encoding (e.g., ISO-8859-1):

The program expects UTF-8. To convert a file:

**Windows (using PowerShell):**
```powershell
$file = "input.txt"
$content = Get-Content $file -Raw -Encoding ISO88591
$content | Out-File -Encoding UTF8 "input_utf8.txt"
python main.py input_utf8.txt 4
```

**Linux/macOS:**
```bash
iconv -f ISO-8859-1 -t UTF-8 input.txt > input_utf8.txt
python3 main.py input_utf8.txt 4
```

### Large File Processing

For files >100 MB, consider:

1. **Increasing thread count** to better utilize I/O:
   ```bash
   python main.py large_file.txt 16
   ```

2. **Monitoring memory** (optional):
   ```bash
   # Windows - open Task Manager
   # Linux - use: watch -n 1 'ps aux | grep main.py'
   ```

## Troubleshooting

### Issue: "Python command not found"

**Solution**:
- Check Python installation: `python --version`
- On macOS/Linux, may need `python3` instead of `python`
- Add Python to system PATH if needed

### Issue: "File not found" error

**Solution**:
- Use full path: `python main.py C:\Users\username\Documents\file.txt 4`
- Ensure file exists in directory
- Check file name spelling

### Issue: "Number must be an integer" error

**Solution**:
- Ensure second argument is a number: `python main.py input.txt 4`
- Not: `python main.py input.txt "four"`

### Issue: Program runs slowly

**Solution**:
- Large files may take time; this is normal
- Try with 4 threads first: `python main.py file.txt 4`
- Fewer threads = less overhead if file is small

### Issue: "ModuleNotFoundError" on import

**Solution**:
- All modules are standard Python library (threading, re, sys, pathlib, collections, logging, dataclasses, typing)
- If error occurs, Python installation may be incomplete
- Try: `python -m pip install --upgrade pip`

## Performance Testing

### Compare Sequential vs. Parallel Execution

**Single thread (sequential baseline):**
```bash
time python main.py sample_text.txt 1
```

**Four threads (parallel):**
```bash
time python main.py sample_text.txt 4
```

**Eight threads:**
```bash
time python main.py sample_text.txt 8
```

Parallel execution should show comparable or faster total time (depending on system resources).

## Submitting for Grading

### File Structure to Submit

```
Lab1.zip
├── main.py                          (Main program - ~300 lines)
├── sample_text.txt                  (Test data)
├── REPORT.md                        (Lab report)
├── COMPILE_AND_RUN.md              (This file)
├── pyproject.toml                   (Project config)
└── README.md                        (General documentation)
```

### Creating ZIP File

**Windows (File Explorer):**
1. Select all files
2. Right-click → "Send to" → "Compressed (zipped) folder"
3. Rename to "Lab1.zip"

**Windows (PowerShell):**
```powershell
Compress-Archive -Path "Lab1" -DestinationPath "Lab1.zip"
```

**Linux/macOS (Terminal):**
```bash
zip -r Lab1.zip Lab1/
```

### Verifying Submission

Before submitting, test the extracted code:

```bash
# Extract zip
unzip Lab1.zip

# Navigate to directory
cd Lab1

# Run with default parameters
python main.py

# Run with custom parameters
python main.py sample_text.txt 4
```

Confirm the program runs successfully.

## Additional Notes

- Program automatically detects text encoding (UTF-8)
- No compilation needed (Python is interpreted)
- All dependencies are from Python Standard Library
- Program is fully documented with inline comments
- Safe to interrupt: Press Ctrl+C to stop (threads will be interrupted)

## Support

For issues or questions about the program:
1. Consult the README.md file
2. Review REPORT.md for design details
3. Check inline comments in main.py for code explanation
4. Verify Python version: `python --version`

---

**Last Updated**: May 2026
**Version**: 1.0
