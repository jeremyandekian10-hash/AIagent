from pathlib import Path
import subprocess
import os


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir = Path(working_directory).resolve()
        target_path = (working_dir / file_path).resolve()

        # 1. security check
        if not target_path.is_relative_to(working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # 2. must exist + must be file
        if not target_path.is_file():
            return f'Error: "{file_path}" does not exist or is not a regular file'

        # 3. must be python file
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # 4. build command
        command = ["python", str(target_path)]

        if args:
            command.extend(args)

        # 5. run subprocess
        result = subprocess.run(
            command,
            cwd=working_dir,
            capture_output=True,
            text=True,
            timeout=30,
        )

        # 6. build output
        output = ""

        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}\n"

        if not result.stdout and not result.stderr:
            output += "No output produced"
            return output

        if result.stdout:
            output += f"STDOUT:\n{result.stdout}"

        if result.stderr:
            output += f"STDERR:\n{result.stderr}"

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs or executes a Python (.py) file with optional command-line arguments and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
    "type": "string",
    "description": "The path to the Python (.py) file to run, relative to the working directory",
},
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional command-line arguments",
                },
            },
            "required": ["file_path"],
        },
    },
}