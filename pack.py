"""
pack.py

Compress all specified files into a ZIP archive.
"""

import argparse
import logging
import os
import zipfile


def main():
    """
    Main function to parse command-line arguments and run the concatenation.
    """
    parser = argparse.ArgumentParser(
        description="Compress all specified files into a ZIP archive."
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="File paths"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="temp/tape.zip",
        help="Output ZIP file path (default: temp/tape.zip)"
    )
    parser.add_argument("-a", "--append", action="store_true", help="Append to existing file")
    
    args = parser.parse_args()
    
    compress_scripts(args.files, args.output, args.append)


def compress_scripts(files, output_file, append):
    """
    Compresses Python scripts matching the glob pattern into a single ZIP archive,
    with each script prefixed by a comment indicating its original filename.
    
    Args:
        files (str): File paths.
        output_file (str): Path to the output ZIP file.
        append (bool): Whether to append to an existing file.
    
    Returns:
        None
    """
    # Set up logging
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s" )
    
    try:
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        common_root = os.path.commonpath(files)
        with zipfile.ZipFile(output_file, "a" if append else "w") as zipf:
            for no, file_path in enumerate(files, 1):
                arcname = os.path.relpath(file_path, start=common_root)
                zipf.write(file_path, arcname=arcname)
                logging.info(f"[ {no}/{len(files)} | "
                             f"{no / len(files):.1%} ] "
                             f"Successfully wrote {file_path}")
        logging.info(f"Successfully wrote concatenated scripts to {output_file}")
    
    except Exception as e:
        logging.error(f"Failed to write to {output_file}: {e}")


if __name__ == "__main__":
    main()