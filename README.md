Game Covers Viewer

A Python CLI application that displays your game directories as a scrollable grid of cover art fetched from RAWG. Missing covers show a placeholder, and clicking on a cover opens a window with additional screenshots of the game.

Features

Displays all game directories in a scrollable grid.

Fetches cover art from the RAWG online database.

Click on a cover to view more screenshots from the game.

Lazy loads images in the background to keep the GUI responsive.

Requirements

Python 3.12+

Tkinter (python3-tk)

Pip packages:
```
requests
pillow
```

Install dependencies:

`pip install -r requirements.txt`

RAWG API Key

This script requires a free RAWG API key to fetch cover images.

Go to https://rawg.io/apidocs
 and create an account.

Generate an API key.

Set it as an environment variable:

Linux/macOS:

`export RAWG_KEY="your_rawg_api_key_here"`


Windows (PowerShell):

`setx RAWG_KEY "your_rawg_api_key_here"`


Open a new terminal after setting the variable.

```
python main.py "/path/to/your/game/directories"
```

The window will open immediately.

Images will appear progressively as they are fetched.

Click a cover to open a window showing more screenshots.

Notes

Ensure Tkinter is installed for your Python version. On Linux, you may need:

`sudo apt install python3-tk`

The script uses lazy loading and threading to keep the interface responsive even for large libraries.

For missing covers, a gray placeholder is shown.

No API key file is stored in the repository; it must be provided via environment variable.

GameGrid is a Python-based application for visually browsing your video game library, including downloaded games. It displays all game directories in a scrollable, interactive grid, automatically fetching cover art and screenshots from the RAWG online database. The app supports lazy-loaded thumbnails, and click-to-view additional images for each game. Perfect for gamers who want an organized, visual interface to manage their collections, GameGrid works with all types of installed games, providing placeholders for games without available cover art and supporting smooth mouse-wheel scrolling. Built with Python and Tkinter, it offers a responsive and user-friendly experience for both casual and dedicated collectors. It provides a responsive and user-friendly experience for both casual and dedicated collectors. GameGrid works with all types of personal game collections, including FitGirl repacks, ROMs, ISOs, backed-up Steam, EPIC, and Origin games, torrents, emulator packages, modded games, and other repacks, giving you a visual and organized way to browse your entire library.