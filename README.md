# DSA Practice in Python

A structured collection of Data Structures and Algorithms (DSA) implementations and problem-solving exercises written in Python. This repository covers core algorithmic patterns—including hash maps, two pointers, sliding windows, stacks, queues, heaps, recursion, sorting, and number theory—implemented from scratch using Python's standard library.

---

## Repository Contents

### Arrays, Hashing & Sets
| File | Algorithm / Technique | Description | Time | Space |
| :--- | :--- | :--- | :---: | :---: |
| `anagrams.py` | Frequency Counting (`collections.Counter`) | Tracks shoe-size inventory and calculates total revenue from customer requests (HackerRank `collections.Counter()`). | $O(N + M)$ | $O(U)$ |
| `de_duplication.py` | Hash Set Lookup | Filters duplicate email signups while preserving original insertion order. | $O(N)$ | $O(N)$ |
| `frequence_count.py` | Dictionary Frequency Map | Counts occurrences of items in a list of restaurant orders using manual dictionary lookups. | $O(N)$ | $O(K)$ |
| `GroupAnagrams.py` | Character Count Hashing (`defaultdict`) | Groups anagram strings together using a 26-element lowercase character frequency tuple/string key. | $O(N \cdot K)$ | $O(N \cdot K)$ |
| `longestCommonPrefix.py` | Vertical Character Scanning | Finds the longest shared prefix string across an array of words. | $O(S)$ | $O(1)$ |
| `MergeIntervals.py` | Sorting + Greedy Interval Merging | Sorts intervals by start time and merges overlapping ranges in a single pass. | $O(N \log N)$ | $O(N)$ |
| `MissingNum.py` | Gauss Summation Formula | Finds the missing integer in range $[0, n]$ by comparing expected sum $\frac{n(n+1)}{2}$ against actual sum. | $O(N)$ | $O(1)$ |
| `TopKFrequent.py` | Bucket Sort + Frequency Map | Groups numbers into frequency buckets (`0` to `n`) to extract elements ordered from highest to lowest frequency. | $O(N)$ | $O(N)$ |
| `threeSum.py` | Hash Map Complement Lookup | Searches for a triplet summing to a target value by pairing adjacent elements with a seen-values lookup table. | $O(N)$ | $O(N)$ |
| `two_sum.py` | Hash Map & Hash Set Lookups | Implements two variations of Two Sum: returning matching indices via a dictionary and matching values via a set. | $O(N)$ | $O(N)$ |
| `two_sum_by_pointers.py` | Converging Two Pointers | Finds two numbers summing to a target in a sorted list using `left` and `right` boundary pointers. | $O(N)$ | $O(1)$ |
| `TwoSum.py` | Hash Map / Array Lookup | Additional Two Sum implementation variant. | $O(N)$ | $O(N)$ |
| `twoSum_by_Twopointers.py` | Two Pointers | Additional Two Pointers implementation variant for Two Sum. | $O(N)$ | $O(1)$ |

---

### Sliding Window
| File | Algorithm / Technique | Description | Time | Space |
| :--- | :--- | :--- | :---: | :---: |
| `sliding_windows.py` | Fixed-Size Sliding Window | Computes the maximum sum of any contiguous subarray of size $k$ by subtracting the outgoing left element and adding the incoming right element. | $O(N)$ | $O(1)$ |

---

### Stacks, Queues & Heaps
| File | Data Structure | Description | Time (Ops) | Space |
| :--- | :--- | :--- | :---: | :---: |
| `valid_paranthesis.py` | Stack (`list`) + Hash Map | Validates balanced brackets (`()`, `{}`, `[]`) by matching closing delimiters against the top of a LIFO stack. | $O(N)$ | $O(N)$ |
| `queue.py` | FIFO Queue (`collections.deque`) | Custom `Queue` class supporting $O(1)$ `enqueue`, `dequeue`, `front`, `isempty`, and size tracking. | $O(1)$ | $O(N)$ |
| `priority_queue.py` | Min-Heap (`heapq`) | Models a hospital triage queue using `(priority, condition)` tuples where lower numbers represent higher urgency. | $O(\log N)$ | $O(N)$ |

---

### Recursion
| File | Concept | Description | Time | Space |
| :--- | :--- | :--- | :---: | :---: |
| `recursion.py` | Base Case & Call Stack Mechanics | Demonstrates recursive state reduction via countdown (`eat_mangoes`) and `factorial(n)` functions. | $O(N)$ | $O(N)$ |
| `fibo.py` | Recursive Branching | Computes the $n$-th Fibonacci number using standard binary recursion. | $O(2^N)$ | $O(N)$ |

---

### Sorting & Number Theory
| File | Algorithm / Technique | Description | Time | Space |
| :--- | :--- | :--- | :---: | :---: |
| `BubbleSort.py` | Comparison Sorting | Sorts a list of integers in ascending order via repeated adjacent swaps. | $O(N^2)$ | $O(1)$ |
| `PrimeFactors.py` | Trial Division | Decomposes an integer $n$ into its prime factors by testing divisors up to $\sqrt{n}$. | $O(\sqrt{N})$ | $O(\log N)$ |
| `SieveOfEratosthenes.py` | Boolean Prime Sieve | Generates all prime numbers below a given limit $n$ by iteratively marking multiples of each prime. | $O(N \log \log N)$ | $O(N)$ |

---

## Getting Started

### Prerequisites
- Python 3.10+ (uses built-in generic type hints such as `list[int]` and `dict[int, int]`)

### Running the Scripts
Clone the repository and run any file directly from your terminal:

```bash
git clone https://github.com/Imran-shoukat/dsa-practice-python.git
cd dsa-practice-python/dsa_practice
python valid_paranthesis.py
