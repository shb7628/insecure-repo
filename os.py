import subprocess
import shlex # For robust input splitting and quoting

def get_directory_listing_secure(directory):
    """
    Securely lists the contents of a directory by avoiding shell=True.
    """
    print(f"Listing contents of {directory}...")
    try:
        # Secure: Pass the command and arguments as a list.
        # This prevents the shell from interpreting the user input.
        subprocess.run(["ls", "-l", directory], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
    except FileNotFoundError:
        print("Command not found. Make sure 'ls' is in your PATH.")

if __name__ == "__main__":
    # If needing to split input into arguments, use shlex.
    # user_input = input("Enter directory and options (e.g., '. -a'): ")
    # args = shlex.split(f"ls -l {user_input}")
    # subprocess.run(args)

    # For a simple directory argument:
    user_input = input("Enter a directory to list (e.g., '.'): ")
    get_directory_listing_secure(user_input)
