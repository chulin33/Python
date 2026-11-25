userProfile = {"name": "JP","age": "25","number of cats": 12,"city": "Bristol"}
theKeysIwant = ["name","number of cats"]
book={}
for i in theKeysIwant:
  book[i]=userProfile[i]
print(book)