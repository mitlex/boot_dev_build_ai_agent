import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs #checking if target_file_path falls within abs working_dir path
        if not valid_target_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        #making sure the parent directories of our file to write to actually exist
        #if they don't exist, create them; if they exist, do nothing
        tar_file_parent_dir_path = os.path.dirname(target_file_path)
        os.makedirs(tar_file_parent_dir_path, exist_ok=True)

        #opening file and writing/overwriting contents
        with open(target_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

#write_file function schema (declaration) - this basically tells the LLM how the function should be called
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write to a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to write to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the file",
            )
        },
        required=["file_path", "content"]
    ),
)