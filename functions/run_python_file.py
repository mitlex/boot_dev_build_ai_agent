import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        #checks/ensuring agent can only run files in the working_directory
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs #checking if target_file_path falls within abs working_dir path
        if not valid_target_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        #building the command to run
        absolute_file_path = target_file_path
        command = ["python", absolute_file_path]
        if args != None:
            command.extend(args)

        #running the command
        result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

        #build and return an output string based on CompletedProcess object captured in result above
        output_string = ""
        if result.returncode != 0:
            output_string += f"Process exited with code {result.returncode}"
        if result.stdout == "" and result.stderr == "":
            output_string += "No output produced"
        if result.stdout != "": #there is output...
            output_string += f"STDOUT: {result.stdout}"
        if result.stderr != "": #there is error
            output_string += f"STDERR: {result.stderr}"
        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
#run_python_file function schema (declaration) - this basically tells the LLM how the function should be called
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to python file to execute, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to be passed to the function (optional)",
                items=types.Schema(type=types.Type.STRING)
            )
        },
        required=["file_path"]
    ),
)