import importlib

REAGENTS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def load(name: str) -> object | None:
    try:
        return importlib.import_module(name)
    except ImportError:
        return None


def show_pip_vs_poetry() -> None:
    print("\npip vs Poetry:")
    print("  requirements.txt declares what to install;"
          " pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints, and Poetry pins")
    print("  the resolved versions in poetry.lock so every install"
          " is identical.")


def main() -> None:
    print("REAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")
    missing: list[str] = []
    for name, purpose in REAGENTS.items():
        module = load(name)
        if module is None:
            print(f"[MISSING] {name} - not installed")
            missing.append(name)
        else:
            version = getattr(module, "__version__", "unknown")
            print(f"[OK] {name} ({version}) - {purpose}")
    show_pip_vs_poetry()
    if missing:
        print(f"\nMissing reagents: {', '.join(missing)}")
        print("Install with pip:    pip install -r ex0/requirements.txt")
        print("Install with Poetry: poetry install")
    else:
        print("\nAll reagents present and accounted for.")


if __name__ == "__main__":
    main()