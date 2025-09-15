# AI Dungeon Master

This project is a desktop application for playing Dungeons & Dragons and other tabletop role-playing games solo, with an AI acting as the Dungeon Master.

## Current Features

This is the foundational version of the application. The core user interface and basic functionality are in place:

*   **Main Window:** A responsive layout with a large map display area and a side panel for controls and information.
*   **Map Display:** Load any image file (`.png`, `.jpg`) to serve as a game map.
*   **Grid Overlay:** A numbered, semi-transparent 10x10 grid is automatically drawn over the loaded map to facilitate movement and location tracking.
*   **RAG & Story Panel:** A tabbed widget on the side panel allows you to keep track of your campaign's "Story", "Characters", and "Notes".
*   **Chat Interface:** A functional chat window to interact with the AI. Currently, it includes a placeholder "echo" AI that repeats your input, validating the UI.

## Future Development

The primary next step is to integrate a real AI language model to act as the Dungeon Master. This will involve:

*   Connecting to local models (e.g., via Ollama, LM Studio).
*   Connecting to online model APIs.
*   Implementing tool-calling capabilities for the AI to modify game state.
*   Using the RAG data from the side panels to provide context to the AI.

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

This application is built with PyQt6 and requires several system-level dependencies to run, especially on Linux.

Install the following packages using your system's package manager (e.g., `apt-get` on Debian/Ubuntu):

```bash
sudo apt-get update && sudo apt-get install -y \
    libxcb-cursor0 \
    libxkbcommon-x11-0 \
    libxcb-icccm4 \
    libxrender1 \
    libxcb-render0 \
    libxcb-render-util0 \
    libxcb-shape0 \
    libxcb-randr0 \
    libxcb-xfixes0 \
    libxcb-sync1 \
    libxcb-shm0 \
    libxcb-keysyms1 \
    libxcb-image0
```

For development and testing in a headless environment, you will also need:
```bash
sudo apt-get install -y xvfb imagemagick
```

### Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    ```
2.  Navigate to the project directory:
    ```bash
    cd <project-directory>
    ```
3.  Install the Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the application, execute the following command from the root of the project directory:

```bash
python3 main.py
```
