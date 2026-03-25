import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs #checking if target_dir falls within abs working_dir path
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        #getting list of items in directory
        dir_items = os.listdir(target_dir)
        dir_items_for_print = []
        for item in dir_items:
            item_path = os.path.join(target_dir, item)
            file_size = os.path.getsize(item_path)
            is_file = os.path.isfile(item_path)
            is_dir = os.path.isdir(item_path)
            if not is_file and not is_dir:
                return f'Error: directory item is neither a file or directory'
            dir_items_for_print.append(f'- {item}: file_size={file_size} bytes, is_dir={is_dir}')
        return "\n".join(dir_items_for_print)
    except Exception as e:
        return f'Error: {e}'

#get_files_info function schema (declaration) - this basically tells the LLM how the function should be called
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)