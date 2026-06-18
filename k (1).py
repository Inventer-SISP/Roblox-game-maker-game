import os
import json
import urllib.request
import tkinter as tk
from tkinter import messagebox, scrolledtext

# Get the API Key from your system
API_KEY = os.environ.get("GEMINI_API_KEY")

def generate_roblox_code():
    user_prompt = prompt_entry.get("1.0", tk.END).strip()
    
    if not API_KEY:
        messagebox.showerror(
            "API Key Missing", 
            "Please set your GEMINI_API_KEY environment variable.\n\n"
            "Windows Terminal: set GEMINI_API_KEY=\"your_key\"\n"
            "Mac/Linux Terminal: export GEMINI_API_KEY=\"your_key\""
        )
        return

    if not user_prompt:
        messagebox.showwarning("Empty Input", "Please type a game idea first!")
        return

    submit_button.config(state=tk.DISABLED, text="Generating Code...")
    output_display.config(state=tk.NORMAL)
    output_display.delete("1.0", tk.END)
    output_display.insert(tk.END, "🤖 Writing Luau code via API... Please wait.\n")
    window.update()

    # Built-in direct web request to Gemini API (No 'google' module needed)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"
    
    system_instruction = (
        "You are an expert Roblox Studio Developer. Provide clean, working Luau code. "
        "Structure your response with:\n"
        "1. INSTRUCTIONS: Where to paste it.\n"
        "2. SCRIPT: The code block."
    )
    
    data = {
        "contents": [{"parts": [{"text": user_prompt}]}],
        "systemInstruction": {"parts": [{"text": system_instruction}]}
    }

    try:
        req = urllib.request.Request(
            url, 
            data=json.dumps(data).encode("utf-8"), 
            headers={"Content-Type": "application/json"}
        )
        
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode("utf-8"))
            # Extract text from response structure
            ai_text = result["candidates"][0]["content"]["parts"][0]["text"]
            
        output_display.delete("1.0", tk.END)
        output_display.insert(tk.END, ai_text)

    except Exception as e:
        output_display.delete("1.0", tk.END)
        messagebox.showerror("API Error", f"Failed to connect:\n{str(e)}")
    
    finally:
        submit_button.config(state=tk.NORMAL, text="Generate Roblox Script")

# --- GUI Windows Setup ---
window = tk.Tk()
window.title("Roblox AI Script Generator")
window.geometry("750x600")
window.minsize(600, 500)

window.grid_rowconfigure(5, weight=1)
window.grid_columnconfigure(0, weight=1)

title_label = tk.Label(window, text="🎮 Roblox AI Creator Assistant 🎮", font=("Arial", 16, "bold"), pady=10)
title_label.grid(row=0, column=0, sticky="ew")

input_label = tk.Label(window, text="Describe your game idea below:", font=("Arial", 10, "bold"))
input_label.grid(row=1, column=0, sticky="w", padx=15, pady=(5, 2))

prompt_entry = scrolledtext.ScrolledText(window, height=5, font=("Arial", 10))
prompt_entry.grid(row=2, column=0, sticky="ew", padx=15, pady=5)
prompt_entry.insert(tk.END, "Create a brick that changes colors randomly every 2 seconds when a player steps on it.")

submit_button = tk.Button(window, text="Generate Roblox Script", font=("Arial", 11, "bold"), bg="#2ecc71", fg="black", command=generate_roblox_code, pady=6)
submit_button.grid(row=3, column=0, sticky="ew", padx=15, pady=10)

output_label = tk.Label(window, text="Generated Setup Instructions & Luau Script:", font=("Arial", 10, "bold"))
output_label.grid(row=4, column=0, sticky="w", padx=15, pady=(5, 2))

output_display = scrolledtext.ScrolledText(window, font=("Consolas", 10), bg="#f8f9fa")
output_display.grid(row=5, column=0, sticky="nsew", padx=15, pady=(0, 15))

if __name__ == "__main__":
    window.mainloop()