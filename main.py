import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse #for user command line input
from prompts import system_prompt
from call_function import available_functions, call_function

def main():

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("Missing Gemini API Key")

    #define parser for user input in CLI using argparse module
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt") #single positional arg of type string, help=descr of what arg does
    parser.add_argument("--verbose", action="store_true", help="Enable verbose response") #optional arg (--), store_true parses arg as Boolean True if flag is set, otherwise False
    args = parser.parse_args() #run parser, extracted data placed in argparse.Namespace object
    #now we can access the args.user_prompt argument data

    #creating a new instance of a Gemini client/agent
    client = genai.Client(api_key=api_key)

    #setting up message memory so the agent can have conversation context for multiple prompts
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        #generating a response from the Gemini client
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages, 
            config=types.GenerateContentConfig(
                tools=[available_functions], 
                system_instruction=system_prompt)
        )

        #adding response candidates to conversation history (messages) so the model can see them on future iterations
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        #get token usage counts
        if response.usage_metadata == None:
            raise RuntimeError("No usage metadata - likely failed API request")
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count

        #console outputs
        if args.verbose: #if --verbose flag is set then we print this content
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {response_tokens}")

        if not response.function_calls:
            print(response.text)
            break

        function_call_results = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)
            if (
                    not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                    or not function_call_result.parts[0].function_response.response
                ):
                    raise Exception(f"Empty function response for {function_call.name}")
            function_call_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=function_call_results))
    
    else: #only runs if loop is not broken out of (i.e. model doesn't generate a response in 20 iterations)
        print("Max iterations reached")
        sys.exit(1)

if __name__ == "__main__":
    main()
