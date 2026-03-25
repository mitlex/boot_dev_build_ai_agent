import os
from config import FILE_CHAR_LIMIT
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs #checking if target_file_path falls within abs working_dir path
        if not valid_target_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        #reading file and returning contents as string
        with open(target_file_path, "r") as f:
            content = f.read(FILE_CHAR_LIMIT)
            if f.read(1): #file objects keep an internal cursor, so this effectively reads FILE_CHAR_LIMIT + 1
                content += f'[...File "{file_path}" truncated at {FILE_CHAR_LIMIT} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"

#get_file_content function schema (declaration) - this basically tells the LLM how the function should be called
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads a file in a specified directory relative to the working directory, providing the content of the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to read content from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"]
    ),
)