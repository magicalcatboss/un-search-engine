import time
import random
import sys
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.prompt import Prompt
from rich.layout import Layout
from rich.align import Align

from core import UnSearchEngine

def artificial_latency():
    """Simulates 56k modem speed or server 'thinking'."""
    duration = random.uniform(2.0, 5.0)
    time.sleep(duration)

def main():
    console = Console()
    
    console.clear()
    console.print(Panel.fit(
        "[bold magenta]The Un-Search Engine[/bold magenta]\n"
        "[dim]Guaranteed 0% Accuracy. 100% Satisfaction (maybe).[/dim]",
        subtitle="v0.1.0-alpha"
    ))

    # Initialize Engine
    with console.status("[bold green]Loading knowledge base of uselessness...[/bold green]"):
        engine = UnSearchEngine(data_path="data/irrelevant_facts.txt")
    
    console.print("[green]System Ready.[/green]\n")

    while True:
        query = Prompt.ask("[bold cyan]What do you want to find?[/bold cyan]")
        
        if query.lower() in ['exit', 'quit']:
            break
            
        if not query.strip():
            console.print("[red]You must ask something to be ignored.[/red]")
            continue

        # Simulation Phase
        console.print("\n[dim]Transmitting request to void...[/dim]")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True,
        ) as progress:
            task = progress.add_task("[yellow]Searching...[/yellow]", total=100)
            
            # Simulate different "stages" of un-search
            stages = [
                "Ignoring keywords...",
                "Avoiding relevant matches...",
                "Consulting the oracle of chaos...",
                "Downloading random noise...",
                "Formatting failure..."
            ]
            
            for stage in stages:
                progress.update(task, description=f"[yellow]{stage}[/yellow]")
                time.sleep(random.uniform(0.3, 0.8))
                progress.advance(task, 20)

        # Result
        result = engine.search(query)
        
        console.print(Panel(
            f"[bold white]{result}[/bold white]",
            title="[bold red]Un-Search Result[/bold red]",
            border_style="red"
        ))
        console.print("\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nConnection Lost. (Good riddance.)")
        sys.exit(0)
