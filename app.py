import threading
import queue
from pathlib import Path
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, StringVar, IntVar

from resize_engine import ResizeConfig, run_resize


class WebPrepImageApp:
    def __init__(self, root):
        self.root = root
        root.title("WebPrepImage")
        root.geometry("760x520")

        self.log_queue = queue.Queue()

        # --- variables ---
        self.input_dir = StringVar()
        self.output_dir = StringVar()

        self.max_edge = IntVar(value=2000)
        self.max_kb = IntVar(value=500)
        self.start_quality = IntVar(value=88)
        self.min_quality = IntVar(value=65)

        self.copyright_text = StringVar(value="")
        self.artist = StringVar(value="")

        self.build_ui()
        self.root.after(100, self.process_log_queue)

    def build_ui(self):
        pad = {"padx": 8, "pady": 6}

        frame = ttk.Frame(self.root)
        frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        # --- directories ---
        ttk.Label(frame, text="Input Directory").grid(row=0, column=0, sticky=W)
        ttk.Entry(frame, textvariable=self.input_dir, width=60).grid(row=0, column=1, **pad)
        ttk.Button(frame, text="Browse", command=self.pick_input).grid(row=0, column=2)

        ttk.Label(frame, text="Output Directory").grid(row=1, column=0, sticky=W)
        ttk.Entry(frame, textvariable=self.output_dir, width=60).grid(row=1, column=1, **pad)
        ttk.Button(frame, text="Browse", command=self.pick_output).grid(row=1, column=2)

        ttk.Separator(frame).grid(row=2, column=0, columnspan=3, sticky=EW, pady=10)

        # --- options ---
        ttk.Label(frame, text="Max long edge (px)").grid(row=3, column=0, sticky=W)
        ttk.Entry(frame, textvariable=self.max_edge, width=10).grid(row=3, column=1, sticky=W)

        ttk.Label(frame, text="Max file size (KB)").grid(row=4, column=0, sticky=W)
        ttk.Entry(frame, textvariable=self.max_kb, width=10).grid(row=4, column=1, sticky=W)

        ttk.Label(frame, text="Start JPEG quality").grid(row=5, column=0, sticky=W)
        ttk.Entry(frame, textvariable=self.start_quality, width=10).grid(row=5, column=1, sticky=W)

        ttk.Label(frame, text="Min JPEG quality").grid(row=6, column=0, sticky=W)
        ttk.Entry(frame, textvariable=self.min_quality, width=10).grid(row=6, column=1, sticky=W)

        ttk.Label(frame, text="Copyright").grid(row=7, column=0, sticky=W)
        ttk.Entry(frame, textvariable=self.copyright_text, width=60).grid(row=7, column=1, columnspan=2, **pad)

        ttk.Label(frame, text="Artist").grid(row=8, column=0, sticky=W)
        ttk.Entry(frame, textvariable=self.artist, width=60).grid(row=8, column=1, columnspan=2, **pad)

        ttk.Button(frame, text="Go", bootstyle=SUCCESS, command=self.start).grid(
            row=9, column=0, columnspan=3, pady=12
        )

        ttk.Separator(frame).grid(row=10, column=0, columnspan=3, sticky=EW, pady=8)

        # --- log ---
        self.log = ttk.Text(frame, height=12)
        self.log.grid(row=11, column=0, columnspan=3, sticky=NSEW)

        frame.rowconfigure(11, weight=1)
        frame.columnconfigure(1, weight=1)

    def pick_input(self):
        d = filedialog.askdirectory()
        if d:
            self.input_dir.set(d)

    def pick_output(self):
        d = filedialog.askdirectory()
        if d:
            self.output_dir.set(d)

    def start(self):
        if not self.input_dir.get() or not self.output_dir.get():
            self.log_line("ERROR: Input and output directories are required")
            return

        cfg = ResizeConfig(
            input_dir=Path(self.input_dir.get()),
            output_dir=Path(self.output_dir.get()),
            max_edge=self.max_edge.get(),
            max_kb=self.max_kb.get(),
            start_quality=self.start_quality.get(),
            min_quality=self.min_quality.get(),
            copyright_text=self.copyright_text.get(),
            artist=self.artist.get(),
        )

        self.log_line("Starting resize...")
        t = threading.Thread(target=run_resize, args=(cfg, self.log_queue.put), daemon=True)
        t.start()

    def log_line(self, text):
        self.log.insert(END, text + "\n")
        self.log.see(END)

    def process_log_queue(self):
        while not self.log_queue.empty():
            self.log_line(self.log_queue.get())
        self.root.after(100, self.process_log_queue)


if __name__ == "__main__":
    root = ttk.Window(themename="litera")
    app = WebPrepImageApp(root)
    root.mainloop()
