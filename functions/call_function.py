from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_files import write_files


def call_function(function_call_part, verbose=False):

    working_directory = "./calculator"

    functions = {
            "get_file_content": get_file_content,
            "get_files_info": get_files_info,
            "write_files": write_files,
            "run_python_file": run_python_file,
            }

    function_name = function_call_part.name
    modded_args = function_call_part.args.copy()
    modded_args['working_directory'] = working_directory

    if verbose:
        print(f"Calling function: {function_name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_name}")

    if function_name in functions:
        function_result = functions[function_name](**modded_args)
        return types.Content(
           role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
    else:
        return types.Content(
           role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
