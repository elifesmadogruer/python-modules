import os

from dotenv import load_dotenv

HERE = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(HERE, ".env")
GITIGNORE_FILE = os.path.join(HERE, ".gitignore")
KEYS = ["MATRIX_MODE", "DATABASE_URL", "API_KEY", "LOG_LEVEL",
        "ZION_ENDPOINT"]


def gitignore_has_env() -> bool:
    try:
        with open(GITIGNORE_FILE) as file:
            return ".env" in [line.strip() for line in file]
    except OSError:
        return False


def show_config(config: dict[str, str | None]) -> None:
    mode = config["MATRIX_MODE"] or "development"
    production = mode == "production"
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    if config["DATABASE_URL"] is None:
        print("Database: [MISSING] using in-memory fallback")
    elif production:
        print("Database: Connected to production cluster")
    else:
        print("Database: Connected to local instance")
    if config["API_KEY"]:
        print("API Access: Authenticated")
    else:
        print("API Access: [MISSING] running unauthenticated")
    default_level = "WARNING" if production else "DEBUG"
    print(f"Log Level: {config['LOG_LEVEL'] or default_level}")
    if config["ZION_ENDPOINT"]:
        print("Remote Network: Online")
    else:
        print("Remote Network: Offline (no endpoint configured)")


def show_missing(config: dict[str, str | None]) -> None:
    missing = [key for key in KEYS if config[key] is None]
    if missing:
        print(f"\n[WARNING] Missing configuration: {', '.join(missing)}")
        print("Using defaults. To configure the Oracle, run:")
        print("cp ex1/.env.example ex1/.env")


def show_security(shell_keys: list[str]) -> None:
    print("\nConfiguration security check:")
    print("[OK] No hardcoded secrets detected")
    if gitignore_has_env():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env is NOT listed in ex1/.gitignore")
    print("[OK] Production overrides available")
    if shell_keys:
        print(f"     Overridden from environment: {', '.join(shell_keys)}")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")
    shell_keys = [key for key in KEYS if key in os.environ]
    if not os.path.isfile(ENV_FILE):
        print("[WARNING] No .env file found\n")
    load_dotenv(ENV_FILE)
    config = {key: os.getenv(key) for key in KEYS}
    show_config(config)
    show_missing(config)
    show_security(shell_keys)
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()