import math
import tkinter as tk
import customtkinter as ctk

from algorithms import NAMES, PATTERNS, PIVOTS, make_data, run_sort

# settings
CANVAS_W = 310
CANVAS_H = 94
FRAME_MS = 20
MEDALS = ["1st", "2nd", "3rd", "4th", "5th"]

#colour values
PAGE = "#F1F0F2"
CARD = "#E1DFE8"
BORDER = "#D3D1E3"
TRACK = "#D4D0E8"
TEXT = "#2b2b2b"
MUTED = "#7a7468"
ACCENT = "#4D55CC"
ACCENT_DARK = "#211C84"     # hover colour for accent things
HOVER = "#E5E4F7"           # hover colour for unselected pills
BAR = "#5a554b"
COMPARING = "#3b6fd4"
CHANGING = "#e0702b"
DONE = "#43CC6E"
FINISH_COLORS = {
    "Bubble sort": "#3478F6",
    "Insertion sort": "#E58A28",
    "Selection sort": "#8A63D2",
    "Merge sort": "#169B83",
    "Quicksort": "#D65A72"
}

PATTERN_NOTES = {
    "random": "The faster O(n log n) algorithms usually handle random data "
          "better, especially when the array gets bigger. Try n = 100.",
    "nearly-sorted": "Insertion sort works really well here because most of "
                 "the values are already in the right spot.",
    "already sorted": "Bubble and insertion sort finish quickly when the data "
                  "is already sorted. Quicksort can struggle with a last "
                  "element pivot.",
    "reversed": "Bubble and insertion sort have to do a lot more work here. "
            "Quicksort can also slow down when using the last element "
            "as its pivot.",
    "many duplicates": "There are only 5 different values, so quicksort can "
                   "have trouble splitting the data evenly."
}

#window
ctk.set_appearance_mode("light")
root = ctk.CTk()
root.title("Sort Showdown")
root.configure(fg_color=PAGE)


page = ctk.CTkFrame(root, fg_color=PAGE, corner_radius=0)
page.pack(fill="both", expand=True, padx=14, pady=12)


FONT = "Menlo"
F_HINT = ctk.CTkFont(family=FONT, size=12)
F_BODY = ctk.CTkFont(family=FONT, size=14)
F_TEXT = ctk.CTkFont(family=FONT, size=15)
F_LEGEND = ctk.CTkFont(family=FONT, size=13, weight="bold")
F_LANE = ctk.CTkFont(family=FONT, size=15, weight="bold")
F_HEADER = ctk.CTkFont(family=FONT, size=16, weight="bold")
F_VALUE = ctk.CTkFont(family=FONT, size=17, weight="bold")

size_var = tk.IntVar(value=35)
speed_var = tk.IntVar(value=5)
pattern_var = tk.StringVar(value=PATTERNS[0])
pivot_var = tk.StringVar(value=PIVOTS[0])
info_var = tk.StringVar()
verdict_var = tk.StringVar()


state = {"running": False, "after_id": None, "size_job": None, "data": [], "start_button": None}

lanes = []            # one dictionary per algorithm
table_cells = []
pattern_pills = []
pivot_pills = []


def set_label(label, text, color):
    key = (text, color)
    if getattr(label, "last_shown", None) != key:
        label.last_shown = key
        label.configure(text=text, text_color=color)


# sorting lanes
def make_lane(parent, name):

    frame = ctk.CTkFrame(parent, fg_color=CARD, corner_radius=0)
    title = ctk.CTkLabel(frame, text="", text_color=TEXT, anchor="w",
                         font=F_LANE)
    title.pack(fill="x")
    progress = ctk.CTkProgressBar(frame, width=CANVAS_W, height=6,
                                  fg_color=TRACK, progress_color=DONE,
                                  border_width=0)
    progress.set(0)
    progress.pack(pady=(3, 4))

    canvas = tk.Canvas(frame, width=CANVAS_W, height=CANVAS_H, bg=CARD,
                       highlightthickness=0)
    canvas.pack()

    lane = {"name": name, "short": name.split()[0], "frame": frame,
            "title": title, "progress": progress, "canvas": canvas}
    return lane


