import os


def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)

    if not os.path.isdir(full_path):
        return f'Error: "{full_path}" is not a directory'

    abs_working = os.path.abspath(working_directory)
    abs_full = os.path.abspath(full_path)
    if not abs_full.startswith(abs_working):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    retVal = []
    try:
        for entry in os.listdir(full_path):
            entry_path = os.path.join(full_path, entry)
            retVal.append(
                f'- {entry}: file_size: {os.path.getsize(entry_path)}, is_dir={os.path.isdir(entry_path)}'
            )
    except Exception as e:
        return f'Error: {e}'

    return '\n'.join(retVal)

def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)

    abs_working = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(full_path)
    if not abs_file_path.startswith(abs_working):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: \"{file_path}\"'
    MAX_CHARS = 10000
    with open(full_path) as f:
        return f.read(MAX_CHARS)
