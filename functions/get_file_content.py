from pathlib import Path
import config


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir = Path(working_directory).resolve()
        target_path = (working_dir / file_path).resolve()

        if not target_path.is_relative_to(working_dir):
            return (
                f'Error: Cannot read "{file_path}" '
                "as it is outside the permitted working directory"
            )

        if not target_path.is_file():
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_path, "r") as f:
            content = f.read(config.MAX_CHARS)

            if f.read(1):
                content += (
                    f'\n[...File "{file_path}" truncated at '
                    f'{config.MAX_CHARS} characters]'
                )

        return content

    except Exception as e:
        return f"Error: {e}"
        
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the contents of a file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to file relative to working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}