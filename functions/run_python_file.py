import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        # Get the absolute path of the allowed working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Safely construct and normalize the target script path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        # Guardrail: Verify the target path lives inside the working directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            
        # Guardrail: Verify the file exists and is a regular file
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
            
        # Guardrail: Ensure it is a python extension file
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
            
        # Build the process execution command array
        command = ["python", target_file]
        if args:
            command.extend(args)
            
        # Execute the process safely inside a sandbox configuration
        result = subprocess.run(
            command,
            cwd=working_dir_abs,       # Set working directory context
            stdout=subprocess.PIPE,    # Capture standard output stream
            stderr=subprocess.PIPE,    # Capture error output stream
            text=True,                 # Automatically decode bytes to strings
            timeout=30                 # Prevent infinite running loops
        )
        
        output_parts = []
        
        # Log non-zero exit codes (crashes, test failures, syntax errors)
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
            
        # Parse outputs or fall back to an empty notification string
        if not result.stdout.strip() and not result.stderr.strip():
            output_parts.append("No output produced")
        else:
            if result.stdout:
                output_parts.append(f"STDOUT:\n{result.stdout}")
            if result.stderr:
                output_parts.append(f"STDERR:\n{result.stderr}")
                
        return "\n".join(output_parts)

    except subprocess.TimeoutExpired:
        return f"Error: executing Python file: Process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"