# GitHub README Downloader Bot 🤖

An educational project designed to explore web automation and scraping using **Python** and **Playwright**. The bot logs into a GitHub account, navigates through user repositories, and automatically downloads the raw `README.md` file.

## 🎯 Objectives & Features
* **Async Python:** Built with `asyncio` for non-blocking I/O.
* **Browser Automation:** Uses Playwright (Chromium) to handle modern web interfaces.
* **Human-like Interaction:** Simulates natural typing speeds with input delays.
* **Credential Security:** Reads authentication details securely from environment variables.

## 🛠 Tech Stack
* **Python 3.x**
* **Playwright** (Async API)
* **python-dotenv**

## 🚀 Getting Started

### 1. Installation
Install the required dependencies and setup Chromium:
```bash
pip install playwright python-dotenv
playwright install chromium
