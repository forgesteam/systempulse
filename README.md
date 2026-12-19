# SystemPulse
Local Windows system monitor by Aayushmaan Shah.

## Run
Install Python 3.10+ from python.org (enable Python launcher). Extract the ZIP, double-click install.bat, then start.bat. Keep the terminal open. Open http://127.0.0.1:8765 if the browser does not open. Ctrl+C stops the server. Internet is needed for initial dependency installation only. Do not open dashboard.html directly or deploy it on GitHub Pages: the Python backend supplies live readings.

## Features
12 separate pages: overview, hardware, temperatures, processes, storage, network, battery, gaming, diagnostics, smart assistant, reports, settings. Real CPU/per-core, RAM/swap, disk, network, process and battery metrics where supported; live history; process search/sort; JSON and CSV exports; session timer; threshold warnings; persistent theme, density and refresh settings. No paid APIs. Localhost only. Reports may include private local system information.

## Limitations
Windows psutil generally cannot provide temperatures/fans. GPU, FPS, SMART, battery wear, BIOS and motherboard details, process termination, automatic cleanup, PDF and tray integration are not implemented. Assistant is rule-based, not an LLM. History is in browser memory. This is not a 100-feature release. Windows-specific testing is required.

## Modular architecture
Backend collectors live in monitor/, frontend styles and scripts in static/. Run tests from the project root with `python -m unittest discover -s tests`.
