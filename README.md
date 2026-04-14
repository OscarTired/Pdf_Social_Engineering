<div align="center">
<h1>Social Engineering PDF Demo</h1>

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Educational Purpose](https://img.shields.io/badge/purpose-educational-green.svg)](#)
[![Social Engineering](https://img.shields.io/badge/topic-social%20engineering-red.svg)](#)
</div>

This project is just a simple, harmless demo built to explain and showcase vulnerabilities, specifically focusing on Social Engineering. It generates a fake invoice PDF that contains a clickable link. When the victim clicks the link, they are redirected to a local web page that simulates a "hack" taking over their computer.

It is meant to be used for security awareness talks or presentations to show people why they shouldn't click on links in PDFs from unknown sources. There is no actual malware here, just a bunch of HTML, CSS, JavaScript tricks (and a Rickroll) to make a point.

## Getting Started

You will need Python 3.10 or newer installed on your machine.

### Quick Setup

If you are on Windows, you can just run `setup.bat`. It will automatically create a virtual environment, activate it, and install the required packages.

If you prefer doing it manually:

```bash
# 1. Create a virtual environment
python -m venv venv

# 2. Activate the virtual environment
venv\Scripts\activate

# 3. Install the dependencies
pip install -r requirements.txt
```

## How to run the demo

Make sure your virtual environment is active. You will need two terminal windows.

**Terminal 1: Start the local web server**
```bash
python server.py
```
This will serve the fake payload on port 8080.

**Terminal 2: Generate the PDF**
```bash
python generate_pdf.py
```
You only need to run this once, or whenever you change the PDF generation code. It creates the fake invoice in the `output/` folder.

## The Demo Flow

1. Start the server as explained above.
2. Open `output/factura_pendiente.pdf` in any PDF viewer (browser, Adobe Reader, etc.).
3. Click the big red button inside the PDF that says "VERIFICAR Y PAGAR AHORA".
4. A browser tab will open showing a fake terminal, a progress bar stealing files, and a Rickroll video to simulate a system compromise.
5. After about 10 seconds, a button will appear allowing you to reveal an educational message explaining what just happened and how to stay safe.

## Project Structure

```
generate_pdf.py        -> Script that creates the trap PDF
server.py              -> Custom HTTP server for the payload
payload/index.html     -> The simulated attack page
payload/rick_roll.mp4  -> Local video file for the prank
output/                -> Folder where the generated PDF is saved
requirements.txt       -> Python dependencies
setup.bat              -> Quick environment setup script for Windows
```
