"""
Main Entry Point

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from core.assistant import AssistantController


def main():

    assistant = AssistantController()

    assistant.start()

    while True:

        command = input("Jarvis > ").strip()

        if command.lower() == "exit":
            break

        assistant.run_command(command)

    assistant.shutdown()


if __name__ == "__main__":
    main()