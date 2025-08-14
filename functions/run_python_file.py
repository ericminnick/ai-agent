import os
from google.genai import types
import subprocess


def run_python_file(working_directory, file_path, args=[]):

    relative_path = os.path.join(working_directory, file_path)

    if not os.path.abspath(relative_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(relative_path):
        return f'Error: File "{file_path}" not found.'
    if file_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(["python3", relative_path, *args], timeout=30, capture_output=True)

        if completed_process.returncode != 0:
            return f'Process exited with code {completed_process.returncode}'
    except Exception as e:
        return f'Error: executing Python file: {e}'

    stdout = completed_process.stdout
    stderr = completed_process.stderr

    if stdout == "":
        return "No output produced"

    return f'STDOUT:\n{stdout}\n\nSTDERR:\n{stderr}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to run a python file from, relative to the working directory. If not provided, looks for files in the working directory itself.",
            ),
        },
    ),
)
