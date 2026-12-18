# Multithreading Basics – Python

## About the Project

This project covers the basic concepts of **Multithreading in Python** using simple examples.

Multithreading allows multiple threads to execute concurrently within a single process.

It is particularly useful for I/O-bound tasks such as:
- Downloading files
- Uploading files
- Network requests
- Reading and writing files
- Background tasks

## Topics Covered

### 1. Basic Functions
- Creating normal functions
- Understanding sequential execution

### 2. Creating Threads
- `threading.Thread()`
- `start()`
- `join()`

### 3. Multiple Threads
- Running multiple threads
- Executing different functions concurrently

### 4. Thread Names
- Naming threads
- `current_thread()`

### 5. Thread Status
- `is_alive()`
- Checking thread execution status

### 6. Threading with Loops
- Running loops in different threads
- Concurrent execution

### 7. Thread Synchronization
- Understanding shared resources
- Using `Lock()`
- Preventing race conditions

### 8. Daemon Threads
- Creating background threads
- Understanding daemon execution

## Technologies Used

- Python
- threading module
- time module

## Installation and Execution

No external packages are required.

Run the program:

```bash
python multithreading.py
```

## Project Structure

```text
multithreading-basics/
│
├── multithreading.py
├── README.md
└── requirements.txt
```

## Learning Objectives

Understand how threads work, how to execute tasks concurrently, and how to protect shared resources.

These concepts are useful in:

- Backend Development
- Network Programming
- File Processing
- API Development
- Real-time Applications

## Author

Created as part of my Python learning journey.
