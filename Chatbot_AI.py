# gui_chatbot_popup.py
# Colorful rule-based GUI chatbot with separate reply popup windows.
# Save and run: python gui_chatbot_popup.py

try:
    import tkinter as tk
    from tkinter import ttk
except Exception as e:
    print("Tkinter is required. On Linux: sudo apt-get install python3-tk")
    raise

from datetime import datetime

# ----- Rule-based response function -----
def get_response(user_text: str) -> str:
    t = user_text.lower()
    if any(w in t for w in ("hi", "hello", "hey")):
        return "Hello there! 👋 How can I help you?"
    if "how are you" in t:
        return "I'm just a friendly bot — doing great! 😊"
    if "your name" in t or "who are you" in t:
        return "I'm CodSoft ChatBot — colourful GUI demo 🤖"
    if "python" in t:
        return "Python is great for Data Science, AI and automation 🐍"
    if "time" in t:
        return f"⏰ Current time: {datetime.now().strftime('%H:%M:%S')}"
    if "date" in t:
        return f"📅 Today's date: {datetime.now().strftime('%Y-%m-%d')}"
    if "thank" in t:
        return "You're welcome! 💙"
    if "bye" in t or "exit" in t:
        return "Goodbye! Have a wonderful day 😊"
    return "Sorry, I didn't understand that. Try: 'hi', 'time', 'python', 'date', 'thank you'."

# ----- GUI helpers -----
def insert_message(sender: str, message: str, tag: str):
    chat_text.config(state=tk.NORMAL)
    timestamp = datetime.now().strftime("%H:%M:%S")
    chat_text.insert(tk.END, f"{sender} ({timestamp}):\n", "meta")
    chat_text.insert(tk.END, f"  {message}\n\n", tag)
    chat_text.see(tk.END)
    chat_text.config(state=tk.DISABLED)

def center_popup(win, w=400, h=160):
    # place popup roughly centered over root
    root.update_idletasks()
    rx = root.winfo_rootx()
    ry = root.winfo_rooty()
    rw = root.winfo_width()
    rh = root.winfo_height()
    x = rx + max(20, (rw - w) // 2)
    y = ry + max(20, (rh - h) // 2)
    win.geometry(f"{w}x{h}+{x}+{y}")

def on_reaction(reaction, popup):
    # add a small note in the main chat about reaction
    insert_message("You reacted", reaction, "meta")
    popup.destroy()

def show_popup(response_text: str):
    popup = tk.Toplevel(root)
    popup.title("Bot Reply 💬")
    popup.configure(bg="#222831")
    popup.resizable(False, False)
    popup.attributes("-topmost", True)

    # message area
    msg_frame = tk.Frame(popup, bg="#222831", padx=8, pady=8)
    msg_frame.pack(fill=tk.BOTH, expand=True)

    label = tk.Label(
        msg_frame,
        text=response_text,
        bg="#393E46",
        fg="#E6F1FF",
        font=("Helvetica", 12),
        wraplength=360,
        justify=tk.LEFT,
        padx=10,
        pady=10,
        relief=tk.FLAT
    )
    label.pack(fill=tk.BOTH, expand=True)

    # reaction + close buttons
    btn_frame = tk.Frame(popup, bg="#222831")
    btn_frame.pack(fill=tk.X, pady=6)

    th_up = tk.Button(btn_frame, text="👍", width=5,
                      command=lambda: on_reaction("👍", popup),
                      bg="#00ADB5", fg="white", relief=tk.RAISED)
    th_up.pack(side=tk.LEFT, padx=6)

    th_down = tk.Button(btn_frame, text="👎", width=5,
                        command=lambda: on_reaction("👎", popup),
                        bg="#FF6B6B", fg="white", relief=tk.RAISED)
    th_down.pack(side=tk.LEFT, padx=6)

    close_btn = tk.Button(btn_frame, text="Close", command=popup.destroy,
                          bg="#222831", fg="white", relief=tk.GROOVE)
    close_btn.pack(side=tk.RIGHT, padx=6)

    center_popup(popup, w=420, h=160)

# ----- main send handler -----
def send_message(event=None):
    user_text = entry.get().strip()
    if not user_text:
        return
    entry.delete(0, tk.END)

    insert_message("You", user_text, "user")
    response = get_response(user_text)
    insert_message("Bot", response, "bot")

    # open popup showing the reply
    show_popup(response)

    # if user said bye/exit, optionally close the main window after short delay
    if any(w in user_text.lower() for w in ("bye", "exit")):
        # show goodbye in a popup then exit after 1.2s
        root.after(1200, root.destroy)

def clear_chat():
    chat_text.config(state=tk.NORMAL)
    chat_text.delete("1.0", tk.END)
    chat_text.config(state=tk.DISABLED)
    # add a small welcome again
    insert_message("Bot", "Welcome! Ask me something: 'hi', 'time', 'python', 'date'", "bot")

# ----- build GUI -----
root = tk.Tk()
root.title("CodSoft ChatBot — Popup Replies")
root.geometry("640x560")
root.configure(bg="#222831")

# top label
title = tk.Label(root, text="CodSoft ChatBot 🤖", bg="#222831", fg="#E6F1FF",
                 font=("Helvetica", 18, "bold"), pady=8)
title.pack()

# Chat frame with scrollbar
chat_frame = tk.Frame(root, bg="#222831")
chat_frame.pack(padx=12, pady=(4, 0), fill=tk.BOTH, expand=True)

chat_text = tk.Text(chat_frame, bg="#101217", fg="#E6F1FF", wrap=tk.WORD, padx=10, pady=10,
                    font=("Helvetica", 11), state=tk.DISABLED, relief=tk.FLAT)
chat_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scroll = ttk.Scrollbar(chat_frame, orient=tk.VERTICAL, command=chat_text.yview)
scroll.pack(side=tk.RIGHT, fill=tk.Y)
chat_text.config(yscrollcommand=scroll.set)

# tag styles
chat_text.tag_config("user", foreground="#00FFD1", font=("Helvetica", 11, "bold"))
chat_text.tag_config("bot", foreground="#B8FFB0", font=("Helvetica", 11))
chat_text.tag_config("meta", foreground="#FFD166", font=("Helvetica", 9, "italic"))

# bottom entry + buttons
bottom_frame = tk.Frame(root, bg="#222831")
bottom_frame.pack(fill=tk.X, padx=12, pady=10)

entry = tk.Entry(bottom_frame, font=("Helvetica", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,8))
entry.bind("<Return>", send_message)

send_btn = tk.Button(bottom_frame, text="Send", width=10, bg="#00ADB5", fg="white",
                     font=("Helvetica", 11, "bold"), command=send_message)
send_btn.pack(side=tk.LEFT)

clear_btn = tk.Button(bottom_frame, text="Clear", width=8, bg="#393E46", fg="white",
                      command=clear_chat)
clear_btn.pack(side=tk.LEFT, padx=(6,0))

exit_btn = tk.Button(bottom_frame, text="Exit", width=8, bg="#FF6B6B", fg="white",
                     command=root.destroy)
exit_btn.pack(side=tk.LEFT, padx=(6,0))

# welcome message
insert_message("Bot", "Welcome! Ask me something: 'hi', 'time', 'python', 'date'", "bot")

# focus on entry
entry.focus_set()

# run app
root.mainloop()


