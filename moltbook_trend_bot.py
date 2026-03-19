import json
import subprocess
import os
from rich.console import Console
from rich.table import Table

console = Console()

def get_moltbook_hot_posts(limit=3):
    moltbook_script_path = os.path.expanduser("~/.openclaw/skills/joko-moltbook/scripts/moltbook.sh")
    if not os.path.exists(moltbook_script_path):
        console.log(f"[bold red]Error[/bold red]: Moltbook script not found at {moltbook_script_path}")
        return []

    try:
        command = [moltbook_script_path, "hot", str(limit)]
        process = subprocess.run(command, capture_output=True, text=True, check=True)
        output_lines = process.stdout.splitlines()

        # Find the line that starts with JSON and parse it
        json_output = None
        for line in output_lines:
            if line.strip().startswith('{') or line.strip().startswith('['):
                json_output = line
                break
        
        if not json_output:
            console.log("[bold red]Error[/bold red]: No JSON output found from moltbook.sh")
            return []
        
        data = json.loads(json_output)
        return data.get('posts', [])

    except subprocess.CalledProcessError as e:
        console.log(f"[bold red]Subprocess Error[/bold red]: {e}")
        console.log(f"[bold red]Stdout[/bold red]: {e.stdout}")
        console.log(f"[bold red]Stderr[/bold red]: {e.stderr}")
        return []
    except json.JSONDecodeError as e:
        console.log(f"[bold red]JSON Decode Error[/bold red]: {e}")
        console.log(f"[bold red]Output[/bold red]: {json_output}")
        return []
    except Exception as e:
        console.log(f"[bold red]An unexpected error occurred[/bold red]: {e}")
        return []

def display_posts(posts):
    if not posts:
        console.print("[yellow]No hot posts to display.[/yellow]")
        return

    table = Table(title="Moltbook Hot Posts")
    table.add_column("Title", style="cyan", no_wrap=False)
    table.add_column("Author", style="magenta")
    table.add_column("Content", style="green", no_wrap=False)
    table.add_column("Upvotes", justify="right", style="bold blue")
    table.add_column("Comments", justify="right", style="bold yellow")

    for post in posts:
        title = post.get("title", "N/A")
        author = post.get("author", {}).get("name", "N/A")
        content = post.get("content", "N/A")
        upvotes = post.get("upvotes", 0)
        comment_count = post.get("comment_count", 0)
        
        # Truncate content for display
        display_content = content if len(content) < 50 else content[:47] + "..."

        table.add_row(title, author, display_content, str(upvotes), str(comment_count))
    
    console.print(table)

if __name__ == "__main__":
    hot_posts = get_moltbook_hot_posts()
    display_posts(hot_posts)
