import re
from datetime import datetime, timedelta
import os
import subprocess

# Paths based on your ACTIVE_TASKS.md structure
ACTIVE_TASKS_PATH = "System/Tasks/Active/ACTIVE_TASKS.md"
ARCHIVE_PATH = "System/Tasks/.archive/SESSION_ARCHIVE.md"

def wrap_collapsible(content):
    """Wrap completed sections in collapsible Markdown for readability."""
    # Match completed sections and wrap in <details> tags
    pattern = r'### ✅ COMPLETED \((.*?)\)(.*?)(?=###|$)'
    def replacement(match):
        date, section = match.groups()
        return f'<details><summary>COMPLETED {date}</summary>\n{section.strip()}\n</details>'
    return re.sub(pattern, replacement, content, flags=re.DOTALL)

def estimate_tokens(content):
    """Estimate token count (~4 chars per token)."""
    return int(len(content) / 4)

def archive_completed_tasks():
    # Read ACTIVE_TASKS.md
    with open(ACTIVE_TASKS_PATH, 'r') as f:
        content = f.read()

    # Find completed tasks older than 1 day
    completed_pattern = r'### ✅ COMPLETED \((.*?)\)(.*?)(?=###|$)'
    matches = re.findall(completed_pattern, content, re.DOTALL)
    to_archive = []
    for date, section in matches:
        try:
            task_date = datetime.strptime(date, '%d/%m/%Y')
            if task_date < datetime.now() - timedelta(days=1):
                to_archive.append((date, section.strip()))
        except ValueError:
            continue  # Skip malformed dates

    if not to_archive:
        print("No tasks to archive.")
    else:
        # Create/append to SESSION_ARCHIVE.md
        os.makedirs(os.path.dirname(ARCHIVE_PATH), exist_ok=True)
        archive_content = f"# Session Archive\n\n" if not os.path.exists(ARCHIVE_PATH) else ""
        with open(ARCHIVE_PATH, 'a' if os.path.exists(ARCHIVE_PATH) else 'w') as f:
            if archive_content:
                f.write(archive_content)
            for date, section in to_archive:
                f.write(f"## Session - Archived {datetime.now().strftime('%d/%m/%Y')}\n{section}\n\n")

        # Remove archived tasks from ACTIVE_TASKS.md
        for date, section in to_archive:
            content = content.replace(f"### ✅ COMPLETED ({date}){section}", "")

    # Wrap remaining completed tasks in collapsible tags
    content = wrap_collapsible(content)

    # Add token count footer
    token_count = estimate_tokens(content)
    content = content.rstrip() + f"\n\n**Token Count:** ~{token_count} (Active: ~{estimate_tokens(content.split('## NOW')[1] if '## NOW' in content else content)}, Archives: ~{estimate_tokens(''.join(section for _, section in to_archive)) if to_archive else 0}, Protocol: ~200)\n"

    # Write updated ACTIVE_TASKS.md
    with open(ACTIVE_TASKS_PATH, 'w') as f:
        f.write(content.strip() + "\n")

    # Commit changes via git (aligned with Obsidian plugin)
    subprocess.run(["git", "add", ACTIVE_TASKS_PATH, ARCHIVE_PATH], check=True)
    subprocess.run(["git", "commit", "-m", "Archive completed tasks and add collapsible Markdown"], check=True)
    print(f"Archived tasks from {', '.join(date for date, _ in to_archive) if to_archive else 'none'}. Wrapped completed sections in <details>. Committed. Token count: ~{token_count}")

if __name__ == "__main__":
    archive_completed_tasks()
