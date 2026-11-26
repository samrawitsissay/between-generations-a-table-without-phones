
import json
from pathlib import Path
from jsonschema import Draft202012Validator

# Find the project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# File locations
STORYBOARD_FILE = PROJECT_DIR / "storyboard.json"
SCHEMA_FILE = PROJECT_DIR / "schema" / "storyboard.schema.json"


def validate_storyboard():
    # Load the storyboard
    with open(STORYBOARD_FILE, "r", encoding="utf-8") as file:
        storyboard = json.load(file)

    # Load the schema
    with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
        schema = json.load(file)

    # Check the schema itself
    Draft202012Validator.check_schema(schema)

    # Validate storyboard against schema
    validator = Draft202012Validator(schema)
    errors = sorted(
        validator.iter_errors(storyboard),
        key=lambda error: list(error.absolute_path)
    )

    if errors:
        print("STORYBOARD VALIDATION FAILED")

        for error in errors:
            location = ".".join(str(item) for item in error.absolute_path)
            print(f"- {location}: {error.message}")

        return False

    print("STORYBOARD VALIDATION SUCCESSFUL")
    print(f"Project: {storyboard['project_title']}")
    print(f"Number of shots: {len(storyboard['shots'])}")
    print(f"Planned duration: {storyboard['total_duration_seconds']} seconds")

    return True


if __name__ == "__main__":
    validate_storyboard()
