import os
from google.genai import types

def write_files(working_directory, file_path, content):
    relative_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(relative_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    file_directory = os.path.dirname(relative_path)
    if not os.path.exists(file_directory):
        try:
            os.makedirs(file_directory)
        except Exception as e:
            return f"Error: creating directory: {e}"
    if os.path.exists(os.path.abspath(relative_path)) and os.path.isdir(os.path.abspath(relative_path)):
        return f'Error: "{file_path}" is a directory, not a file'
    try:
        with open(relative_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" {len(content)} characters written'

    except Exception as e:
        return f'Error: Cound not open "{file_path}" to write: {e}'
 

schema_write_files = types.FunctionDeclaration(
    name="write_files",
    description="Writes to a file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to write to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written into the file"
                )
        },
    ),
)
