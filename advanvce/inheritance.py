class Electronics :
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def cost(self):
        price = 50000
        print(self.name + " is very expensive " + str(price))

class Radio(Electronics):
    def __init__ (self, color, brand, name):
        super(). __init__(name, color)

    def sound(self):
        print(self.name + " and " + self.color + " gives a loud sound ")
r=Radio("black","Panasonic", "Mr. Raph and sons radio ")
r.cost()
r.sound()
e=Electronics("Hp", "black")
e.cost()

#using class concept what is the probability that a coin is tossed once and a head appears

# ...existing code...
import random
class Coin :
    def toss(self):
        return random.choice(["Head", "Tail"])
def calc_probability(trial):
        heads_count = 0
        c = Coin()

        for _ in range(trial):
            if c.toss() == "Head":
                heads_count += 1

        return heads_count / trial
def average_probability(trials, runs):
    total_probability = 0
    for _ in range(runs):
        total_probability += calc_probability(trials)
    return total_probability / runs

trial = 1000
runs = 100 #number of times to run the simulation
average_prob = average_probability(trial, runs)
print(average_prob)

# import random

# class Coin:
#     def __init__(self, faces=("Heads", "Tails")):
#         self.faces = tuple(faces)

#     def toss(self):
#         return random.choice(self.faces)

#     def probability_of(self, face):
#         # analytical probability for a fair coin
#         return self.faces.count(face) / len(self.faces)

# # Example usage
# coin = Coin()
# print("Single toss result:", coin.toss())
# print("Analytical P(Heads):", coin.probability_of("Heads"))

# # Quick simulation to confirm
# def simulate(num_tosses=10000, face="Heads"):
#     c = Coin()
#     hits = sum(1 for _ in range(num_tosses) if c.toss() == face)
#     return hits / num_tosses

# print("Simulated P(Heads) ≈", simulate(10000))
# # ...existing code...
