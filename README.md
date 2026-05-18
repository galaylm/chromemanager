<div align="center">

# Chrome Multi-Window Manager V2.0

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg?style=flat&logo=python&logoColor=white)](https://www.python.org)
[![Windows](https://img.shields.io/badge/Windows-10%2B-0078D6.svg?style=flat&logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![Chrome](https://img.shields.io/badge/Chrome-Latest-4285F4.svg?style=flat&logo=google-chrome&logoColor=white)](https://www.google.com/chrome/)
[![License](https://img.shields.io/badge/License-GPL%20v3-blue.svg)](LICENSE)

</div>

> ## ⚠️ Disclaimer
>
> 1. **This software is an open-source project for learning and exchange purposes only. It must not be used for any proprietary commercial purposes.**
> 2. **Users shall comply with local laws and regulations and must not use this software for any illegal purposes.**
> 3. **The developer assumes no direct or indirect liability for any losses caused by the use of this software.**
> 4. **Using this software indicates that you have read and agreed to this disclaimer.**

## Overview

Chrome Multi-Window Manager is a powerful Chrome browser multi-window management tool. It helps users easily manage multiple Chrome windows, enabling batch window opening, arrangement, and real-time synchronization between windows — significantly improving workflow efficiency.

## ❇️ Features

- **Batch Window Management**: Open or close single or multiple Chrome instances with one click
- **Batch Environment Creation**: Easily create multiple Chrome user data directories and shortcuts
- **Smart Layout System**: Supports automatic grid arrangement and custom coordinate layouts, optimized for multi-monitor setups
- **Multi-Window Sync Control**: Real-time synchronization of mouse and keyboard input to all selected windows
- **Batch URL Opening**: Open specified URLs simultaneously across multiple windows
- **Shortcut Icon Replacement**: One-click replacement of multiple shortcut icons (numbered icons available in the icon folder)
- **Extension Popup Sync**: Optimized keyboard and mouse synchronization within extension pop-up windows
- **Right-Click Menu**: Right-click on window list to close windows and other quick operations

## ❇️ Requirements

- Windows 10/11 (64-bit)
- Python 3.9+
- Chrome browser (latest version)

## ❇️ Installation Guide

### Method 1: Build Standalone EXE (Recommended)

To build the program yourself, follow these steps:

1. **Install Python**
   ```bash
   # Download and install the latest Python from:
   # https://www.python.org/downloads/
   ```

2. **Prepare Files**
   - Ensure the following files are present in the directory:
     - `chrome_manager.py` (main program)
     - `build.py` (build script)
     - `app.manifest` (administrator privileges configuration)
     - `app.ico` (application icon)
     - `requirements.txt` (list of Python dependencies)

3. **Run the Build Script**
   ```bash
   # Run in the program directory:
   python build.py
   ```

4. **Locate the Output**
   - After building, find `chrome_manager.exe` in the `dist` directory
   - Double-click `chrome_manager.exe` to launch the program

### Method 2: Run from Source (Not Recommended)

1. **Install Python**
   ```bash
   # Download and install the latest Python from:
   # https://www.python.org/downloads/
   ```

2. **Install Dependencies**
   ```bash
   # Open Command Prompt (CMD) and run:
   pip install -r requirements.txt

   # Or manually install core dependencies:
   pip install pyinstaller==6.12.0 sv-ttk==2.6.0 keyboard==0.13.5 mouse==0.7.1 pywin32==309 wmi==1.5.1 requests==2.32.3 pillow==11.1.0

   # Optional for Win11 users (can be ignored if installation fails; the program adapts automatically):
   pip install win11toast==0.32
   ```

3. **Run the Program**
   ```bash
   # Run in the program directory:
   python chrome_manager.py
   ```

## ❇️ Usage Guide

### Preparation: Batch Create Environments

V2.0 introduces batch environment creation — no need to manually set up multi-instance structures:

1. **Configure Software Settings**
   - Open the Settings page (top-right corner of the main interface)
   - Set the directory for shortcuts
   - Set the directory for cache data

2. **Open Batch Environment Creation**
   - Click the "Batch Create Environment" tab at the bottom of the interface

3. **Create Environments**
   - Set the number of environments to create (e.g., `1-100` creates windows numbered 1 through 100)
   - Click the "Start Creation" button
   - The system automatically creates shortcuts and corresponding cache directories
   - A success message will be shown upon completion

4. **Environment Structure**
   After creation, the following structure is generated:
   ```
   Your shortcut directory
   ├── 1.lnk
   ├── 2.lnk
   ├── 3.lnk
   └── Data (your cache directory)
       ├── 1
       ├── 2
       └── 3
   ```

### Basic Operations

1. **Open Windows**
   - In the "Open Window" tab at the bottom, enter the browser window numbers you want to open (formats: `1-10`, `1,3,5`, or combined like `1-10,13,15`)
   - Click "Open Window" to launch the Chrome windows with those numbers

2. **Import Windows**
   - Click "Import Windows" to import currently open Chrome windows
   - Select the windows you want to operate on — usually clicking "Select All" is sufficient; V2.0 automatically excludes the system default browser

3. **Arrange Windows**
   - Use "Auto Arrange" for quick window organization
   - Or use "Custom Arrange" to set your own layout parameters

4. **Start Synchronization**
   - Select a master window (click the "Master" column); if none is selected, the first window is automatically chosen
   - Click "Start Sync" or use the configured hotkey

## ❇️ Notes

- Synchronization requires administrator privileges
- Although the program is generally not flagged by antivirus software, check your antivirus settings if you encounter errors
- Be mindful of system resource usage during batch operations

## FAQ

1. **Can't build the program?**
   - The most common cause is Python not being installed correctly or PATH environment variables not set properly
   - Ensure Python is installed in the default location and "Add Python to PATH" was checked during installation
   - Verify pip is working: run `pip --version`
   - Ensure all dependencies are installed
   - If build errors persist, try running Command Prompt as administrator

2. **Can't import windows?**
   - This usually means Chrome windows were not launched with the `--user-data-dir=` parameter
   - Use the properly created shortcuts to open windows
   - Ensure Chrome shortcut targets include a parameter like `--user-data-dir="D:\chrome duo\data\1"`

3. **Can't start synchronization?**
   - The program does not support multi-instance windows from logged-in Google accounts — such windows cannot be synchronized correctly
   - Always open windows through shortcuts with the `--user-data-dir` parameter
   - Verify the program is running as administrator
   - Make sure a master window is correctly selected
   - If using multiple monitors, verify screen settings are correct
   - If some windows are not syncing after enabling, try clicking the master window multiple times to re-calibrate

## ❇️ Changelog

### v2.0 🆕
- **✨ Core Technical Improvements**
  - **CDP Technology**: Introduced Chrome DevTools Protocol for more precise browser control and communication
  - **Multi-threading Upgrade**: Uses `concurrent.futures` for efficient parallel task processing, improving overall performance
  - **Sync Engine Refactored**: Rewrote mouse and keyboard event handling algorithms, significantly reducing system resource usage
  - **Security Enhancements**: Added path validation and process owner verification
  - **Memory Management**: Fixed memory leaks, significantly improving long-term stability

- **🌟 New Features**
  - **Batch Environment Creation**: One-click creation of multiple Chrome browser environments
  - **Multi-Monitor Support**: Added multi-display detection and management; windows can be independently arranged across different screens
  - **Tab Batch Management**: New "Keep Current Tab Only" and "Keep New Tab Only" functions
  - **Window Right-Click Menu**: Right-click on window list to close windows
  - **Sync Status Notifications**: System notifications for sync on/off state
  - **Batch Text Input**: Support for random numbers and specified text input across multiple windows

- **📊 Improvements**
  - **UI Optimization**: Integrated settings UI for a more intuitive experience
  - **Window Z-Order Optimization**: Improved window layering during arrangement and sync
  - **Arrangement Algorithm**: Optimized auto-arrange algorithm for better screen space utilization
  - **Window List Consistency**: Fixed window ordering inconsistencies in the list
  - **Sync Stability**: Fixed sync bugs after switching master window
  - **Batch URL Opening**: More stable and smooth batch URL opening
  - **Mouse Wheel Fix**: Fixed inconsistent scroll wheel sync amplitude
  - **Popup Handling**: Improved sync for extension pop-up windows
  - **Performance**: Reduced CPU and memory usage, optimized response under high load
  - **Error Recovery**: Added automatic recovery mechanisms

### v1.0
- Initial release
- Basic window management and synchronization

## License

This project is licensed under GPL-3.0. All rights reserved. Any use of this code must clearly attribute the source and commercial closed-source use is prohibited.

🔄 Continuous updates in progress