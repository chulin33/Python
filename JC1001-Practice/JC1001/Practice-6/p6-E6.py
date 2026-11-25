userProfile = {
 "name": "JP",
 "age": "25 :)",
 "number of cats": 12,
 "city": "Bristol"
}
theKeysIwantToRemove = ["age","city"]
userProfile={k:v for (k,v) in userProfile.items() if k not in theKeysIwantToRemove}
print(userProfile)