import os
import requests
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from io import BytesIO
import argparse
import threading
from concurrent.futures import ThreadPoolExecutor

thumb_width = 400
thumb_height = 300
padding = 10
columns = 5
batch_size = 10
placeholder_color = "#333333"

RAWG_KEY = os.getenv("RAWG_KEY")
if not RAWG_KEY:
    raise RuntimeError("Set the RAWG_KEY environment variable first.")

def fetch_cover(game_name):
    try:
        params = {"key": RAWG_KEY, "search": game_name, "page_size": 1}
        response = requests.get("https://api.rawg.io/api/games", params=params, timeout=10).json()
        if response.get("results"):
            img_url = response["results"][0].get("background_image")
            if img_url:
                img_data = requests.get(img_url, timeout=10).content
                img = Image.open(BytesIO(img_data))
                img.thumbnail((thumb_width, thumb_height))
                return ImageTk.PhotoImage(img), game_name
    except:
        pass
    img = Image.new("RGB", (thumb_width, thumb_height), placeholder_color)
    return ImageTk.PhotoImage(img), game_name

def show_additional_images(game_name):
    try:
        params = {"key": RAWG_KEY, "search": game_name, "page_size": 1}
        response = requests.get("https://api.rawg.io/api/games", params=params, timeout=10).json()
        images = []
        if response.get("results"):
            game_id = response["results"][0]["id"]
            screenshots = requests.get(f"https://api.rawg.io/api/games/{game_id}/screenshots", params={"key": RAWG_KEY}).json()
            for shot in screenshots.get("results", []):
                try:
                    img_data = requests.get(shot["image"], timeout=10).content
                    img = Image.open(BytesIO(img_data))
                    img.thumbnail((thumb_width, thumb_height))
                    images.append(ImageTk.PhotoImage(img))
                except:
                    continue
        if not images:
            return
        window = tk.Toplevel()
        window.title(f"{game_name} - Screenshots")
        canvas = tk.Canvas(window)
        scrollbar = ttk.Scrollbar(window, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        row, col = 0, 0
        for img in images:
            frame = ttk.Frame(scrollable_frame, padding=5)
            label = ttk.Label(frame, image=img)
            label.image = img
            label.pack()
            frame.grid(row=row, column=col, padx=padding, pady=padding)
            col += 1
            if col >= columns:
                col = 0
                row += 1

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    except:
        return

def add_cover_to_frame(frame, img, name, row, col):
    container = ttk.Frame(frame, padding=5)
    label = ttk.Label(container, image=img)
    label.image = img
    label.pack()
    text = ttk.Label(container, text=name, width=20)
    text.pack()
    container.grid(row=row, column=col, padx=padding, pady=padding)
    label.bind("<Button-1>", lambda e: show_additional_images(name))

def load_images_async(games_path, frame):
    games = [d for d in os.listdir(games_path) if os.path.isdir(os.path.join(games_path, d))]
    row, col = 0, 0

    for i in range(0, len(games), batch_size):
        batch = games[i:i+batch_size]

        with ThreadPoolExecutor(max_workers=batch_size) as executor:
            futures = [executor.submit(fetch_cover, game) for game in batch]
            for future in futures:
                img, name = future.result()
                frame.after(0, add_cover_to_frame, frame, img, name, row, col)
                col += 1
                if col >= columns:
                    col = 0
                    row += 1

def create_grid(games_path):
    root = tk.Tk()
    root.title("Game Covers")

    canvas = tk.Canvas(root)
    scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
    scrollable_frame = ttk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    threading.Thread(target=load_images_async, args=(games_path, scrollable_frame), daemon=True).start()
    root.mainloop()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Display game covers in a scrollable grid")
    parser.add_argument("games_path", help="Path to the folder containing game directories")
    args = parser.parse_args()
    create_grid(args.games_path)
