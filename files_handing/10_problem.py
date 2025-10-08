# Write a program that replaces all occurrences of a given word in a file with another word
def replaceWords(word , replace_to):
    with open('text.html', 'r') as f:
        content = f.read()
        if word in content:
            content = content.replace(word , replace_to)
            with open('text.html', 'w') as f:
                f.write(content)
                print("replased world")
        else:
            print('No word found in file ')

replaceWords("bad", "good")
    