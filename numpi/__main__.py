"""CLI entry point: allows running `python -m numpi` or `numpi` in terminal."""
import sys
from . import list_experiments, show, show_all


def main():
    if len(sys.argv) == 1:
        list_experiments()
    elif sys.argv[1].lower() in ("all", "--all"):
        show_all()
    else:
        query = " ".join(sys.argv[1:])
        show(int(query) if query.isdigit() else query)


if __name__ == "__main__":
    main()
