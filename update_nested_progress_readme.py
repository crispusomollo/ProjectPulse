import re

README_FILE = "README.md"
OUTPUT_FILE = "README_UPDATED.md"
BAR_LENGTH = 20

def generate_progress_bar(completion, length=BAR_LENGTH):
    filled = int(length * completion / 100)
    empty = length - filled
    return f"{'🟩'*filled}{'⬜'*empty} {completion}%"

def parse_checklist(lines):
    sections = {}
    current_section = None
    section_pattern = re.compile(r'^(#{2,3})\s+(.*)')
    checklist_pattern = re.compile(r'^(\s*)- \[([ xX])\] (.+)')
    
    for line in lines:
        section_match = section_pattern.match(line)
        if section_match:
            current_section = section_match.group(2).strip()
            sections[current_section] = []
            continue
        
        checklist_match = checklist_pattern.match(line)
        if checklist_match and current_section:
            sections[current_section].append(line.rstrip())
    
    return sections

def calculate_completion(tasks):
    if not tasks:
        return 0
    completed = sum(1 for t in tasks if '- [x]' in t.lower())
    return int(completed / len(tasks) * 100)

def update_readme_with_bars(lines):
    sections = parse_checklist(lines)
    overall_completed = 0
    overall_total = 0
    
    new_lines = []
    for line in lines:
        section_header_match = re.match(r'^(#{2,3})\s+(.*)', line)
        if section_header_match:
            section_name = section_header_match.group(2).strip()
            new_lines.append(line)
            if section_name in sections:
                percent = calculate_completion(sections[section_name])
                overall_completed += sum(1 for t in sections[section_name] if '- [x]' in t.lower())
                overall_total += len(sections[section_name])
                bar = generate_progress_bar(percent)
                new_lines.append(f"\n**Completion:** {percent}%  \n`Progress: {bar}`\n")
            continue
        
        new_lines.append(line)
    
    updated_lines = []
    overall_percent = int(overall_completed / overall_total * 100) if overall_total else 0
    overall_bar = generate_progress_bar(overall_percent)
    
    for line in new_lines:
        if "## 📋 Overall Project Progress" in line:
            updated_lines.append(line)
            updated_lines.append(f"\n**Completion:** {overall_percent}%  \n`Progress: {overall_bar}`\n")
        else:
            updated_lines.append(line)
    
    return updated_lines

if __name__ == "__main__":
    with open(README_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    updated_lines = update_readme_with_bars(lines)
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.writelines(updated_lines)
    
    print(f"{OUTPUT_FILE} generated successfully! ✅")
