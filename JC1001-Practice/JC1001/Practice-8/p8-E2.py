def count_words():
  with open("JC1001-Practice/JC1001/Practice-8/test1.txt","r") as f:
    content=f.read()
  words=content.split()
  return len(words)

print(count_words())