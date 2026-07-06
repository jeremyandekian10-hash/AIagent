from pathlib import Path
import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir = Path(working_directory).resolve()
        target_path = (working_dir / file_path).resolve()

        # 1. prevent escaping working directory
        if not target_path.is_relative_to(working_dir):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # 2. prevent writing to a directory
        if target_path.exists() and target_path.is_dir():
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # 3. ensure parent folders exist
        os.makedirs(target_path.parent, exist_ok=True)

        # 4. write file (overwrite mode)
        with open(target_path, "w") as f:
            f.write(content)

        # 5. success message
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Creates or overwrites a file with content",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to file to write",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write into file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}
