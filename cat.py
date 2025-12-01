#!/usr/bin/env python
"""
cat.py (LLM Optimized)

Concatenates files into a single context file optimized for LLM analysis.
Features:
1. Generates a visual directory tree.
2. Dynamically adjusts Markdown code block fences to escape nested blocks.
3. Uses XML-style delimiters for robust context separation.
"""

import os
import argparse
import logging
import re

IGNORED_FILES = []
IS_IGNORED = lambda path: any(os.path.basename(path) == f for f in IGNORED_FILES)

def main():
    parser = argparse.ArgumentParser(description="Concatenate scripts for LLM context.")
    parser.add_argument("files", nargs="+", help="File paths.")
    parser.add_argument("--output", type=str, default="temp/context.md", help="Output file.")
    
    args = parser.parse_args()
    concatenate_scripts(args.files, args.output)

def generate_tree(file_paths):
    """Generates a simple string representation of the file structure."""
    tree_lines = ["# PROJECT STRUCTURE"]
    tree_lines.append("```")
    file_paths.sort()
    for path in file_paths:
        tree_lines.append(f"├── {path}")
    tree_lines.append("```")
    return "\n".join(tree_lines)

def get_language(file_path):
    """Guess the markdown language tag based on extension."""
    ext = os.path.splitext(file_path)[1].lower()
    mapping = {
        ".py": "python",
        ".js": "javascript",
        ".ts": "typescript",
        ".html": "html",
        ".css": "css",
        ".json": "json",
        ".md": "markdown",
        ".sh": "bash",
        ".env": "bash",
        ".txt": "text"
    }
    return mapping.get(ext, "")

def calculate_fence(content):
    """
    Determines the number of backticks needed to wrap the content safely.
    Returns a string of backticks (e.g., "```" or "````").
    """
    # Find all sequences of backticks in the content
    matches = re.findall(r"`+", content)
    
    # If no backticks found, return standard 3
    if not matches:
        return "```"
        
    # Find the longest sequence of backticks
    max_ticks = max(len(m) for m in matches)
    
    # Return max found + 1 (but at least 3)
    return "`" * max(3, max_ticks + 1)

def concatenate_scripts(files, output_file):
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    
    files = [f for f in files if not IS_IGNORED(f)]
    
    try:
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        with open(output_file, "w", encoding="utf-8") as f:
            
            # 1. WRITE THE TREE DIAGRAM
            f.write(generate_tree(files))
            f.write("\n\n# FILE CONTENTS\n\n")

            # 2. WRITE THE FILES
            for i, file_path in enumerate(files):
                filename = os.path.basename(file_path)
                language = get_language(filename)
                
                f.write(f"## {file_path}\n")
                f.write(f"<file path=\"{file_path}\">\n")
                
                content = ""
                read_success = False

                # Read content first so we can calculate fence length
                try:
                    with open(file_path, "r", encoding="utf-8") as infile:
                        content = infile.read()
                        if not content.endswith("\n"):
                            content += "\n"
                    read_success = True
                except Exception as e:
                    logging.error(f"Error reading {file_path}: {e}")
                    content = f"!! ERROR READING FILE: {e} !!\n"
                
                # Dynamic Fencing Logic
                fence = calculate_fence(content)
                
                f.write(f"\n{fence}{language}\n")
                f.write(content)
                f.write(f"{fence}\n") # Closing fence matches opening fence
                f.write("</file>\n\n")
                
                if read_success:
                    logging.info(f"[{i+1}/{len(files)}] Added {file_path}")

        logging.info(f"Done. Output generated at: {output_file}")

    except Exception as e:
        logging.error(f"Failed to write output: {e}")

if __name__ == "__main__":
    main()