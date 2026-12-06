"""
numpi - Lab Experiment Code Viewer & Reference Package.

Usage:
    import numpi
    numpi.list_experiments()        # Show all available experiment numbers and names
    numpi.show(1)                   # Display code for Experiment 1
    numpi.show("linear algebra")    # Search & display code by experiment name
    numpi.show_all()                # Display all experiments
    numpi.get(5)                    # Return code string for Experiment 5
"""

from .experiments import EXPERIMENTS

__version__ = "0.1.0"
__all__ = ["list_experiments", "show", "show_all", "get", "EXPERIMENTS"]


def list_experiments() -> None:
    """Print a formatted table of all experiment numbers and names."""
    print("=" * 68)
    print(f"{'No.':<5} | {'Experiment Name':<45} | {'Key'}")
    print("-" * 68)
    for exp_no, info in sorted(EXPERIMENTS.items()):
        print(f"{exp_no:<5} | {info['name']:<45} | {info['slug']}")
    print("=" * 68)


def get(identifier) -> str:
    """Retrieve the source code string for an experiment by number or partial name."""
    if isinstance(identifier, int):
        if identifier in EXPERIMENTS:
            return EXPERIMENTS[identifier]["code"]
        raise KeyError(f"Experiment {identifier} not found. Run numpi.list_experiments() to see valid numbers.")

    if isinstance(identifier, str):
        query = identifier.strip().lower()
        # Check exact slug or number string first
        if query.isdigit() and int(query) in EXPERIMENTS:
            return EXPERIMENTS[int(query)]["code"]
        for exp_no, info in EXPERIMENTS.items():
            if query == info["slug"].lower() or query == info["name"].lower():
                return info["code"]
        # Partial substring match
        matches = [
            (exp_no, info)
            for exp_no, info in EXPERIMENTS.items()
            if query in info["name"].lower() or query in info["slug"].lower()
        ]
        if len(matches) == 1:
            return matches[0][1]["code"]
        elif len(matches) > 1:
            names = ", ".join(f"{n}: {i['name']}" for n, i in matches)
            raise ValueError(f"Multiple experiments matched '{identifier}': {names}. Please be more specific.")
        raise KeyError(f"No experiment matched '{identifier}'. Run numpi.list_experiments() to see options.")

    raise TypeError("Identifier must be an int (experiment number) or str (experiment name).")


def show(identifier=None) -> None:
    """Display the code for a specific experiment (or list all if identifier is None)."""
    if identifier is None:
        list_experiments()
        return

    if isinstance(identifier, int) and identifier in EXPERIMENTS:
        info = EXPERIMENTS[identifier]
        print(f"\n{'=' * 68}\nEXPERIMENT {identifier}: {info['name']}\n{'=' * 68}")
        print(info["code"])
        return

    code = get(identifier)
    # Find matched metadata for header
    for exp_no, info in EXPERIMENTS.items():
        if info["code"] == code:
            print(f"\n{'=' * 68}\nEXPERIMENT {exp_no}: {info['name']}\n{'=' * 68}")
            break
    print(code)


def show_all() -> None:
    """Display all experiments sequentially."""
    for exp_no in sorted(EXPERIMENTS.keys()):
        show(exp_no)


# Dynamic convenience attributes: numpi.exp1, numpi.exp2, ...
def __getattr__(name: str):
    if name.startswith("exp") and name[3:].isdigit():
        exp_no = int(name[3:])
        if exp_no in EXPERIMENTS:
            show(exp_no)
            return EXPERIMENTS[exp_no]["code"]
    raise AttributeError(f"module 'numpi' has no attribute '{name}'")
