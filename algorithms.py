import random

NAMES = ["Bubble sort", "Insertion sort", "Selection sort",
         "Merge sort", "Quicksort"]


PATTERNS = ["random", "nearly-sorted", "already sorted",
            "reversed", "many duplicates"]

PIVOTS = ["last element (naive)", "random"]


def bubble_sort(a, events):
    n = len(a)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            events.append(("compare", i, i + 1))
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
                events.append(("swap", i, i + 1))
        if not swapped:      # already sorted, stop early
            break


def insertion_sort(a, events):
    for i in range(1, len(a)):
        j = i
        while j > 0:
            events.append(("compare", j - 1, j))
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                events.append(("swap", j - 1, j))
                j = j - 1
            else:
                break


def selection_sort(a, events):
    n = len(a)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            events.append(("compare", smallest, j))
            if a[j] < a[smallest]:
                smallest = j
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
            events.append(("swap", i, smallest))


def merge_sort(a, events):
    merge_sort_helper(a, 0, len(a), events)


def merge_sort_helper(a, lo, hi, events):
    if hi - lo < 2:
        return

    mid = (lo + hi) // 2
    merge_sort_helper(a, lo, mid, events)
    merge_sort_helper(a, mid, hi, events)

    left = a[lo:mid]
    right = a[mid:hi]
    i = 0
    j = 0
    k = lo

    while i < len(left) and j < len(right):
        events.append(("compare", lo + i, mid + j))
        if left[i] <= right[j]:
            a[k] = left[i]
            i = i + 1
        else:
            a[k] = right[j]
            j = j + 1
        events.append(("write", k, a[k]))
        k = k + 1

    while i < len(left):
        a[k] = left[i]
        i = i + 1
        events.append(("write", k, a[k]))
        k = k + 1

    while j < len(right):
        a[k] = right[j]
        j = j + 1
        events.append(("write", k, a[k]))
        k = k + 1

def quick_sort(a, events, pivot_mode):
    quick_sort_helper(a, 0, len(a) - 1, events, pivot_mode)


def quick_sort_helper(a, lo, hi, events, pivot_mode):
    if lo >= hi:
        return

    if pivot_mode == "random":
        r = random.randint(lo, hi)
        if r != hi:
            a[r], a[hi] = a[hi], a[r]
            events.append(("swap", r, hi))

    pivot = a[hi]
    p = lo

    for i in range(lo, hi):
        events.append(("compare", i, hi))
        if a[i] < pivot:
            if i != p:
                a[i], a[p] = a[p], a[i]
                events.append(("swap", i, p))
            p = p + 1

    if p != hi:
        a[p], a[hi] = a[hi], a[p]
        events.append(("swap", p, hi))

    quick_sort_helper(a, lo, p - 1, events, pivot_mode)
    quick_sort_helper(a, p + 1, hi, events, pivot_mode)

def run_sort(name, data, pivot_mode):
    """Sort a copy of data with the named algorithm; return the events."""
    a = list(data)
    events = []
    if name == "Bubble sort":
        bubble_sort(a, events)
    elif name == "Insertion sort":
        insertion_sort(a, events)
    elif name == "Selection sort":
        selection_sort(a, events)
    elif name == "Merge sort":
        merge_sort(a, events)
    elif name == "Quicksort":
        quick_sort(a, events, pivot_mode)
    return events


def make_data(size, pattern):
    """Return a list of size values arranged according to pattern."""
    data = list(range(1, size + 1)) # already sorted keeps this as is
    if pattern == "random":
        random.shuffle(data)
    elif pattern == "nearly-sorted":
        for count in range(max(1, size // 10)):
            i = random.randrange(size)
            j = random.randrange(size)
            data[i], data[j] = data[j], data[i]
    elif pattern == "reversed":
        data.reverse()
    elif pattern == "many duplicates":
        # only 5 distinct values, repeated and shuffled
        data = [random.randint(1, 5) for count in range(size)]
    return data