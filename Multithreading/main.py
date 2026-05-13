#!/usr/bin/env python3
"""
Multithreading Word Frequency Counter Lab

This program demonstrates multithreading concepts by:
1. Reading a text file and partitioning it into N segments
2. Processing each segment in a separate thread
3. Computing word frequencies for each segment
4. Consolidating results into a final word frequency count
"""

import threading
import re
import sys
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Tuple
from dataclasses import dataclass, field
import logging

# Configure logging for better output formatting
logging.basicConfig(
    level=logging.INFO,
    format='[%(threadName)s] %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class ThreadResult:
    """Data structure to store intermediate results from each thread"""
    thread_id: int
    segment_start: int
    segment_end: int
    word_frequencies: Dict[str, int] = field(default_factory=dict)
    word_count: int = 0


class WordFrequencyCounter:
    """
    Manages file partitioning and multithreaded word frequency computation.
    
    Design:
    - The file is read once and divided into N segments based on character positions
    - Each segment is processed by a dedicated thread
    - Threads store their intermediate results in thread-safe data structures
    - Main thread consolidates results after all threads complete
    """
    
    def __init__(self, file_path: str, num_segments: int):
        """
        Initialize the counter.
        
        Args:
            file_path: Path to the text file to process
            num_segments: Number of segments to partition the file into
        """
        self.file_path = file_path
        self.num_segments = num_segments
        self.file_content = ""
        self.threads: List[threading.Thread] = []
        self.results: List[ThreadResult] = []
        self.results_lock = threading.Lock()  # Thread-safe access to results
        
    def read_file(self) -> bool:
        """
        Read the entire file into memory.
        
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.file_content = f.read()
            logger.info(f"File '{self.file_path}' read successfully ({len(self.file_content)} characters)")
            return True
        except FileNotFoundError:
            logger.error(f"File '{self.file_path}' not found.")
            return False
        except Exception as e:
            logger.error(f"Error reading file: {e}")
            return False
    
    def partition_file(self) -> List[Tuple[int, int]]:
        """
        Partition the file into N segments based on character positions.
        
        Logic:
        - Calculate segment size as total_length / num_segments
        - Adjust boundaries to avoid splitting words (find nearest space)
        - Return list of (start_pos, end_pos) tuples
        
        Returns:
            List of tuples containing start and end positions for each segment
        """
        file_length = len(self.file_content)
        segment_size = file_length // self.num_segments
        partitions = []
        
        start = 0
        for i in range(self.num_segments):
            if i == self.num_segments - 1:
                # Last segment gets the remainder
                end = file_length
            else:
                # Find approximate end position
                end = start + segment_size
                
                # Adjust to avoid splitting words (find next space)
                while end < file_length and self.file_content[end] not in (' ', '\n', '\t'):
                    end += 1
                
                # Skip the whitespace
                while end < file_length and self.file_content[end] in (' ', '\n', '\t'):
                    end += 1
            
            partitions.append((start, end))
            start = end
        
        logger.info(f"File partitioned into {len(partitions)} segments")
        for i, (s, e) in enumerate(partitions):
            logger.info(f"  Segment {i}: positions {s}-{e} ({e-s} characters)")
        
        return partitions
    
    def process_segment(self, thread_id: int, start: int, end: int) -> None:
        """
        Process a file segment and compute word frequencies.
        
        This function runs in each thread:
        1. Extract the segment text
        2. Tokenize into words (alphanumeric only, case-insensitive)
        3. Count word frequencies
        4. Store results thread-safely
        
        Args:
            thread_id: Unique identifier for this thread
            start: Start position in file
            end: End position in file
        """
        logger.info(f"Starting segment processing (positions {start}-{end})")
        
        # Extract segment
        segment_text = self.file_content[start:end]
        
        # Tokenize: extract words (letters and apostrophes for contractions)
        # Convert to lowercase for case-insensitive counting
        words = re.findall(r"\b[a-z']+\b", segment_text.lower())
        
        # Count frequencies
        word_frequencies = defaultdict(int)
        for word in words:
            word_frequencies[word] += 1
        
        # Convert to regular dict for storage
        word_frequencies = dict(word_frequencies)
        
        # Create result object
        result = ThreadResult(
            thread_id=thread_id,
            segment_start=start,
            segment_end=end,
            word_frequencies=word_frequencies,
            word_count=len(words)
        )
        
        # Store result thread-safely
        with self.results_lock:
            self.results.append(result)
        
        logger.info(f"Completed: found {len(word_frequencies)} unique words, {len(words)} total words")
    
    def create_threads(self, partitions: List[Tuple[int, int]]) -> None:
        """
        Create and start threads for each segment.
        
        Args:
            partitions: List of (start_pos, end_pos) tuples
        """
        self.threads = []
        for thread_id, (start, end) in enumerate(partitions):
            thread = threading.Thread(
                target=self.process_segment,
                args=(thread_id, start, end),
                name=f"WordCounter-{thread_id}"
            )
            self.threads.append(thread)
            thread.start()
        
        logger.info(f"Created and started {len(self.threads)} threads")
    
    def wait_for_threads(self) -> None:
        """Wait for all threads to complete execution."""
        logger.info("Waiting for all threads to complete...")
        for thread in self.threads:
            thread.join()
        logger.info("All threads completed")
    
    def display_intermediate_results(self) -> None:
        """Display word frequency counts from each thread."""
        print("\n" + "="*70)
        print("INTERMEDIATE RESULTS (Per-Thread Word Frequencies)")
        print("="*70)
        
        for result in sorted(self.results, key=lambda r: r.thread_id):
            print(f"\nThread {result.thread_id} (Segment: chars {result.segment_start}-{result.segment_end})")
            print(f"  Total words in segment: {result.word_count}")
            print(f"  Unique words: {len(result.word_frequencies)}")
            
            if result.word_frequencies:
                print("  Word frequencies:")
                # Sort by frequency (descending) then by word (ascending)
                sorted_words = sorted(
                    result.word_frequencies.items(),
                    key=lambda x: (-x[1], x[0])
                )
                for word, count in sorted_words[:10]:  # Show top 10
                    print(f"    '{word}': {count}")
                if len(result.word_frequencies) > 10:
                    print(f"    ... and {len(result.word_frequencies) - 10} more words")
    
    def consolidate_results(self) -> Dict[str, int]:
        """
        Consolidate word frequencies from all threads.
        
        Logic:
        - Iterate through all thread results
        - Sum up counts for each word across all threads
        
        Returns:
            Dictionary with final consolidated word frequencies
        """
        consolidated = defaultdict(int)
        
        for result in self.results:
            for word, count in result.word_frequencies.items():
                consolidated[word] += count
        
        return dict(consolidated)
    
    def display_final_results(self, consolidated: Dict[str, int]) -> None:
        """Display the final consolidated word frequency count."""
        print("\n" + "="*70)
        print("FINAL CONSOLIDATED RESULTS")
        print("="*70)
        
        total_words = sum(consolidated.values())
        print(f"\nTotal words processed: {total_words}")
        print(f"Unique words found: {len(consolidated)}\n")
        
        # Sort by frequency (descending) then by word (ascending)
        sorted_words = sorted(
            consolidated.items(),
            key=lambda x: (-x[1], x[0])
        )
        
        print("Top 20 most frequent words:")
        print("-" * 40)
        for i, (word, count) in enumerate(sorted_words[:20], 1):
            percentage = (count / total_words) * 100
            print(f"{i:2}. '{word:20}' : {count:6} ({percentage:5.2f}%)")
        
        if len(sorted_words) > 20:
            print(f"\n... and {len(sorted_words) - 20} more words")
    
    def run(self) -> bool:
        """
        Execute the complete word frequency analysis.
        
        Returns:
            True if successful, False otherwise
        """
        print(f"\nWord Frequency Counter - Processing '{self.file_path}'")
        print(f"Number of segments (threads): {self.num_segments}\n")
        
        # Step 1: Read file
        if not self.read_file():
            return False
        
        # Step 2: Partition file
        partitions = self.partition_file()
        
        if not partitions:
            logger.error("Failed to partition file")
            return False
        
        # Step 3: Create and start threads
        self.create_threads(partitions)
        
        # Step 4: Wait for all threads to complete
        self.wait_for_threads()
        
        # Step 5: Display intermediate results
        self.display_intermediate_results()
        
        # Step 6: Consolidate results
        consolidated = self.consolidate_results()
        
        # Step 7: Display final results
        self.display_final_results(consolidated)
        
        return True


def main():
    """Main entry point for the program."""
    # Default values
    default_file = "sample_text.txt"
    default_segments = 4
    
    # Parse command line arguments
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = default_file
    
    if len(sys.argv) > 2:
        try:
            num_segments = int(sys.argv[2])
            if num_segments < 1:
                print("Error: Number of segments must be at least 1")
                return 1
        except ValueError:
            print("Error: Number of segments must be an integer")
            return 1
    else:
        num_segments = default_segments
    
    # Create counter and run analysis
    counter = WordFrequencyCounter(file_path, num_segments)
    
    if counter.run():
        print("\n" + "="*70)
        print("Analysis completed successfully!")
        print("="*70 + "\n")
        return 0
    else:
        print("\nAnalysis failed!")
        return 1


if __name__ == "__main__":
    sys.exit(main())
