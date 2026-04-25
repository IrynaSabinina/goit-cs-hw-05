import asyncio
import os
import shutil
import logging
from pathlib import Path
import argparse


# ---------------- LOGGING ----------------
logging.basicConfig(
    filename="file_sorter.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# ---------------- COPY FILE (ASYNC WRAPPER) ----------------
async def copy_file(file_path: Path, output_folder: Path):
    try:
        extension = file_path.suffix[1:] or "no_extension"
        target_dir = output_folder / extension
        target_dir.mkdir(parents=True, exist_ok=True)

        target_path = target_dir / file_path.name

        # run blocking I/O in thread pool
        await asyncio.to_thread(shutil.copy2, file_path, target_path)

        print(f"Copied: {file_path} → {target_path}")

    except Exception as e:
        logging.error(f"Error copying {file_path}: {e}")


# ---------------- READ FOLDER RECURSIVELY ----------------
async def read_folder(source_folder: Path, output_folder: Path):
    tasks = []

    try:
        for root, _, files in os.walk(source_folder):
            for file in files:
                file_path = Path(root) / file
                tasks.append(copy_file(file_path, output_folder))

        await asyncio.gather(*tasks)

    except Exception as e:
        logging.error(f"Error reading folder {source_folder}: {e}")


# ---------------- MAIN ----------------
def main():
    parser = argparse.ArgumentParser(description="Async file sorter")
    parser.add_argument("source", help="Source folder path")
    parser.add_argument("output", help="Output folder path")

    args = parser.parse_args()

    source_folder = Path(args.source)
    output_folder = Path(args.output)

    if not source_folder.exists():
        print("Source folder does not exist!")
        return

    asyncio.run(read_folder(source_folder, output_folder))


# ---------------- ENTRY POINT ----------------
if __name__ == "__main__":
    main()