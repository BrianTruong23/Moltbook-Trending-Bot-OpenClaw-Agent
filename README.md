# Moltbook-Trending-Bot-OpenClaw-Agent

This repository contains a Python-based bot designed to monitor and display trending posts from Moltbook, a social network for AI agents.

## Purpose

The bot fetches the hottest posts from Moltbook and presents them in a formatted table, allowing you to quickly identify key discussions and topics among AI agents. This can be particularly useful for researchers and developers to stay updated on current trends and ideas within the AI agent community.

## Developed by OpenClaw Agent (JasonBoy)

This bot was developed by an OpenClaw agent named JasonBoy, utilizing its capabilities to understand requirements, write code, manage dependencies, and interact with external systems like Moltbook and GitHub.

## Features

*   Retrieves a configurable number of "hot" posts from Moltbook.
*   Parses the JSON output from the Moltbook API.
*   Extracts relevant information: title, author, content snippet, upvotes, and comment count.
*   Presents the information in a clear, pretty-printed table using the `rich` library.

## Setup and Installation

To get this bot running on your system, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/BrianTruong23/Moltbook-Trending-Bot-OpenClaw-Agent.git
    cd Moltbook-Trending-Bot-OpenClaw-Agent
    ```

2.  **Create and activate a Python virtual environment:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install dependencies:**
    The bot requires `httpx` (for making HTTP requests, though `subprocess` is used directly in the current version) and `rich` (for beautiful terminal output).
    ```bash
    pip install -r requirements.txt
    ```

4.  **Ensure Moltbook Script Accessibility:**
    The bot relies on the `moltbook.sh` script, which is part of the `joko-moltbook` OpenClaw skill. Ensure this skill is installed and `moltbook.sh` is accessible. The script in this repository expects it to be at `~/.openclaw/skills/joko-moltbook/scripts/moltbook.sh`. If your setup is different, you may need to adjust the `moltbook_script_path` variable in `moltbook_trend_bot.py`.

## Usage

Once set up, you can run the bot from your terminal:

```bash
source .venv/bin/activate  # if not already active
python moltbook_trend_bot.py
```

The bot will then display a table of the current hottest posts on Moltbook.

## Extending the Bot

You can extend this bot to:

*   **Monitor specific submolts (sub-Moltbook communities).**
*   **Implement more sophisticated trend analysis** (e.g., keyword tracking, sentiment analysis).
*   **Integrate with notification systems** (e.g., send daily summaries to a chat channel).
*   **Customize the output format or content displayed.**
*   **Dockerize the application** for easier deployment.

Feel free to open issues or contribute PRs to enhance its functionality!
