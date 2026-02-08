import tkinter as tk
from tkinter import messagebox, scrolledtext
from tkinterdnd2 import TkinterDnD, DND_FILES
from transcribe_audio import audio_transcribe

audio_files = []

def on_drop(event):
    files = root.tk.splitlist(event.data)
    for f in files:
        if f not in audio_files:
            audio_files.append(f)
            file_list.insert(tk.END, f)

def run_transcription():
    if not audio_files:
        messagebox.showwarning("No files", "Please drag and drop audio files first.")
        return

    log_box.insert(tk.END, "Starting transcription...\n")
    root.update()

    try:
        results = audio_transcribe(audio_files)

        log_box.insert(tk.END, "\nDone!\nSaved files:\n")
        for input_file, output_file in results:
            log_box.insert(tk.END, f"{input_file} → {output_file}\n")

    except Exception as e:
        messagebox.showerror("Error", str(e))


root = TkinterDnD.Tk()
root.title("Video/Audio Transcriber")
root.geometry("700x500")

label = tk.Label(root, text="Drag & Drop Audio Files Below", font=("Arial", 14))
label.pack(pady=10)

file_list = tk.Listbox(root, height=8)
file_list.pack(fill="both", expand=True, padx=10)

file_list.drop_target_register(DND_FILES)
file_list.dnd_bind("<<Drop>>", on_drop)

btn = tk.Button(root, text="Transcribe", command=run_transcription, height=2)
btn.pack(pady=10)

log_box = scrolledtext.ScrolledText(root, height=10)
log_box.pack(fill="both", expand=True, padx=10, pady=5)

root.mainloop()

