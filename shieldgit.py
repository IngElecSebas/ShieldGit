import re
import os
from rich.console import Console
from rich.table import Table

# Initialize rich console
console = Console()

def scan_files(target_folder):
    """
    Scans files in a target folder for specific patterns.

    Args:
        target_folder (str): Path to the folder to scan.

    Returns:
        list: A list of dictionaries with file details and detected issues.
    """
    patterns = {
        "OpenAI/Gemini API keys": r"(sk-[a-zA-Z0-9]{32,40}|[A-Za-z0-9_]{20,50}:{1}[A-Za-z0-9_]{20,50})",
        "Exposed passwords/tokens": r"PASSWORD\s*=\s*['\"]?.+['\"]?",
        "Insecure HTTP URLs": r"http://[^\"]+"
    }

    results = []

    # Walk through the target folder recursively
    for root, _, files in os.walk(target_folder):
        for file in files:
            if file.endswith((".py", ".json", ".env", ".txt")):
                file_path = os.path.join(root, file)

                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()

                    issues_found = []
                    for issue, pattern in patterns.items():
                        matches = re.findall(pattern, content)
                        if matches:
                            issues_found.append({"type": issue, "matches": matches})

                    if issues_found:
                        results.append({
                            "file": file_path,
                            "issues": issues_found
                        })

                except (UnicodeDecodeError, PermissionError) as e:
                    console.print(f"[bold red]Error reading file {file_path}: {e}[/bold red]")

    return results

def display_results(results):
    """
    Displays the scan results in a rich table.

    Args:
        results (list): List of file scan results.
    """
    if not results:
        console.print("[bold green]No issues found! Your code is clean![/bold green]")
        return

    table = Table(title="Scan Results")
    table.add_column("File", style="cyan", justify="left")
    table.add_column("Issue Type", style="magenta", justify="left")
    table.add_column("Details", style="yellow", justify="left")

    for result in results:
        for issue in result["issues"]:
            table.add_row(
                result["file"],
                issue["type"],
                ", ".join(issue["matches"][:3]) + ("..." if len(issue["matches"]) > 3 else "")
            )

    console.print(table)

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Scan for sensitive data exposure in code files.")
    parser.add_argument("target_folder", metavar="TARGET_FOLDER", type=str, help="Path to the folder to scan.")

    args = parser.parse_args()

    scan_results = scan_files(args.target_folder)
    display_results(scan_results)