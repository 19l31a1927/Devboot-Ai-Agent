from collections.abc import Callable
from google.genai import types

# --- 1. Import Your Actual Functional Implementations ---
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file

function_map: dict[str, Callable[..., str]] = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}

# --- 2. Abstract Executor Layer ---
def call_function(
    function_call: types.FunctionCall, verbose: bool = False
) -> types.Content:
    """Executes local code blocks and formats them into Google GenAI SDK structures."""
    function_name = function_call.name or ""

    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_name}")

    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"

    # Execute your real core workspace script
    target_function = function_map[function_name]
    function_result = target_function(**args)

    # Return structure matching assignment assertions
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )

# --- 3. Local JSON-Schema Tool Definitions for Ollama ---
available_functions = [
    {
        "type": "function",
        "function": {
            "name": "get_files_info",
            "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {
                        "type": "string",
                        "description": "Directory path to list files from, relative to the working directory. Always use '.' for the root directory.",
                    }
                },
                "required": ["directory"],  # <-- Force it to be explicitly required!
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_file_content",
            "description": "Reads and returns the text content of a specified file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "The path to the file to read."}
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_python_file",
            "description": "Executes a Python script file with optional script arguments and returns its output.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "The path to the Python file to execute."},
                    "args": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional list of string arguments to pass to script command line.",
                    },
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Writes text content to a specified file, creating or overwriting it.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "The path to the file to write."},
                    "content": {"type": "string", "description": "The text content to write."},
                },
                "required": ["file_path", "content"],
            },
        },
    },
]