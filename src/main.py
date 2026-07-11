from rich.console import Console
from rich.panel import Panel

from src.chatbot.chat import get_response
from src.config.settings import load_env

console = Console()


def main() -> None:
    load_env()
    console.print(Panel.fit("[bold cyan]Chatbot[/bold cyan] — type [dim]quit[/dim] to exit"))
    while True:
        user_input = console.input("[bold yellow]You:[/bold yellow] ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            break
        response = get_response(user_input)
        console.print(f"[bold green]Bot:[/bold green] {response}\n")


if __name__ == "__main__":
    main()
