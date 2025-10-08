#How do you check file id exist or not after opnning

def checkFileExist(file_name):
    print("Checking file is exist...")
    try:
        with open(file_name) as f:
            content = f.read()
            print(f"file content is : \n {content}")
            print(f"file name is {f.name} is exist")

    except FileNotFoundError:
        print(f"Given file not found! ({file_name})")

name = input("Enter file name: ")
checkFileExist(name)