def load_lane(lane, data, pivot_mode):
    lane["events"] = run_sort(lane["name"], data, pivot_mode)
    lane["pos"] = 0                      # next event to replay
    lane["display"] = list(data)
    lane["comparisons"] = 0
    lane["changes"] = 0
    lane["finished"] = False
    lane["winner"] = False
    lane["medal"] = ""
    lane["marks"] = {}                   # position -> highlight colour
    lane["low"] = min(data)
    lane["high"] = max(data)
    lane["bar_w"] = CANVAS_W / len(data)
    lane["shown"] = None                 # progress value currently drawn

    lane["canvas"].delete("all")
    lane["rects"] = []
    for k in range(len(data)):
        rect = lane["canvas"].create_rectangle(0, 0, 0, 0, width=0)
        lane["rects"].append(rect)
    draw_lane(lane)


def step_lane(lane):
    if lane["finished"]:
        return
    events = lane["events"]

    if lane["pos"] >= len(events):
        lane["finished"] = True
        lane["marks"] = {}
        return

    kind, i, j = events[lane["pos"]]
    lane["pos"] = lane["pos"] + 1
    a = lane["display"]

    if kind == "compare":
        lane["comparisons"] = lane["comparisons"] + 1
        lane["marks"] = {i: COMPARING, j: COMPARING}
    elif kind == "swap":
        a[i], a[j] = a[j], a[i]
        lane["changes"] = lane["changes"] + 1
        lane["marks"] = {i: CHANGING, j: CHANGING}
    elif kind == "write":
        a[i] = j
        lane["changes"] = lane["changes"] + 1
        lane["marks"] = {i: CHANGING}
    else:
        raise ValueError(f"Unknown event: {kind}")


def lane_steps(lane):
    return lane["comparisons"] + lane["changes"]


def draw_lane(lane):
    a = lane["display"]
    n = len(a)
    span = lane["high"] - lane["low"] + 1
    gap = 0
    if lane["bar_w"] > 4:
        gap = 1

    for k in range(n):
        if lane["finished"]:
            color = FINISH_COLORS[lane["name"]]
        elif k in lane["marks"]:
            color = lane["marks"][k]
        else:
            color = BAR
        height = (a[k] - lane["low"] + 1) / span * (CANVAS_H - 6)
        x0 = k * lane["bar_w"]
        lane["canvas"].coords(lane["rects"][k], x0, CANVAS_H - height,
                              x0 + lane["bar_w"] - gap, CANVAS_H)
        lane["canvas"].itemconfig(lane["rects"][k], fill=color)

    # update the progress bar (CTkProgressBar.set takes a number from 0 to 1)
    if lane["finished"]:
        fraction = 1
    elif lane["events"]:
        fraction = lane["pos"] / len(lane["events"])
    else:
        fraction = 0

    if lane["shown"] != fraction:
        lane["progress"].set(fraction)
        lane["shown"] = fraction

    title = lane["name"]
    if lane["medal"] != "":
        title = lane["medal"] + " " + title
    title_color = TEXT
    if lane["finished"]:
        title_color = FINISH_COLORS[lane["name"]]
    set_label(lane["title"], title, title_color)



# buttons n sliders
def style_pill(pill, selected):
    if selected:
        pill.configure(fg_color=ACCENT, hover_color=ACCENT_DARK,
                       text_color="white", border_color=ACCENT)
    else:
        pill.configure(fg_color=PAGE, hover_color=HOVER,
                       text_color=TEXT, border_color=BORDER)


def make_pill(parent, text, command, selected, widest_text=None):
    if widest_text is None:
        widest_text = text
    width = F_BODY.measure(widest_text) + 30     # CTkButton needs a width
    pill = ctk.CTkButton(parent, text=text, command=command, font=F_BODY,
                         width=width, height=30, corner_radius=15,
                         border_width=1)
    style_pill(pill, selected)
    return pill


