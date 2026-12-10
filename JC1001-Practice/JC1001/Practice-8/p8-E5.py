def add_content():
    with open("JC1001-Practice/JC1001/Practice-8/test2.txt","r") as f1:
        new=f1.read()
    
    with open("JC1001-Practice/JC1001/abdn/test1.txt","a+") as f2:
        f2.write("\n")
        f2.write(new)
        f2.seek(0)
        print(f2.read())

add_content()