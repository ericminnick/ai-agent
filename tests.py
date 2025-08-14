from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_files import write_files

test_cases = [('directory', "."),
              ('directory', "pkg"),
              ]

for test_case in test_cases:
    print(get_files_info(*test_case))
