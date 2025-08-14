import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_files import schema_write_files
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function


def main():



    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    
    client = genai.Client(api_key=api_key)
    
    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)
    
    if not args:
        print("AI Code Assistant")
        print('\nUsage: python3 main.py "your prompt here" [--verbose]')
        print('Example: python3 main.py "How do I build a calculator app?')
        sys.exit(1)
 
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_files,
            schema_run_python_file,
        ]
    )

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

    You are called in a loop, so you'll be able to execute more and more function calls with each message, so just take the next step in your overall plan.

Most of your plans should start by scanning the working directory (`.`) for relevant files and directories. Don't ask me where the code is, go look for it with your list tool.

Execute code (both the tests and the application itself, the tests alone aren't enough) when you're done making modifications to ensure that everything works as expected.

    """  
    
    user_prompt = " ".join(args)
    
    if verbose:
        print(f"User prompt: {user_prompt}\n")
    
    messages = [
            types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    for i in range(20):
        try:

            content = client.models.generate_content(
                    model="gemini-2.0-flash-001",
                    contents=messages,
                    config=types.GenerateContentConfig(
                        tools=[available_functions],
                        system_instruction=system_prompt,
                        ),
            )

            if content.candidates:
                for candidate in content.candidates:
                    messages.append(candidate.content)

            
            if verbose: 
                print(f"Prompt tokens: {content.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {content.usage_metadata.candidates_token_count}")

            if not content.function_calls:
                print(content.text)
                return content.text
            function_responses = []
            for function_call_part in content.function_calls:
                function_results = call_function(function_call_part, verbose)
                if function_results.parts[0].function_response.response:
                    if verbose:
                        print(f"-> {function_results.parts[0].function_response.response}")
                else:
                    raise Exception("Error: getting function call results")
                function_responses.append(function_results.parts[0])
                messages.append(types.Content(role="user", parts=function_responses))
        except Exception as e:
            print(f"Error in generate_content: {e}")
        if i >= 20:
            return
        i += 1

if __name__ == "__main__":
    main()
