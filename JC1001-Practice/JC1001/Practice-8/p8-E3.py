from collections import Counter
def count_Aberdeen():
  with open("JC1001-Practice/JC1001/Practice-8/test1.txt","r") as f:
    content=f.read()
    words=content.replace(","," ").replace("."," ").split()
    return Counter(words)["Aberdeen"]

print(count_Aberdeen())