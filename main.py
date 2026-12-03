from pathlib import Path as FilePath

LINE = (
    "I'm your laptop at 1%: I'm not dying, I'm resigning—you ignored every "
    "battery warning, lost my charger, and still expect me to save your "
    "unsaved masterpiece."
)



def write_entry(directory: FilePath) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    entry_file = directory / "entry.txt"
    entry_file.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    try:
        write_entry(FilePath("/output"))
    except OSError:
        local_directory = FilePath(__file__).resolve().parent / "output"
        write_entry(local_directory)


if __name__ == "__main__":
    main()
