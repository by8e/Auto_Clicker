#ur average auto clicker (may contain bugs)
#report at @9fov on discord

import time
import tkinter as tk
from pathlib import Path
import keyboard
import pyautogui

logo = r"""
                     __                  .__  .__        __                    ___.           ___.           ______         
      _____   __ ___/  |_  ____     ____ |  | |__| ____ |  | ________________  \_ |__ ___.__. \_ |__ ___.__./  __  \  ____  
      \__  \ |  |  \   __\/  _ \  _/ ___\|  | |  |/ ___\|  |/ /\_  __ \_  __ \  | __ <   |  |  | __ <   |  |>      <_/ __ \ 
       / __ \|  |  /|  | (  <_> ) \  \___|  |_|  \  \___|    <  |  | \/|  | \/  | \_\ \___  |  | \_\ \___  /   --   \  ___/ 
 _____(____  /____/ |__|  \____/   \___  >____/__|\___  >__|_ \ |__|   |__|     |___  / ____|  |___  / ____\______  /\___  >
/_____/    \/                          \/             \/     \/                     \/\/           \/\/           \/     \/ """

#feel free to rename nd reuse
class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("clickrr")
        ico = Path(__file__).with_name("autoclicker.ico")
        if ico.exists():
            self.root.iconbitmap(str(ico))
        self.root.configure(bg="#000000")
        self.root.geometry("720x700")
        self.root.minsize(600, 580)
        self.root.resizable(True, True)
        self.run = False
        self.stop = False
        self.hook = None
        self.mv = tk.StringVar(value="mouse")
        self.tv = tk.StringVar(value="left")
        self.rv = tk.StringVar(value="10")
        self.hv = tk.StringVar(value="f6")
        self.sv = tk.StringVar(value="stopped")
        self.mode = "mouse"
        self.what = "left"
        self.rate = 10
        self.ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        threading.Thread(target=self.go, daemon=True).start()
        self.trig()
    def ui(self):
        bg = "#000000"
        box = "#151515"
        fg = "#ffffff"

        frame = tk.Frame(
            self.root,
            bg=bg,
            padx=28,
            pady=24,
        )
        frame.pack(fill="both", expand=True)
        tk.Label(
            frame,
            text=logo,
            font=("Consolas", 8),
            fg=fg,
            bg=bg,
            justify="left",
            anchor="w",
        ).pack(anchor="w", pady=(0, 14))
        tk.Label(
            frame,
            text="action type",
            font=("Segoe UI", 12),
            fg=fg,
            bg=bg,
        ).pack(anchor="w")
        mode_frame = tk.Frame(frame, bg=bg)
        mode_frame.pack(anchor="w", pady=(4, 14))
        self.mb = {}
        for mode in ("mouse", "keyboard"):
            b = tk.Button(
                mode_frame,
                text=f"○  {mode}",
                command=lambda value=mode: self.mode_pick(value),
                font=("Segoe UI", 14),
                bg=bg,
                fg=fg,
                relief="flat",
                bd=0,
                anchor="w",
                width=12,
                padx=0,
            )
            b.pack(side="left", padx=(0, 24))
            self.mb[mode] = b
        self.upd_modes()

        tk.Label(
            frame,
            text="mouse button or keyboard key",
            font=("Segoe UI", 12),
            fg=fg,
            bg=bg,
            anchor="w",
        ).pack(anchor="w")
        self.te = tk.Entry(
            frame,
            textvariable=self.tv,
            font=("Segoe UI", 13),
            fg=fg,
            bg=box,
            insertbackground=fg,
            relief="solid",
            bd=1,
        )
        self.te.pack(fill="x", ipady=7, pady=(4, 14))
        self.te.bind("<Return>", self.upd_target)
        self.te.bind("<FocusOut>", self.upd_target)
        tk.Label(
            frame,
            text="clicks per second",
            font=("Segoe UI", 12),
            fg=fg,
            bg=bg,
            anchor="w",
        ).pack(anchor="w")
        self.re = tk.Entry(
            frame,
            textvariable=self.rv,
            font=("Segoe UI", 13),
            fg=fg,
            bg=box,
            insertbackground=fg,
            relief="solid",
            bd=1,
        )
        self.re.pack(fill="x", ipady=7, pady=(4, 14))
        self.re.bind("<Return>", self.upd_rate)
        self.re.bind("<FocusOut>", self.upd_rate)
        tk.Label(
            frame,
            text="start/stop hotkey",
            font=("Segoe UI", 12),
            fg=fg,
            bg=bg,
            anchor="w",
        ).pack(anchor="w")
        trigger_frame = tk.Frame(frame, bg=bg)
        trigger_frame.pack(fill="x", pady=(4, 18))
        self.he = tk.Entry(
            trigger_frame,
            textvariable=self.hv,
            font=("Segoe UI", 13),
            fg=fg,
            bg=box,
            insertbackground=fg,
            relief="solid",
            bd=1,
        )
        self.he.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=7,
        )
        self.he.bind("<Return>", self.trig_entry)
        tk.Button(
            trigger_frame,
            text="set trigger",
            command=self.trig_entry,
            font=("Segoe UI", 12),
            fg=fg,
            bg=box,
            relief="solid",
            bd=1,
            padx=18,
            pady=8,
        ).pack(side="left", padx=(10, 0))

        self.start = tk.Button(
            frame,
            text="start",
            command=self.toggle,
            font=("Segoe UI", 12),
            fg=fg,
            bg=box,
            relief="solid",
            bd=1,
            padx=18,
            pady=8,
        )
        self.start.pack(fill="x", pady=(0, 14))
        status_frame = tk.LabelFrame(
            frame,
            text="status",
            font=("Segoe UI", 11, "bold"),
            fg=fg,
            bg=bg,
            bd=1,
            relief="solid",
            padx=10,
            pady=8,
        )
        status_frame.pack(fill="x")
        tk.Label(
            status_frame,
            textvariable=self.sv,
            font=("Segoe UI", 12, "bold"),
            fg=fg,
            bg=bg,
            anchor="w",
            justify="left",
            wraplength=620,
        ).pack(fill="x")
        tk.Label(
            frame,
            text="report bugs at @9fov on discord "
            "pyautogui if needed.",
            font=("Segoe UI", 10),
            fg="#8a8a8a",
            bg=bg,
            anchor="w",
            justify="left",
            wraplength=620,
        ).pack(anchor="w", pady=(14, 0))
    def mode_pick(self, mode):
        self.mv.set(mode)
        self.mode = mode
        if mode == "mouse":
            self.what = "left"
            self.tv.set("left")
        self.upd_modes()
        self.sv.set(f"{mode} mode")
    def upd_modes(self):
        for mode, b in self.mb.items():
            selected = mode == self.mv.get()
            dot = "●" if selected else "○"
            color = "#ffffff" if selected else "#8a8a8a"
            b.configure(
                text=f"{dot}  {mode}",
                fg=color,
            )

    def upd_target(self, _event=None):
        value = self.tv.get().strip().lower()
        if self.mv.get() == "mouse" and value not in {
            "left",
            "right",
            "middle",
        }:
            self.sv.set("mouse; use left, right, or mid")
            return "break"
        if not value:
            self.sv.set("enter a key // button")
            return "break"
        self.what = value
        self.sv.set(f"target: {value}")
        return "break"
    def upd_rate(self, _event=None):
        self.rate = float(self.rv.get())
        return "break"
    def trig_entry(self, _event=None):
        self.trig()
        return "break"
    def untrig(self):
        if self.hook is not None:
            keyboard.unhook(self.hook)
            self.hook = None
    def trig(self):
        key = self.hv.get().strip().lower()
        if not key:
            return
        self.untrig()
        self.hook = keyboard.on_press_key(
            key,
            self.press,
            suppress=False,
        )
        self.sv.set(f"hotkey: {key}")
    def press(self, _event):
        if self.run:
            self._running(False)
        else:
            self._running(True)
    def _running(self, value):
        if value:
            self.run = True
            self.start.configure(text="stop")
            self.sv.set("running")
        else:
            self.run = False
            self.start.configure(text="start")
            self.sv.set("stopped")
    def toggle(self):
        if self.run:
            self._running(False)
        else:
            self.upd_target()
            self.upd_rate()
            if self.mv.get() == "mouse" and self.what not in {
                "left",
                "right",
                "middle",
            }:
                return
            self._running(True)
    def go(self):
        while not self.stop:
            if self.run:
                if self.mode == "mouse":
                    pyautogui.click(button=self.what)
                else:
                    keyboard.press_and_release(self.what)
                time.sleep(1 / self.rate)
            else:
                time.sleep(.05)
    def close(self):
        self.stop = True
        self._running(False)
        self.untrig()
        self.root.destroy()
    def show(self):
        self.root.mainloop()
if __name__ == "__main__":
    App().show()
