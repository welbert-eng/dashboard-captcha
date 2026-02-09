import os
os.system("""pyinstaller --onefile --windowed --add-data "engine;engine" --add-data "api;api" --add-data "web;web" app.py""")