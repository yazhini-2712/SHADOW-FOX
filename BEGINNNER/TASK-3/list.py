justice_league = [
    "Superman",
    "Batman",
    "Wonder Woman",
    "Flash",
    "Aquaman",
    "Green Lantern"
]

# 1. Calculate the number of members
print("Number of members:", len(justice_league))
print(justice_league)

# 2. Add Batgirl and Nightwing
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("After adding new members:", justice_league,"\n")

# 3. Move Wonder Woman to the beginning
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("After moving Wonder Woman:", justice_league,"\n")
# 4. Move Green Lantern between Aquaman and Flash
justice_league.remove("Green Lantern")
index = justice_league.index("Aquaman")
justice_league.insert(index + 1, "Green Lantern")
print("After moving Green Lantern:", justice_league,"\n")

# 5. Replace the list with a new team
justice_league = [
    "Cyborg",
    "Shazam",
    "Hawkgirl",
    "Martian Manhunter",
    "Green Arrow"
]
print("New Justice League:", justice_league,"\n")

# 6. Sort the list alphabetically
justice_league.sort()
print("Alphabetically sorted:", justice_league,"\n")

# New leader
print("New leader:", justice_league[0])
