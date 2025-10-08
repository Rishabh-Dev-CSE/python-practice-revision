# How can you read a file in chunks (e.g., 1024 bytes at a time) instead of all at once?

def fileChecking(file_name, chunk_file = 100):
    try:
        with open(file_name, "r") as f:
            while True:
                data = f.read(chunk_file)
                if not data:
                    break
                print(data)

    except FileNotFoundError:
        print(f"Given file not found! ({file_name})")
fileChecking('08_problem.py')