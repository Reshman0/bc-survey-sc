# 🚀 BC Survey Automation Bot

A powerful and flexible automation tool built with **Python** and **Playwright**. This project is designed to simulate user interactions on specific web events or surveys, enabling automated form submissions with randomized data.

## 📋 Table of Contents
- [About the Project](#about-the-project)
- [Key Features](#key-features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [File Structure](#file-structure)
- [Disclaimer](#disclaimer)

## 📖 About the Project

This repository contains a suite of scripts aimed at automating the process of filling out web-based forms. It was specifically tailored for an event platform, using coordinate-based interaction to navigate through questions and multiple-choice options.

The bot allows for:
- **High-volume submissions**: targeted loop for repeated execution.
- **Human-like behavior simulation**: uses random delays and realistic input patterns.
- **Dynamic Identity Generation**: creates unique nicknames for each session to mimic diverse participants.

## ✨ Key Features

- **Randomized Nicknames**: Generates creative team names/nicknames using various themes (English, Turkish, Tech, Gamer, mixed).
- **Headless Automation**: Runs in the background (headless mode) for efficiency during bulk operations.
- **Coordinate-based Clicking**: Uses precise X, Y coordinates to interact with canvas elements or non-standard UI components.
- **Helper Tools**: Includes a script to easily find and calibrate coordinates on the screen.

## ⚙️ Prerequisites

Ensure you have the following installed on your machine:
- **Python 3.7+**
- **pip** (Python package installer)

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Reshman0/bc-survey-sc.git
    cd bc-survey-sc
    ```

2.  **Install dependencies**:
    This project relies on [Playwright](https://playwright.dev/python/).
    ```bash
    pip install playwright
    ```

3.  **Install Playwright browsers**:
    ```bash
    playwright install
    ```

## 🚀 Usage

### 1. Running the Main Bot
To start the automation loop (default: 100 iterations), run the `sc_working.py` script:

```bash
python sc_working.py
```

*Note: This script navigates to the configured URL, generates a random nickname, and submits the form entirely in headless mode.*

### 2. Calibrating Coordinates
If the target website's layout changes or if you are running this on a different screen resolution, you may need to update the click coordinates. Use the calibration tool:

```bash
python finding_coordinats.py
```
- This launches a visible browser.
- Open the console/terminal to see the `X` and `Y` coordinates printed whenever you click on the page.
- Update the `click(page, x, y)` calls in `sc_working.py` with the new values.

### 3. Single Run Test
To perform a single visible run (useful for debugging logic without looping):

```bash
python script.py
```

## 📂 File Structure

| File | Description |
| :--- | :--- |
| `sc_working.py` | **Main Bot**. Contains the loop, random generator logic, and headless execution flow. |
| `finding_coordinats.py` | **Utility**. Launches a browser to help you find X,Y coordinates by clicking. |
| `script.py` | **Test Script**. A simple, single-run version of the bot for testing purposes. |
| `README.md` | Project documentation. |

## ⚠️ Disclaimer

This tool is intended for educational and testing purposes only. Please use it responsibly. The author is not responsible for any misuse of this software, such as spamming public forms or violating the Terms of Service of third-party websites.
