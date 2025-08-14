import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    relative_path = os.path.join(working_directory, directory)
    full_path = os.path.abspath(relative_path)
    
    if not os.path.isdir(relative_path):
        return(f'Error: "{directory}" is not a directory')

    if not full_path.startswith(os.path.abspath(working_directory)) or not os.path.isdir(full_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    path_contents = os.listdir(full_path)
    if len(path_contents) == 0:
        return f'Error: "{directory}" is empty'

    output_string = ""

    output_string += f'Result for "{directory}" directory:'
    for item in path_contents:
        temp_path = os.path.join(full_path, item)
        output_string += f"\n - {item}: file_size={os.path.getsize(temp_path)} bytes, is_dir={os.path.isdir(temp_path)}"

    return output_string

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

