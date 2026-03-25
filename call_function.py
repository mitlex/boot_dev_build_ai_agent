from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

#building a list of available functions to provide to the LLM by using our function schemas (/declarations)

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file],
)

#handle function calls and return result
#function_call will be a types.FunctionCall object. It has (importantly): name (of function to call, string), args (dict)
def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    print(f" - Calling function: {function_call.name}")

    #determining which function to call (if any), this dict just makes this more ergonomic to check the functions (see below***)
    function_map = {
        "get_files_info" : get_files_info,
        "get_file_content": get_file_content,
        "run_python_file" : run_python_file,
        "write_file" : write_file
    }
    function_name = function_call.name or "" #function_call.name can return None, this guarantees that we return "" if it is None
    if function_name not in function_map: #***above
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    else: #function_name is in our dict of functions
        #create shallow copy of args using dict() constructor, we need to do this to ensure the working_dir is set properly
        args = dict(function_call.args) if function_call.args else {} #if function_call.args is None, we still get an empty dict
        args["working_directory"] = "./calculator"

    #calling the function!
    function_result = function_map[function_name](**args) #this will be a string since all our functions return strings

    #returning a types.Content object with a from_function_response part that describes the result of the function call
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result}, #from_func_response requires response to be a dict, hence this format
            )
        ],
    )
    
