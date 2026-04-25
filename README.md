# 🧠 GOIT CS HW-05 — Async Processing & MapReduce

## 📌 Project Overview

This project demonstrates two independent tasks:

1. **Asynchronous file sorting system**
2. **MapReduce word frequency analysis with visualization**

It is designed to practice:
- asynchronous programming in Python
- multithreading
- MapReduce paradigm
- file system automation
- data visualization

---

# 🟦 Task 1 — Async File Sorter

## 📌 Description

This script reads all files from a user-defined source folder and sorts them into subfolders in the output directory based on file extensions.

Sorting is performed using asynchronous techniques for improved performance.

---

## ⚙️ Features

- Recursive folder scanning
- File sorting by extension
- Asynchronous execution (`asyncio`)
- Command-line arguments (`argparse`)
- Error logging
- Clean folder structure output

---

## 🚀 How to Run

```bash
cd task_1_async_sorter
python async_sorter.py input_folder output_folder
```
### Example 
```bash
python task_1_async_sorter/async_sorter.py ./input ./output
```

# 🟦  Task 2 — MapReduce Word Frequency Analysis

## 📌 Description

This script:
- downloads text from a URL
- analyzes word frequency using MapReduce approach
- uses multithreading for parallel processing
- visualizes top words using a bar chart

## ⚙️ Features
- Text download from URL (requests)
- MapReduce implementation (map + reduce)
- Multithreading (threading)
- Word frequency calculation
- Data visualization (matplotlib)

## How to Run

```bash
cd task_2_mapreduce
python main.py
```

## Output
- Top 10 most frequent words
- Bar chart visualization
- Console output with processing steps

## Project Structure

goit-cs-hw-05/
│
├── task_1_async_sorter/
│   ├── async_sorter.py
│   ├── input/
│   ├── output/
│
├── task_2_mapreduce/
│   ├── main.py
│   ├── mapreduce_wordcount.py
│   ├── visualize.py
│
├── README.md
├── .gitignore

## Requirements

Install dependencies:

```bash
pip install requests matplotlib
```

## Key Concepts Used
- Asynchronous programming (asyncio)
- Threading
- MapReduce paradigm
- File system automation
- Data visualization
- CLI argument parsing