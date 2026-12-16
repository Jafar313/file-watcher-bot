from __future__ import annotations

import os
from pathlib import Path
import logging
import requests
import time
from pathlib import Path
from dotenv import load_dotenv
from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer

load_dotenv()
LOGGER = logging.getLogger("file_watcher")
TOKEN = os.getenv("BALE_TOKEN", "")
CHAT_ID = os.getenv("CHAT_ID", "5100816041")
API = f"https://tapi.bale.ai/bot{TOKEN}"

class WatcherHandler(FileSystemEventHandler):
    """Log file creation, modification, deletion, and move events."""

    def on_any_event(self, event: FileSystemEvent) -> None:
        if event.is_directory or event.event_type not in {
            "created",
            # "modified",
            # "deleted",
            # "moved",
        }:
            return

        event_name = event.event_type.upper()
        source = Path(event.src_path)

        if event.event_type == "moved":
            destination = Path(event.dest_path)
            LOGGER.info("%s: %s -> %s", event_name, source, destination)
        else:
            LOGGER.info("%s: %s", event_name, source)
            sendPhoto(source)

def sendPhoto(path: Path) -> None:
    url = f"{API}/sendPhoto"

    with path.open("rb") as photo:
        response = requests.post(
            url,
            data={"chat_id": CHAT_ID},
            files={"photo": (path.name, photo)},
            timeout=30
        )

    response.raise_for_status()

    result = response.json()

    if not result.get("ok"):
        LOGGER.error("Failed to send photo %s: %s", path, result)
    else:
        LOGGER.info("Photo sent successfully: %s", path.name)


# def parse_args() -> argparse.Namespace:
#     parser = argparse.ArgumentParser(
#         description="Watch a directory for filesystem changes."
#     )
#     parser.add_argument(
#         "directory",
#         nargs="?",
#         default=".",
#         type=Path,
#         help="Directory to watch (default: current directory).",
#     )
#     parser.add_argument(
#         "--non-recursive",
#         action="store_true",
#         help="Watch only the specified directory, not its subdirectories.",
#     )
#     return parser.parse_args()


def main() -> None:
    # args = parse_args()
    # directory = args.directory.expanduser().resolve()
    directory = Path(os.getenv("DIRECTORY", os.path.expanduser('~')))

    if not directory.exists() or not directory.is_dir():
        raise SystemExit(f"Error: '{directory}' is not an existing directory.")

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    observer = Observer()
    observer.schedule(
        WatcherHandler(),
        str(directory),
        # recursive=not args.non_recursive,
        recursive=True,
    )

    try:
        observer.start()
        LOGGER.info("Watching: %s", directory)
        LOGGER.info("Press Ctrl+C to stop.")

        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        LOGGER.info("Stopping watcher...")
    finally:
        observer.stop()
        observer.join()


if __name__ == "__main__":
    main()
