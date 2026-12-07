
import argparse
from pprint import pprint

from data_toolkit.readers import (
    validate_file,
    get_file_extension,
    read_csv,
    read_json,
)
from data_toolkit.inspection import inspection_dataframe
from data_toolkit.sampling import sample_dataframe


def main():
    parser = argparse.ArgumentParser(
        description="Python Data Toolkit - Membaca dan memeriksa data."
    )

    parser.add_argument(
        "command",
        choices=["inspect", "sample"],
        help="Command yang ingin dijalankan",
    )

    parser.add_argument(
        "file",
        type=str,
        help="Path file CSV atau JSON",
    )

    parser.add_argument(
        "--rows",
        "-n",
        type=int,
        default=5,
        help="Jumlah baris untuk ditampilkan atau diambil",
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed untuk sampling",
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Tampilkan informasi tambahan",
    )

    args = parser.parse_args()

    # 1. Validasi file
    file_path = validate_file(args.file)

    # 2. Identifikasi format file
    extension = get_file_extension(file_path)

    # 3. Baca file berdasarkan format
    if extension == ".csv":
        df = read_csv(file_path)
    elif extension == ".json":
        df = read_json(file_path)
    else:
        parser.error(f"Format file tidak didukung: {extension}")

    if args.verbose:
        print(f"File: {file_path}")
        print(f"Format: {extension}")
        print(f"Jumlah data: {len(df)}")

    # 4. Jalankan command
    if args.command == "inspect":
        result = inspection_dataframe(df)
        pprint(result)

    elif args.command == "sample":
        if args.rows <= 0:
            parser.error("--rows harus lebih besar dari 0")

        result = sample_dataframe(
            df,
            rows=args.rows,
            seed=args.seed,
        )

        print(result)


if __name__ == "__main__":
    main()
