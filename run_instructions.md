# Hello World Web Server

This is a simple web server that serves a "Hello World" HTML page.

## Files Created

- `index.html` - The main HTML page displaying "Hello World"
- `server.py` - A Python web server with basic routing
- `run_instructions.md` - This file with instructions

## How to Run

### Option 1: Using the Python Server
```bash
python3 server.py
```

### Option 2: Using a Custom Port
```bash
python3 server.py 3000
```

### Option 3: Make it executable and run directly
```bash
./server.py
```

## What It Does

1. Starts a web server on port 8000 (or specified port)
2. Serves the `index.html` file when you visit `http://localhost:8000`
3. Automatically tries to open your default browser
4. Handles basic routing (root path `/` serves `index.html`)

## Access the Page

Once the server is running, open your browser and go to:
- `http://localhost:8000` (or whatever port you specified)

You should see a nicely styled "Hello World" message.

## Stop the Server

Press `Ctrl+C` in the terminal to stop the server.

## Features

- Simple routing that serves `index.html` for the root path
- Automatic browser opening
- Custom port support
- Clean logging
- Styled HTML page with responsive design