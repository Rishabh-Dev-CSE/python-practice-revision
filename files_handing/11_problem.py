with open('text.html', 'r') as f:
        content = f.read(90)
        print(f.tell())
        f.seek(0)
        print(f.tell())
        
                

