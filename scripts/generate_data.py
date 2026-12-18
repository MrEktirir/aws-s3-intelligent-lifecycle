from pathlib import Path
import os

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

KIB = 1024
MIB = 1024 * KIB

DATASETS = {
    "sales": {
        "count": 30,
        "size": 512 * KIB
    },
    "logs": {
        "count": 40,
        "size": 256 * KIB
    },
    "reports": {
        "count": 10,
        "size": 2 * MIB
    },
    "events": {
        "count": 20,
        "size": 512 * KIB
    }
}
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

KIB = 1024
MIB = 1024 * KIB

DATASETS = {
    "sales": {
        "count": 30,
        "size": 512 * KIB
    },
    "logs": {
        "count": 40,
        "size": 256 * KIB
    },
    "reports": {
        "count": 10,
        "size": 2 * MIB
    },
    "events": {
        "count": 20,
        "size": 512 * KIB
    }
}

def generate_dataset(category, count, size):
    directory = DATA_DIR / category
    directory.mkdir(parents=True, exist_ok=True)

    for index in range(1, count + 1):
        file_path = directory / f"{category}_{index:03d}.bin"

        with file_path.open("wb") as file:
            file.write(os.urandom(size))


def main():
    for category, config in DATASETS.items():
        generate_dataset(
            category=category,
            count=config["count"],
            size=config["size"]
        )
    
        total_files = 0
    total_bytes = 0

    print("\nDataset Summary")
    print("-" * 40)

    for category in DATASETS:
        files = list((DATA_DIR / category).glob("*.bin"))
        size = sum(file.stat().st_size for file in files)

        total_files += len(files)
        total_bytes += size

        print(
            f"{category}: {len(files)} files | "
            f"{size / MIB:.2f} MiB"
        )

    print("-" * 40)
    print(f"Total files: {total_files}")
    print(f"Total size: {total_bytes / MIB:.2f} MiB")

if __name__ == "__main__":
    main()


