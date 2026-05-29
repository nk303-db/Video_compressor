import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
import subprocess
import os
import time
import re
import threading
import queue
try:
    import psutil
except Exception:
    psutil = None


class VideoCompressor:
    def __init__(self, root):
        self.root = root
        self.root.title("Ultra Video Compressor")
        self.root.geometry("500x300")
        self.root.resizable(True, True)

        self.files = []

        # =========================
        # タイトル
        # =========================
        title_frame = tk.Frame(root)
        title_frame.pack(fill="x", padx=2, pady=2)

        title = tk.Label(
            title_frame,
            text="動画圧縮ツール",
            font=("Meiryo", 12, "bold"),
            anchor="w",
        )
        title.pack(side=tk.LEFT)

        self.progress_label = tk.Label(
            title_frame,
            text="",
            font=("Meiryo", 9),
            anchor="e",
        )
        # 通常時は非表示（必要時に pack する）

        # =========================
        # メイン横並び
        # =========================
        main_frame = tk.Frame(root)
        main_frame.pack(
            fill="both",
            expand=True,
            padx=2,
            pady=2
        )

        # =========================
        # 左：ファイル一覧
        # =========================
        left_frame = tk.Frame(main_frame)
        left_frame.pack(
            side=tk.LEFT,
            fill="both",
            expand=True
        )

        tk.Label(
            left_frame,
            text="ここに動画をドラッグ＆ドロップ",
            anchor="w",
        ).pack(anchor="w", pady=(0, 2))

        self.drop_frame = tk.Frame(
            left_frame,
            relief="groove",
            bg="#eeeeee",
        )
        self.drop_frame.pack(fill="both", expand=True)

        self.file_listbox = tk.Listbox(
            self.drop_frame,
            width=50,
            height=8,
            borderwidth=0,
            highlightthickness=0,
            bg="#eeeeee",
            selectmode=tk.EXTENDED,
        )
        self.file_listbox.pack(fill="both", expand=True)

        for widget in (self.drop_frame, self.file_listbox):
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind("<<Drop>>", self.drop_files)

        # =========================
        # 右：設定
        # =========================
        right_frame = tk.Frame(main_frame)
        right_frame.pack(
            side=tk.RIGHT,
            fill="y",
            padx=2
        )

        # 圧縮操作ボタン
        self._is_compressing = False
        self._paused = False
        self._last_progress_text = ""
        self._stop_event = threading.Event()
        self.current_process = None

        button_row = tk.Frame(right_frame)
        button_row.pack(pady=2, anchor="w")

        self.start_button = tk.Button(
            button_row,
            text="圧縮開始",
            font=("Meiryo", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            width=10,
            height=1,
            command=self.compress,
        )
        self.start_button.pack(side=tk.LEFT)

        self.pause_button = tk.Button(
            button_row,
            text="一時停止",
            font=("Meiryo", 10),
            width=10,
            height=1,
            state=tk.DISABLED,
            command=self.toggle_pause,
        )
        self.pause_button.pack(side=tk.LEFT, padx=(6, 0))

        self.stop_button = tk.Button(
            button_row,
            text="停止",
            font=("Meiryo", 10),
            width=6,
            height=1,
            state=tk.DISABLED,
            command=self.stop_compress,
        )
        self.stop_button.pack(side=tk.LEFT, padx=(6, 0))

        # 設定行（ラベル + 値を横並び）
        self.fps_var = tk.StringVar(value="24")
        self.resolution_var = tk.StringVar(value="1080")
        self.crf_var = tk.StringVar(value="28")
        self.audio_var = tk.StringVar(value="あり")

        settings = [
            ("FPS", self.fps_var, ["60", "30", "24", "15"]),
            (
                "解像度",
                self.resolution_var,
                ["Original", "2160", "1440", "1080", "720", "480"],
            ),
            ("圧縮率", self.crf_var, ["23", "26", "28", "30", "32"]),
            ("音声", self.audio_var, ["あり", "なし"]),
        ]

        for label_text, var, values in settings:
            row = tk.Frame(right_frame)
            row.pack(anchor="w", pady=2)

            tk.Label(
                row,
                text=label_text,
                width=6,
                anchor="w",
            ).pack(side=tk.LEFT)

            ttk.Combobox(
                row,
                textvariable=var,
                values=values,
                width=10,
                state="readonly",
            ).pack(side=tk.LEFT, padx=(4, 0))

        # =========================
        # 保存先
        # =========================
        save_frame = tk.Frame(root)

        save_frame.pack(
            fill="x",
            padx=2,
            pady=2
        )

        tk.Label(
            save_frame,
            text="保存先"
        ).pack(side=tk.LEFT)

        self.output_var = tk.StringVar(
            value="compressed_output"
        )

        self.output_entry = tk.Entry(
            save_frame,
            textvariable=self.output_var
        )

        self.output_entry.pack(
            side=tk.LEFT,
            fill="x",
            expand=True,
            padx=2
        )

        self.output_button = tk.Button(
            save_frame,
            text="参照",
            command=self.select_output_folder
        )

        self.output_button.pack(side=tk.LEFT)

        # =========================
        # 下部ボタン
        # =========================
        bottom_frame = tk.Frame(root)
        bottom_frame.pack(pady=2)

        self.add_button = tk.Button(
            bottom_frame,
            text="動画を追加",
            command=self.add_files
        )

        self.add_button.pack(
            side=tk.LEFT,
            padx=2
        )

        self.clear_button = tk.Button(
            bottom_frame,
            text="リストクリア",
            command=self.clear_files
        )
        
        self.remove_button = tk.Button(
        bottom_frame,
        text="選択削除",
        command=self.remove_selected
        )

        self.remove_button.pack(
        side=tk.LEFT,
        padx=2
        )

        self.clear_button.pack(
            side=tk.LEFT,
            padx=2
        )

    # =========================
    # D&D
    # =========================
    def _parse_dropped_files(self, data):
        paths = []
        for path in self.root.tk.splitlist(data):
            path = path.strip()
            if len(path) >= 2 and path[0] == "{" and path[-1] == "}":
                path = path[1:-1]
            if path:
                paths.append(path)
        return paths

    def drop_files(self, event):
        if not event.data:
            return event.action

        for file in self._parse_dropped_files(event.data):
            if file.lower().endswith(
                (".mp4", ".mov", ".m4v", ".avi")
            ) and file not in self.files:
                self.files.append(file)
                self.file_listbox.insert(
                    tk.END,
                    os.path.basename(file),
                )

        return event.action

    def _format_elapsed(self, elapsed_seconds):
        elapsed_seconds = int(max(0, elapsed_seconds))
        mm = elapsed_seconds // 60
        ss = elapsed_seconds % 60
        return f"{mm:02d}:{ss:02d}"

    def _set_progress_text(self, text):
        if text:
            if not self.progress_label.winfo_ismapped():
                self.progress_label.pack(side=tk.RIGHT)
            self.progress_label.config(text=text)
        else:
            if self.progress_label.winfo_ismapped():
                self.progress_label.pack_forget()
            self.progress_label.config(text="")
        self._last_progress_text = text or ""

    def _get_duration_seconds(self, file_path):
        # ffprobe で元動画の総時間(秒)を取得
        try:
            result = subprocess.run(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration",
                    "-of",
                    "default=noprint_wrappers=1:nokey=1",
                    file_path,
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            value = (result.stdout or "").strip()
            duration = float(value)
            if duration > 0:
                return duration
        except Exception:
            return None
        return None

    def _parse_ffmpeg_time_to_seconds(self, line):
        # 例: time=00:00:12.34
        m = re.search(r"time=(\d{2}):(\d{2}):(\d{2}(?:\.\d+)?)", line)
        if not m:
            return None
        hh = int(m.group(1))
        mm = int(m.group(2))
        ss = float(m.group(3))
        return hh * 3600 + mm * 60 + ss

    def _start_compress_ui(self):
        self._is_compressing = True
        self.start_button.config(state=tk.DISABLED)
        self.pause_button.config(state=tk.NORMAL, text="一時停止")
        self.stop_button.config(state=tk.NORMAL)
        self._paused = False

    def _finish_compress_ui(self):
        self._is_compressing = False
        self.start_button.config(state=tk.NORMAL)
        self.pause_button.config(state=tk.DISABLED, text="一時停止")
        self.stop_button.config(state=tk.DISABLED)
        self._paused = False
        self.current_process = None
        self._stop_event.clear()

    # =========================
    # ファイル追加
    # =========================
    def add_files(self):

        files = filedialog.askopenfilenames(
            filetypes=[
                (
                    "Video files",
                    "*.mp4 *.mov *.m4v *.avi"
                )
            ]
        )

        for file in files:

            if file not in self.files:

                self.files.append(file)

                self.file_listbox.insert(
                    tk.END,
                    os.path.basename(file)
                )

    # =========================
    # リストクリア
    # =========================
    def clear_files(self):

        self.files.clear()

        self.file_listbox.delete(0, tk.END)

    # =========================
    # 選択削除
    # =========================
    def remove_selected(self):

        selected = self.file_listbox.curselection()

        if not selected:
            return

        for index in reversed(selected):

            self.file_listbox.delete(index)

            del self.files[index]

    # =========================
    # 保存先選択
    # =========================
    def select_output_folder(self):

        folder = filedialog.askdirectory()

        if folder:

            self.output_var.set(folder)

    # =========================
    # 圧縮
    # =========================
    def compress(self):

        if self._is_compressing:
            return

        if not self.files:

            messagebox.showerror(
                "エラー",
                "動画がありません"
            )

            return

        fps = self.fps_var.get()
        resolution = self.resolution_var.get()
        crf = self.crf_var.get()
        audio = self.audio_var.get()

        output_dir = self.output_var.get()

        os.makedirs(output_dir, exist_ok=True)
        video_codec = "libx264"

        ui_queue = queue.SimpleQueue()
        start_time = time.time()
        self._stop_event.clear()

        def push_ui(text):
            ui_queue.put(("progress", text))

        def push_done(ok, msg):
            ui_queue.put(("done", ok, msg))

        def worker():
            try:
                total_files = len(self.files)
                for index, file in enumerate(self.files, start=1):
                    if self._stop_event.is_set():
                        push_done(True, "stopped")
                        return

                    duration = self._get_duration_seconds(file)

                    filename = os.path.basename(file)
                    name, _ext = os.path.splitext(filename)
                    output_path = os.path.join(
                        output_dir,
                        f"{name}_compressed.mp4"
                    )

                    vf_settings = [f"fps={fps}"]
                    if resolution != "Original":
                        vf_settings.append(f"scale=-2:{resolution}")
                    vf_string = ",".join(vf_settings)

                    command = [
                        "ffmpeg",
                        "-i",
                        file,
                        "-vf",
                        vf_string,
                        "-c:v",
                        video_codec,
                        "-crf",
                        crf,
                        "-preset",
                        "medium",
                        "-movflags",
                        "+faststart",
                        "-y",
                        output_path,
                    ]

                    if audio == "あり":
                        command.extend(["-c:a", "aac", "-b:a", "128k"])
                    else:
                        command.append("-an")

                    proc = subprocess.Popen(
                        command,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.PIPE,
                        text=True,
                        bufsize=1,
                        universal_newlines=True,
                        encoding="utf-8",
                        errors="ignore",
                    )
                    self.current_process = proc

                    last_percent = 0
                    if proc.stderr is not None:
                        for line in proc.stderr:
                            if self._stop_event.is_set():
                                try:
                                    proc.terminate()
                                except Exception:
                                    pass
                                break
                            current_time = self._parse_ffmpeg_time_to_seconds(line)
                            if current_time is None or not duration:
                                continue
                            percent = int((current_time / duration) * 100)
                            percent = max(0, min(99, percent))
                            if percent != last_percent:
                                last_percent = percent
                                elapsed = time.time() - start_time
                                push_ui(
                                    f"処理中 {index}/{total_files}　経過 {self._format_elapsed(elapsed)}　{percent}%"
                                )

                    return_code = proc.wait()
                    self.current_process = None
                    if self._stop_event.is_set():
                        push_done(True, "stopped")
                        return
                    if return_code != 0:
                        raise RuntimeError(f"ffmpeg failed: {filename}")

                    elapsed = time.time() - start_time
                    push_ui(
                        f"処理中 {index}/{total_files}　経過 {self._format_elapsed(elapsed)}　100%"
                    )

                push_done(True, f"{len(self.files)}個の動画を圧縮しました")
            except Exception as e:
                push_done(False, str(e))

        def drain_ui_queue():
            while True:
                try:
                    item = ui_queue.get_nowait()
                except Exception:
                    break

                if not item:
                    continue

                if item[0] == "progress":
                    self._set_progress_text(item[1])
                elif item[0] == "done":
                    ok, msg = item[1], item[2]
                    if ok:
                        if msg == "stopped":
                            self._set_progress_text("停止")
                        else:
                            # 完了後は静かに「完了」表示を残す
                            self._set_progress_text("完了")
                    else:
                        self._set_progress_text("")
                        messagebox.showerror("エラー", msg)
                    self._finish_compress_ui()
                    return

            self.root.after(50, drain_ui_queue)

        self._start_compress_ui()
        self._set_progress_text("")
        self.root.after(0, drain_ui_queue)
        threading.Thread(target=worker, daemon=True).start()

    def toggle_pause(self):
        if not self._is_compressing:
            return

        if psutil is None:
            messagebox.showerror(
                "エラー",
                "psutil が見つかりません。\n\npip install psutil\nを実行してください。",
            )
            return

        proc = self.current_process
        if proc is None or proc.poll() is not None:
            return

        p = psutil.Process(proc.pid)

        if not self._paused:
            try:
                p.suspend()
            except Exception as e:
                messagebox.showerror("エラー", str(e))
                return
            self._paused = True
            self.pause_button.config(text="再開")
            base = self._last_progress_text
            if base and base not in ("完了", "停止"):
                self._set_progress_text(f"{base}　一時停止中")
            else:
                self._set_progress_text("一時停止中")
        else:
            try:
                p.resume()
            except Exception as e:
                messagebox.showerror("エラー", str(e))
                return
            self._paused = False
            self.pause_button.config(text="一時停止")
            # 直前の表示から「一時停止中」だけ剥がす（進捗は再開後に自動更新される）
            if self._last_progress_text.endswith("　一時停止中"):
                self._set_progress_text(self._last_progress_text.replace("　一時停止中", ""))

    def stop_compress(self):
        if not self._is_compressing:
            return

        self._stop_event.set()
        proc = self.current_process
        if proc is not None and proc.poll() is None:
            try:
                proc.terminate()
            except Exception:
                pass


if __name__ == "__main__":

    root = TkinterDnD.Tk()

    app = VideoCompressor(root)

    root.mainloop()