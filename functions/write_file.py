import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        # Get the absolute path of the allowed working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Safely construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        # Guardrail: Verify the target path lives inside the working directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
            
        # Guardrail: Verify the target isn't an existing directory name
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
            
        # Extract the directory portion of the path to build parent folders if missing
        parent_dir = os.path.dirname(target_file)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
            
        # Write/overwrite content to the file
        with open(target_file, "w", encoding="utf-8") as f:
            f.write(content)
            
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"