def highlight(pills, chosen_text):
    for pill in pills:
        style_pill(pill, pill.cget("text") == chosen_text)


def pick_pattern(text):
    pattern_var.set(text)
    highlight(pattern_pills, text)
    new_data()


def pick_pivot(text):
    pivot_var.set(text)
    highlight(pivot_pills, text)
    reset()


def make_slider(parent, label, variable, low, high, low_hint, high_hint,
                unit, command):
    box = ctk.CTkFrame(parent, fg_color=PAGE, corner_radius=0)
    head = ctk.CTkFrame(box, fg_color=PAGE, corner_radius=0)
    head.pack(fill="x")
    ctk.CTkLabel(head, text=label, text_color=MUTED, font=F_BODY).pack(side="left")
    ctk.CTkLabel(head, text=unit, text_color=MUTED, font=F_BODY).pack(side="right")
    ctk.CTkLabel(head, textvariable=variable, text_color=ACCENT,
                 font=F_VALUE).pack(side="right", padx=(0, 8))

    def moved(value):
        variable.set(int(round(value)))
        if command is not None:
            command(variable.get())

    slider = ctk.CTkSlider(box, from_=low, to=high, number_of_steps=high - low,
                           command=moved, height=18,
                           fg_color=TRACK, progress_color=ACCENT,
                           button_color=ACCENT, button_hover_color=ACCENT_DARK)
    slider.set(variable.get())
    slider.pack(fill="x", pady=(4, 2))

    hints = ctk.CTkFrame(box, fg_color=PAGE, corner_radius=0)
    hints.pack(fill="x")
    ctk.CTkLabel(hints, text=low_hint, text_color=MUTED, font=F_HINT).pack(side="left")
    ctk.CTkLabel(hints, text=high_hint, text_color=MUTED, font=F_HINT).pack(side="right")
    return box



# layout
def build_lanes():
    card = ctk.CTkFrame(page, fg_color=CARD, border_color=BORDER,
                        border_width=1, corner_radius=12)
    card.pack(fill="x")
    grid = ctk.CTkFrame(card, fg_color=CARD, corner_radius=0)
    grid.pack(padx=10, pady=8)
    for col in range(6):                 # 6 equal columns; each lane uses 2
        grid.grid_columnconfigure(col, uniform="v", weight=1)

    positions = [(0, 0), (0, 2), (0, 4), (1, 1), (1, 3)]   # (row, column)
    for k in range(len(NAMES)):
        lane = make_lane(grid, NAMES[k])
        row, col = positions[k]
        lane["frame"].grid(row=row, column=col, columnspan=2, padx=6, pady=4)
        lanes.append(lane)


def build_legend():
    legend = ctk.CTkFrame(page, fg_color=PAGE, corner_radius=0)
    legend.pack(fill="x", pady=(10, 0))
    ctk.CTkLabel(legend, text="Each lane sorts its own copy of the same array.   ",
                 text_color=TEXT, font=F_BODY).pack(side="left")
    ctk.CTkLabel(legend, text="■ compared   ", text_color=COMPARING,
                 font=F_LEGEND).pack(side="left")
    ctk.CTkLabel(legend, text="■ written   ", text_color=CHANGING,
                 font=F_LEGEND).pack(side="left")


