import os
import subprocess

path = os.path.abspath("index.html")

chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe"

# mode app = pas de barre + pas de message
subprocess.Popen([chrome_path, "--kiosk", path])