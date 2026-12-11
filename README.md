# Sorting-Race-CISC121-FinalProject-customTkinter
Sorting Algorithm Race Arena is an interactive Python app that tests the efficiency of five sorting algorithms by putting them heada to head on the same set of inputs to keep it fair.

The program uses visual bar animations to show the progress of each algorithm. The user can control the array size, animation rate, input pattern, and Quicksort Pivot Choice to see how different conditions change the winner.

## Algorithms
The application compares:
- Bubble Sort
- Insertion Sort
- Selection Sort
- Merge Sort
- Quick Sort

## Features
- Visualizes 5 algorithms simultaneously
- Progress bars for each algorithm
- Live animations: blue bars are being *compared*, orange bars are being *changed*
- Displays comparisons, changes, and total steps for each algorithm in a Results Table
- Array size slider from 8 to 100
- Speed slider from 1 to 60 steps per frame
- Includes five input shapes: random, nearly-sorted, reversed, and many duplicates.
- Allows the user to switch Quicksort Pivot: either the last element(native) or random to eliminate any advantage.
- A final verdict that names the winner, how far off the slowest was, and a short explanation as to why it won.

## How it works
Each sorting algorithm in algorithms.py sorts its own copy of the data and logs each step as an event like ("compare", i, j) and ("swap", i, j). This log is played back in app.py, which updates the bars and counts. Since all of the algorithms are played back at the same rate, the race is always fair.

##Project Files
| Name | Role |
|------|------|
| app.py | The GUI: front-end, animations, controls, results table |
| algorithms.py | The five sorting algorithms and input shapes |

## Installation
1. Install Python 3.8 or newer from python.org. Tkinter comes with the standard installer
2. Install the required library (CustomTkinter):
   ```
    pip3 install customtkinter
    ```
    [Windows: pip install customtkinter][Linux: pip3 install customtkinter]

  
