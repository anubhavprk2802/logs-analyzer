import argparse
import sys
from pathlib import Path

# Function to take a command line argument and use it as a target path
def get_target_path_from_cli() -> str:
    arg_parser = argparse.ArgumentParser(prog="Log-Analyzer",
                                     description="Log analyzer to analyze and return summary of log file")
    arg_parser.add_argument('--path',type=str, help="Give file path for log file")
    args = arg_parser.parse_args()

    if args.path:
        target_path =Path(args.path)
    else:
        default_dir = Path(__file__).parent.resolve()
        target_path = default_dir / "logs" / "sample.log"

    if not target_path.exists():
        print(f"ERROR: Path does not exist: {target_path}")
        sys.exit(1)
    if not target_path.is_file():
        print(f"ERROR: Path is not a valid file: {target_path}")
        sys.exit(1)
    else:
        return str(target_path)