#Program is count lines ,word and charecters

def fileChecking(file_name):
    try:
        with open(file_name, "r") as f:
            content = f.read()
            words = len(content.split())
            f.seek(0) #move pointer back to start 
            lines = len(f.readlines())

            print(f"Charectors: {len(content)}")
            print(f'line : {lines}')
            print(f'words : {words}')

    except FileNotFoundError:
        print(f"Given file not found! ({file_name})")
    
fileChecking('08_problem.py')