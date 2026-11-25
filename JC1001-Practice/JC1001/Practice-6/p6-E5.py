userProfile = {
 "name": "JP",
 "age": "25 :)",
 "number of cats": 12,
 "city": "Bristol"
}
theKeysIwant = ["name","number of cats"]
book={i:userProfile[i] for i in theKeysIwant}
print(book)