def build_controls():
    global_frame = ctk.CTkFrame(page, fg_color=PAGE, corner_radius=0)
    global_frame.pack(fill="x", pady=(6, 0))

    sliders = ctk.CTkFrame(global_frame, fg_color=PAGE, corner_radius=0)
    sliders.pack(fill="x")
    sliders.columnconfigure(0, weight=1, uniform="s")
    sliders.columnconfigure(1, weight=1, uniform="s")
    make_slider(sliders, "array size", size_var, 8, 100, "8", "100", "",
                size_changed).grid(row=0, column=0, sticky="ew", padx=(0, 16))
    make_slider(sliders, "speed", speed_var, 1, 60, "slow-mo", "blink",
                "steps/frame", None).grid(row=0, column=1, sticky="ew", padx=(16, 0))

    ctk.CTkLabel(global_frame, text="input shape", text_color=MUTED,
                 font=F_HEADER).pack(anchor="w", pady=(8, 2))
    row1 = ctk.CTkFrame(global_frame, fg_color=PAGE, corner_radius=0)
    row1.pack(anchor="w")
    for text in PATTERNS:
        pill = make_pill(row1, text, lambda t=text: pick_pattern(t),
                         text == pattern_var.get())
        pill.pack(side="left", padx=(0, 6))
        pattern_pills.append(pill)

    ctk.CTkLabel(global_frame, text="quicksort pivot", text_color=MUTED,
                 font=F_HEADER).pack(anchor="w", pady=(8, 2))
    row2 = ctk.CTkFrame(global_frame, fg_color=PAGE, corner_radius=0)
    row2.pack(anchor="w")
    for text in PIVOTS:
        pill = make_pill(row2, text, lambda t=text: pick_pivot(t),
                         text == pivot_var.get())
        pill.pack(side="left", padx=(0, 6))
        pivot_pills.append(pill)

    buttons = ctk.CTkFrame(global_frame, fg_color=PAGE, corner_radius=0)
    buttons.pack(anchor="w", pady=(10, 0))
    start_button = make_pill(buttons, "▶ race", toggle, False,
                             widest_text="❚❚ pause")
    start_button.pack(side="left", padx=(0, 6))
    make_pill(buttons, "step +1", step_once, False).pack(side="left", padx=(0, 6))
    make_pill(buttons, "↦ jump to finish", jump, False).pack(side="left", padx=(0, 6))
    make_pill(buttons, "⟳ new array", new_data, False).pack(side="left")
    state["start_button"] = start_button

    ctk.CTkLabel(buttons, textvariable=info_var, text_color=MUTED,
                 font=F_BODY).pack(side="left", padx=(16, 0))


def build_table():
    table = ctk.CTkFrame(page, fg_color=PAGE, corner_radius=0)
    table.pack(fill="x", pady=(8, 0))
    table.columnconfigure(0, weight=3)
    for c in range(1, 4):
        table.columnconfigure(c, weight=1)

    heads = ["algorithm", "compares", "changes", "steps"]
    for c in range(4):
        side = "e"
        if c == 0:
            side = "w"
        ctk.CTkLabel(table, text=heads[c], text_color=MUTED, font=F_HEADER,
                     anchor=side).grid(row=0, column=c, sticky="ew", padx=6, pady=2)

    for k in range(len(lanes)):
        r = k + 1
        ctk.CTkFrame(table, fg_color=BORDER, height=1, corner_radius=0).grid(
            row=2 * r - 1, column=0, columnspan=4, sticky="ew")
        row_labels = []
        for c in range(4):
            side = "e"
            if c == 0:
                side = "w"
            label = ctk.CTkLabel(table, text="", text_color=TEXT,
                                 font=F_TEXT, anchor=side)
            label.grid(row=2 * r, column=c, sticky="ew", padx=6, pady=2)
            row_labels.append(label)
        table_cells.append(row_labels)


def build_verdict():
    box = ctk.CTkFrame(page, fg_color=PAGE, corner_radius=0)
    box.pack(fill="x", pady=(10, 0))
    ctk.CTkFrame(box, fg_color=ACCENT, width=3, height=1,
                 corner_radius=0).pack(side="left", fill="y")
    ctk.CTkLabel(box, textvariable=verdict_var, text_color=TEXT, justify="left",
                 anchor="w", wraplength=3 * CANVAS_W, font=F_TEXT
                 ).pack(side="left", padx=12, pady=4)



