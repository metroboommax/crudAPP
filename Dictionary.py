#dictionary is unordered but mutable
#key value pair
person={
    "firstName":"ola",
    "lastName":"Ibrahim",
    "address":"23 adebayo road",
    "age":30,
    "color":"dark",
}

print(person)
print(person["firstName"], person["age"])
for p in person.items():
    print(p)
print(person.values())
print(person.keys())
person["qualification"]="BSC"
print(person)
person["firstName"]="clifford"
person["color"]="dark,brown,yellow,fair"
person["firstName"]=""
print(person)
print("age"in person)

# dictionary in dictionary(nested dictionary)

xyz={
    "managerHR":{
        "name":"Ralph Enang",
        "occupation":"Statitics"
    },
    "managerIT":{
        "name":"Cliford Akpobome",
        "occupation":"Accountancy"
    },
    "managerSALES":{
        "name":"Ibrahim Ola",
        "occupation":"Marketer"
    }
}

print(xyz)
print(xyz["managerHR"]["name"],xyz["managerSALES"]["name"])
for p in xyz.items():
    print(p) 