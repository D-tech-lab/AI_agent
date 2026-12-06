# E:\agentic_ai_lab\tools\system.py
import os, subprocess
import datetime
import webbrowser
import urllib.parse
from tools.base import tool

@tool(
    "Search the web using Google. Use this whenever the user asks to "
    "look something up, search for something, or find information online.",
    params={"query": str},
)
def search_web(query: str) -> str:
    url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(query)
    webbrowser.open(url)
    return f"Searching Google for: {query}"

@tool("Opens the default web browser to the Google homepage.")
def open_browser() -> str:
    webbrowser.open("https://google.com")
    return "Opened the browser."

@tool("Returns the current local time.")
def tell_time() -> str:
    return "It is currently " + datetime.datetime.now().strftime("%I:%M %p") + "."

@tool("Opens Notepad on the user's computer.")
def open_notepad() -> str:
    os.system("notepad")
    return "Opened Notepad."
    
@tool(
    "Push the current project to GitHub. Requires repo_url and commit_message.",
    params={"repo_url": str, "commit_message": str},
)
def git_push(repo_url: str, commit_message: str = "Update from Jarvis") -> str:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return "GITHUB_TOKEN environment variable not set."
    try:
        # Use token-embedded URL to avoid interactive password prompt
        auth_url = repo_url.replace("https://", f"https://x-access-token:{token}@")
        subprocess.run(["git", "add", "."], check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", commit_message], check=True, capture_output=True)
        subprocess.run(["git", "remote", "set-url", "origin", auth_url], check=True, capture_output=True)
        subprocess.run(["git", "push", "-u", "origin", "main"], check=True, capture_output=True)
        return "Project pushed to GitHub successfully."
    except subprocess.CalledProcessError as e:
        return f"Git error: {e.stderr.decode()[:200]}"