# `numpi`

A lightweight Python package containing all lab experiments organized by **experiment number** and **experiment name**.

## Install Directly from GitHub (Internet)

Once uploaded to your GitHub repository (e.g., `https://github.com/<your-username>/numpi`), anyone can install it directly over the internet using `pip`:

```bash
pip install git+https://github.com/<your-username>/numpi.git
```

Or inside a Jupyter Notebook cell:

```python
!pip install -q git+https://github.com/<your-username>/numpi.git
```

## Usage

```python
import numpi

# 1. List all experiment numbers and names
numpi.list_experiments()

# 2. Display code by experiment number
numpi.show(1)
numpi.show(8)

# 3. Display code by experiment name (partial match supported)
numpi.show("linear algebra")
numpi.show("matplotlib")

# 4. Shortcut attribute access (prints code and returns string)
numpi.exp7

# 5. Get raw code string programmatically (e.g., to copy or exec)
code_str = numpi.get(5)

# 6. Display all experiments
numpi.show_all()
```

### Command Line Usage

```bash
python -m numpi          # List all experiments
python -m numpi 7        # Show Experiment 7
python -m numpi "svd"    # Search by name
python -m numpi all      # Show all experiments
```
