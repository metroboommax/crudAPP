Aquatic={"crab","tilapia","crayfish","whale","toad","x"}
Mammals={"whale","x","donkey","hippopotamus","lion"}
Terrestial={"toad","x","lion","cat","dog"}


UniversalSet=Aquatic|Mammals|Terrestial
U=UniversalSet
print("Universalset:", U)
print("Mammals and Aquatic:", Mammals & Aquatic)
y=Aquatic & Mammals
z=Aquatic & Terrestial
a=Mammals & Terrestial
b= Aquatic & Mammals & Terrestial
NotAquatic= U - Aquatic - y - z
print("Aquatic and Mammals:", y)
print("Aquatic and Terrestial:", z)
print("Mammals and Terrestial:", a)
print("Aquatic and Mammals and Terrestial:", b)
print("Not Aquatic:", NotAquatic)
# print("NotAquatic or Terrestial:", NotAquatic or Terrestial)
print(U-U)