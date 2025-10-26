import re
from datetime import datetime, timedelta
import os
import subprocess
import logging

# Setup logging for debugging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Paths based on your ACTIVE_TASKS.md structure
ACTIVE_TASKS_PATH = "System/Tasks/Active/ACTIVE_TASKS.md"
ARCHIVE_PATH = "System/Tasks/.archive/SESSION_ARCHIVE.md"

def wrap_collapsible(content):
    """Wrap completed sections in collapsible Markdown for readability."""
    pattern = r'###\s*[✅✔â]+\s*COMPLETED \((.*?)(?: - .*?)?\)\n*(.*?)(?=(###|\n## |\Z))'
    def replacement(match):
        date, section, _ = match.groups()
        return f'<details><summary>COMPLETED {date}</summary>\n{section.strip()}\n</details>'
    return re.sub(pattern, replacement, content, flags=re.DOTALL | re.UNICODE)

def estimate_tokens(content):
    """Estimate token count (rough: ~4 chars per token)."""
    return int(len(content) / 4)

def archive_completed_tasks():
    if not os.path.exists(ACTIVE_TASKS_PATH):
        logging.error(f"{ACTIVE_TASKS_PATH} not found.")
        return

    # Read ACTIVE_TASKS.md
    with open(ACTIVE_TASKS_PATH, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()
    # Normalize checkboxes
    content = content.replace('[â]', '[✅]').replace('[✔]', '[✅]')
    logging.info(f"ACTIVE_TASKS.md content (first 500 chars): {content[:500]}")

    # Find completed tasks older than 1 day - check both ### format and <details> format (content already normalized)
    completed_patterns = [
        r'###\s*[✅]+\s*COMPLETED \((.*?)(?: - .*?)?\)\n*(.*?)(?=(###|\n## |\Z))',  # Original ### format
        r'<details><summary>COMPLETED (.*?)(?: - .*?)?</summary>\n*(.*?)(?=</details>)'  # Collapsible format
    ]
    all_matches = []
    for pattern in completed_patterns:
        matches = re.findall(pattern, content, re.DOTALL | re.UNICODE)
        all_matches.extend(matches)
    logging.info(f"Found {len(all_matches)} completed sections.")
    to_archive = []
    current_date = datetime.now()
    for match in all_matches:
        if len(match) == 3:
            date, section, _ = match
        else:
            date, section = match
        date = date.strip()
        section = section.replace('[â]', '[✅]').replace('[✔]', '[✅]')  # Normalize in section
        logging.info(f"Processing section: ### ✅ COMPLETED ({date})\n{section[:100]}...")
        if section.strip().startswith('[TEST DATA]'):
            section = '\n'.join(line for line in section.split('\n') if not line.strip().startswith('[TEST DATA]'))
        try:
            for fmt in ['%d/%m/%Y', '%m/%d/%Y', '%d-%m-%Y', '%Y-%m-%d']:
                try:
                    task_date = datetime.strptime(date, fmt)
                    break
                except ValueError:
                    continue
            else:
                logging.warning(f"Failed to parse date '{date}' with any format.")
                continue
            if task_date <= datetime(2025, 10, 24, 23, 59, 59):
                to_archive.append((date, section.strip()))
                logging.info(f"Task to archive: COMPLETED {date}")
            else:
                logging.info(f"Skipping recent task: COMPLETED {date}")
        except ValueError as e:
            logging.warning(f"Failed to parse date '{date}': {e}")
            continue

    # Track changes
    changes_made = False

    # Archive tasks if any
    if to_archive:
        os.makedirs(os.path.dirname(ARCHIVE_PATH), exist_ok=True)
        archive_content = """---
doc_type: task
status: complete
topics: [task_archive, completed_projects]
---

# Session Archive

""" if not os.path.exists(ARCHIVE_PATH) else ""
        with open(ARCHIVE_PATH, 'a' if os.path.exists(ARCHIVE_PATH) else 'w', encoding='utf-8') as f:
            if archive_content:
                f.write(archive_content)
            for date, section in to_archive:
                f.write(f"## Session - Archived {current_date.strftime('%d/%m/%Y')}\n{section}\n\n")
        logging.info(f"Archived tasks to {ARCHIVE_PATH}: {', '.join(date for date, _ in to_archive)}")
        changes_made = True

        # Remove archived tasks from ACTIVE_TASKS.md
        for date, section in to_archive:
            content = content.replace(f"### ✅ COMPLETED ({date}){section}", "")
            content = content.replace(f"### â COMPLETED ({date}){section}", "")
            content = content.replace(f"### ✔ COMPLETED ({date}){section}", "")
            # Also remove the <details> format if any
            full_details = f"<details><summary>COMPLETED ({date})</summary>{section}</details>"
            content = re.sub(re.escape(full_details), '', content, flags=re.DOTALL)
            full_details_nl = f"<details><summary>COMPLETED ({date})</summary>\n{section}\n</details>"
            content = re.sub(re.escape(full_details_nl), '', content, flags=re.DOTALL)
        changes_made = True

    # Wrap remaining completed tasks in collapsible tags
    original_content = content
    content = wrap_collapsible(content)
    if content != original_content:
        changes_made = True

    # Add token count footer
    token_count = estimate_tokens(content)
    active_section = content.split('## NOW')[1] if '## NOW' in content else content
    footer = f"\n\n**Token Count:** ~{token_count} (Active: ~{estimate_tokens(active_section)}, Archives: ~{estimate_tokens(''.join(section for _, section in to_archive)) if to_archive else 0}, Protocol: ~200)\n"
    if footer not in content:
        content = content.rstrip() + footer
        changes_made = True

    # Add Quick Summary section
    pending_tasks = content.count(' - [ ] ')
    high_priority_count = len(re.findall(r' - \[ \] .*HIGH.*', content, re.IGNORECASE | re.MULTILINE))
    summary = f"""## Quick Summary (As of {current_date.strftime('%d/%m/%Y')})

- High Priority: {high_priority_count}
- Pending Tasks: {pending_tasks}
"""
    if '## NOW' in content:
        content = content.replace('## NOW', summary + '\n\n## NOW', 1)
    else:
        content += '\n\n' + summary
    changes_made = True

    # Write updated ACTIVE_TASKS.md if changed
    if changes_made:
        with open(ACTIVE_TASKS_PATH, 'w', encoding='utf-8') as f:
            f.write(content.strip() + "\n")
        logging.info(f"Updated {ACTIVE_TASKS_PATH} with collapsible tags and token footer.")

        # Commit changes via git
        git_files = [ACTIVE_TASKS_PATH]
        if to_archive and os.path.exists(ARCHIVE_PATH):
            git_files.append(ARCHIVE_PATH)
        try:
            subprocess.run(["git", "add", "--force"] + git_files, check=True)
            try:
                subprocess.run(["git", "commit", "-m", "Cline: Archive completed tasks"], check=True)
                logging.info(f"Committed changes: {git_files}")
            except subprocess.CalledProcessError as e:
                if "nothing to commit" in str(e):
                    logging.info("No changes to commit (git reports clean).")
                else:
                    raise
        except subprocess.CalledProcessError as e:
            logging.error(f"Git add failed: {e}")
            return
    else:
        logging.info("No changes to commit.")

    print(f"Archived tasks: {', '.join(date for date, _ in to_archive) if to_archive else 'none'}. Wrapped completed sections in <details>. {'Committed' if changes_made else 'No changes made'}. Token count: ~{token_count}")

if __name__ == "__main__":
    archive_completed_tasks()
