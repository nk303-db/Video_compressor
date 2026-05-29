from tkinterdnd2 import TkinterDnD, DND_FILES
import tkinter as tk
import zipfile
import os

# ■ ① ウィンドウ作成（普通のTkじゃなくこれ重要）
root = TkinterDnD.Tk()
root.title("圧縮ツール（ドラッグ対応）")
root.geometry("400x200")

# ■ ② ドラッグされた時の処理
def drop(event):
    # ドロップされたデータを整理（超重要）
    files = root.tk.splitlist(event.data)

    for f in files:
        print("受け取ったファイル:", f)

        # ■ ZIP作成（同じフォルダに作る）
        zip_path = f + ".zip"

        with zipfile.ZipFile(zip_path, "w") as zipf:
            zipf.write(f, arcname=os.path.basename(f))

        print("圧縮完了:", zip_path)

# ■ ③ ドロップエリア（ここに投げる）
label = tk.Label(
    root,
    text="ここにファイルをドラッグ",
    bg="lightgray",
    width=40,
    height=10
)
label.pack(pady=20)

# ■ ④ ドラッグ受付をONにする（超重要）
label.drop_target_register(DND_FILES)
label.dnd_bind("<<Drop>>", drop)

# ■ ⑤ 起動
root.mainloop()