import customtkinter as ctk
from groq import Groq
import os


client = Groq(api_key=os.getenv("GROQ_API_KEY"))

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("600x500")
app.title("AI Chatbot")

chat_box = ctk.CTkTextbox(app, width=560, height=380)
chat_box.pack(pady=10)
chat_box.configure(state="disabled")

entry = ctk.CTkEntry(app, width=450)
entry.pack(side="left", padx=10, pady=10)

def send():
    user_msg = entry.get().strip()
    if not user_msg:
        return

    chat_box.configure(state="normal")
    chat_box.insert("end", f"You: {user_msg}\n")
    chat_box.configure(state="disabled")
    entry.delete(0, "end")

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": user_msg}]
        )

        bot_reply = response.choices[0].message.content

        chat_box.configure(state="normal")
        chat_box.insert("end", f"Bot: {bot_reply}\n\n")
        chat_box.configure(state="disabled")

    except Exception as e:
        chat_box.configure(state="normal")
        chat_box.insert("end", f"Error: {e}\n\n")
        chat_box.configure(state="disabled")

send_btn = ctk.CTkButton(app, text="Send", command=send)
send_btn.pack(side="right", padx=10, pady=10)

app.mainloop()
