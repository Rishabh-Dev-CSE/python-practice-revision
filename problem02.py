# replace the Rishabh with vinay

word = "Rishabh"

with open("retext.txt", 'r') as f:
    content  =  f.read()

    content = content.replace(word, "######")

    with open("retext.txt", "w") as f:
        f.write(content)

