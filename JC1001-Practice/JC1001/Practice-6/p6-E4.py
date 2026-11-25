userProfile = {
 "name": "JP",
 "age": "25 :)",
 "number of cats": 12,
 "city": "Bristol"
}
theKeysIwantToRemove = ["age","city"]
for i in theKeysIwantToRemove:
  del userProfile[i]
print(userProfile)