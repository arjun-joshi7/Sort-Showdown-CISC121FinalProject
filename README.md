# Sort-Showdown-CISC121-FinalProject-customTkinter




https://github.com/user-attachments/assets/ac4d2988-8b33-499d-bc61-3e4dfed24c8d




**Sort Showdown** is an interactive Python app that tests the efficiency of five sorting algorithms by putting them head-to-head on the same set of inputs to keep it fair.

The program uses visual bar animations to show the progress of each algorithm. The user can control the array size, animation rate, input shape, and Quicksort Pivot Choice to see how different conditions change the winner.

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
- Displays comparisons, changes, and total steps for each algorithm in a results table
- Array size slider from 8 to 100
- Speed slider from 1 to 60 steps per frame
- Includes five input shapes: random, nearly-sorted, reversed, and many duplicates.
- Allows the user to switch Quicksort Pivot: either the last element(native) or random to eliminate any advantage.
- A final verdict that names the winner, how far off the slowest was, and a short explanation as to why it won.

## How it Works
Each sorting algorithm in `algorithms.py` sorts its own copy of the data and logs each step as an event like `("compare", i, j)` and `("swap", i, j)`. This log is played back in app.py, which updates the bars and counts. Since all of the algorithms are played back at the same rate, the race is always fair.

## Project Files
| Name | What it contains |
|------|------|
| app.py | The GUI: front-end, animations, controls, results table |
| algorithms.py | The five sorting algorithms and input shapes |

## Installation
1. Install Python 3.8 or newer from python.org. Tkinter comes with the standard installer.
2. Install the required library (CustomTkinter):
   ```
    pip3 install customtkinter
    ```
    [Windows: pip install customtkinter][Linux: pip3 install customtkinter]

## How to Run 
1. Download/ clone this repository.
2. Open the project folder.
3. Make sure all Python files are in the same directory.
4. Run this in the terminal.
   ```
   python3 app.py
   ```
   [Windows: python app.py][Linux: python3 app.py]

## How to Use
1. Pick any **array size**, **speed**, **input shape**, and [optional] **Quicksort Pivot**.
2. Press  **▶ race** (or spacebar) and watch them go.
3. Use **step+1** to advance one step at a time, or **jump to finish** to skip the animation altogether.
4. When the race ends, read the results table and verdict.
5. Press **⟳ new array** to try again, or change the input shape and compare the results

Things worth trying:
- Reversed input with the naive pivot, then switch to the random pivot.
- Nearly-sorted input: insertion sort becomes very fast.
- n = 100 on random input to see the O(n²) sorts fall far behind.

## Lessons Learned
Through this project, I learned more about sorting algorithms and how their performance changes depending on the input type.

I also gained experience building a clean, efficient Python GUI using both standard Tkinter and CustomTkinter. One of the more difficult parts was getting the animations to work for the sorting algorithms, while keeping all five running independently.

I learned how to implement events to monitor changes and comparisons, to modify visual representations and show outcomes for each algorithm.

## Opportunities for Improvement
Some possible improvements for the future:
- Add more algorithms as options, and then choose which ones you want to race
- Let users type their own values
- Add a "prediction" feature so users can pick which algorithm they think would win before the race starts
- Add sfx
- A more full-fledged GUI to show a Podium of the top 3 + confetti when the race ends

## Wins
I am most proud of being able to run five algorithms simultaneously, side-by-side, while having a pleasing, modern GUI to display it

Building a GUI in general was a weakness of mine. The photo editor assignment helped me learn customtkinter well enough to be able to implement a working front end for a much more complex project.

I am also proud of the number of customization options, especially input patterns and Quicksort Pivot selection, as they really put me out of my comfort zone. 