# make a new list of numbers
def size_changed(value):
    #stop it from rebuilding every time the slider moves
    if state["size_job"] is not None:
        root.after_cancel(state["size_job"])
    state["size_job"] = root.after(150, new_data)


def new_data():
    state["size_job"] = None
    state["data"] = make_data(size_var.get(), pattern_var.get())
    reset()



# running the race
def all_finished():
    for lane in lanes:
        if not lane["finished"]:
            return False
    return True


def toggle(event=None):
    if state["running"]:
        pause()
    else:
        start()


def start():
    if all_finished():
        reset()
    state["running"] = True
    state["start_button"].configure(text="❚❚ pause")
    verdict_var.set("Racing...")
    tick()


def pause():
    state["running"] = False
    if state["after_id"] is not None:
        root.after_cancel(state["after_id"])
        state["after_id"] = None
    state["start_button"].configure(text="▶ race")


def reset():
    pause()
    for lane in lanes:
        load_lane(lane, state["data"], pivot_var.get())
    n = len(state["data"])
    info_var.set(f"n {n}   input {pattern_var.get()}   "
                 f"n·log₂n ≈ {round(n * math.log2(n)):,}   "
                 f"n²/2 = {round(n * n / 2):,}")
    verdict_var.set("Press race to start. Every lane gets the same "
                    "number of steps per frame.")
    update_table()


def step_once():
    if state["running"]:
        pause()
    if all_finished():
        return
    advance(1, True)
    if all_finished():
        finish()


def jump():
    if all_finished():
        reset()
    pause()
    while not all_finished():
        advance(1000, False)
    finish()


def tick():
    state["after_id"] = None
    if not state["running"]:
        return
    advance(speed_var.get(), True)
    if all_finished():
        finish()
    else:
        state["after_id"] = root.after(FRAME_MS, tick)


def advance(steps, redraw):
    for count in range(steps):
        if all_finished():
            break
        for lane in lanes:
            if not lane["finished"]:
                step_lane(lane)
    if redraw:
        for lane in lanes:
            draw_lane(lane)
        update_table()



# showing the results
def update_table():
    for k in range(len(lanes)):
        lane = lanes[k]
        name = lane["short"]

        if lane["medal"] != "":
            name = lane["medal"] + " " + name

        values = [
            name,
            f"{lane['comparisons']:,}",
            f"{lane['changes']:,}",
            f"{lane_steps(lane):,}"
        ]

        color = TEXT
        if lane["winner"]:
            color = ACCENT

        for c in range(4):
            set_label(table_cells[k][c], values[c], color)



def finish():
    pause()
    ranked = sorted(lanes, key=lane_steps)
    best = lane_steps(ranked[0])

    place = 0
    previous = None
    for index in range(len(ranked)):
        lane = ranked[index]
        if lane_steps(lane) != previous:       # ties share a place
            place = index + 1
            previous = lane_steps(lane)
        lane["medal"] = MEDALS[place - 1]
        lane["winner"] = (lane_steps(lane) == best)

    for lane in lanes:
        draw_lane(lane)
    update_table()
    verdict_var.set(make_verdict(ranked))


def make_verdict(ranked):
    best = ranked[0]
    worst = ranked[-1]
    if lane_steps(worst) == lane_steps(best):
        head = "Everyone tied."
    else:
        winners = []
        for lane in ranked:
            if lane_steps(lane) == lane_steps(best):
                winners.append(lane["name"])
        verb = "wins"
        if len(winners) > 1:
            verb = "tie"
        ratio = lane_steps(worst) / lane_steps(best)
        head = (" and ".join(winners) + " " + verb + ", " + worst["name"] +
                f" needed {ratio:.1f}× as many steps.")
    return head + " " + PATTERN_NOTES[pattern_var.get()]


# main
build_lanes()
build_legend()
build_controls()
build_table()
build_verdict()
new_data()
root.bind("<space>", toggle)
root.mainloop()