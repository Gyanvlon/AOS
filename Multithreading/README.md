# Lab 1: Multithreading Word Frequency Counter

## Overview

This lab implements a multithreaded word frequency counter that demonstrates core operating system concepts:
- Process management and thread creation
- Concurrent execution and synchronization
- File I/O and resource management
- Data consolidation from multiple threads

## Program Features

- **File Partitioning**: Automatically divides input files into N segments
- **Multithreading**: Each segment is processed by a dedicated thread
- **Thread-Safe Operations**: Uses locks to ensure safe concurrent access
- **Intermediate Results**: Displays word frequencies for each thread
- **Consolidated Output**: Merges results from all threads into final frequency count
- **Detailed Logging**: Shows thread execution progress and results

## Requirements

- **Python**: 3.12 or higher
- **Operating System**: Windows, Linux, or macOS

## Installation & Setup

1. **Clone/Extract** the project directory

2. **Optional**: Create a virtual environment
   ```bash
   python -m venv venv
   ```
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On Linux/macOS:
   ```bash
   source venv/bin/activate
   ```

3. **Install Dependencies** (if needed):
   ```bash
   pip install -e .
   ```

## Usage

### Basic Usage (with default sample file)
```bash
python main.py
```

### With Custom File and Segment Count
```bash
python main.py <input_file> <num_segments>
```

### Examples

**Process sample_text.txt with 4 threads:**
```bash
python main.py sample_text.txt 4
```

**Process another_file.txt with 8 threads:**
```bash
python main.py another_file.txt 8
```

**Process with 1 thread (sequential baseline):**
```bash
python main.py sample_text.txt 1
```

## Program Output

The program outputs three types of information:

### 1. Intermediate Results
For each thread, shows:
- Segment number and character range
- Total words in that segment
- Number of unique words
- Top 10 most frequent words in the segment

### 2. Consolidation Process
- Merges word frequencies from all threads
- Combines counts for words that appear in multiple segments

### 3. Final Results
- Total words processed across entire file
- Total unique words found
- Top 20 most frequent words with:
  - Rank and word
  - Absolute frequency count
  - Percentage of total words

## File Structure

```
Lab1/
├── main.py                 # Main program implementation
├── sample_text.txt        # Sample input file for testing
├── pyproject.toml         # Python project configuration
├── README.md              # This file
├── REPORT.md              # Lab report (design, implementation, results)
└── run_example.txt        # Example program output (optional)
```

## How It Works

### Step 1: File Reading
- Entire input file is read into memory
- File size is displayed

### Step 2: File Partitioning
- File is divided into N equal-sized segments
- Boundaries are adjusted to avoid splitting words
- Each segment's character range is logged

### Step 3: Thread Creation
- One thread is created for each segment
- Threads are started and execute concurrently

### Step 4: Segment Processing
Each thread:
1. Extracts its assigned segment
2. Tokenizes text into words (lowercase, alphanumeric + apostrophes)
3. Counts word frequencies
4. Stores intermediate results

### Step 5: Thread Synchronization
- Main thread waits for all worker threads to complete
- Uses `threading.Lock()` to ensure thread-safe result storage

### Step 6: Result Consolidation
- Merges word frequencies from all threads
- Sums counts for duplicate words
- Generates final statistics

## Key Implementation Details

### Thread Safety
- `threading.Lock()` protects access to the shared results list
- Each thread writes its own `ThreadResult` object before releasing the lock
- No shared mutable state between threads except for protected result storage

### Word Tokenization
- Uses regex pattern: `\b[a-z']+\b`
- Converts to lowercase for case-insensitive counting
- Includes contractions (e.g., "don't", "it's")
- Excludes numbers and special characters

### Segment Boundary Adjustment
- Segments are not split arbitrarily at character boundaries
- Algorithm finds the nearest whitespace to avoid splitting words
- Ensures each word belongs entirely to one segment

### Performance Considerations
- File is read once into memory (efficient for reasonable file sizes)
- Threading provides concurrency benefit on multi-core systems
- Lock contention is minimal (only when appending results)

## Testing

The program includes a sample text file (`sample_text.txt`) for testing. Run with different segment counts to observe:

```bash
# Baseline: single thread
python main.py sample_text.txt 1

# Two threads
python main.py sample_text.txt 2

# Four threads
python main.py sample_text.txt 4

# Eight threads
python main.py sample_text.txt 8
```

## Troubleshooting

### "File not found" error
- Ensure the input file exists in the current directory
- Use absolute path if the file is in a different directory
- Example: `python main.py C:\path\to\file.txt 4`

### "Number of segments must be an integer"
- The second argument must be a positive integer
- Example: `python main.py input.txt 4` ✓
- Example: `python main.py input.txt abc` ✗

### Slow performance with large files
- The entire file is loaded into memory; ensure sufficient RAM
- For very large files (>1GB), reduce the number of threads to avoid memory issues
- Consider using file streaming instead (advanced optimization)

## Design Decisions

1. **In-Memory File Loading**: Files are loaded entirely into memory for simplicity and to enable efficient segment boundaries that don't split words

2. **Character-Based Partitioning**: The file is divided by character position rather than by line, allowing flexible segment sizes

3. **Thread Pool Pattern**: A simple pattern where the number of threads matches the number of segments

4. **Lock-Based Synchronization**: Python's `threading.Lock()` provides simple, sufficient synchronization for this use case

5. **Python Implementation**: Chosen for clarity and ease of multithreading demonstration, though C++/Java would provide better raw performance

## Further Enhancements

Possible improvements to the base implementation:

1. **File Streaming**: Process large files without loading entirely into memory
2. **Thread Pool**: Reuse thread pool to process multiple segments more efficiently
3. **Filtering**: Skip common stop words (the, a, an, etc.)
4. **Lemmatization**: Group word variations (run, running, ran) together
5. **Performance Metrics**: Add timing to measure speedup vs. sequential execution
6. **Statistical Analysis**: Compute word frequency distributions and statistics

## References

- Python `threading` module documentation
- Operating Systems Concepts (Silberschatz, Galvin, Gagne)
- Concurrent Programming fundamentals

---
**Lab Submission Date**: [To be filled by student]
**Course**: Advanced Operating Systems
**Instructor**: [To be filled by student]
