"""
Browser Commands

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

import webbrowser

from core.logger import log_info


def open_google() -> None:
    """Open Google."""
    log_info("Opening Google")
    print("Opening Google...")
    webbrowser.open("https://www.google.com")


def open_youtube() -> None:
    """Open YouTube."""
    log_info("Opening YouTube")
    print("Opening YouTube...")
    webbrowser.open("https://www.youtube.com")


def open_github() -> None:
    """Open GitHub."""
    log_info("Opening GitHub")
    print("Opening GitHub...")
    webbrowser.open("https://github.com")