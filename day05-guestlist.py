# Make a file 02_guests.py. Ram and Sita each type their guest 
# list, names separated by commas with no spaces 
# (Hari,Gita,Dev). Turn each list into a set. Print who is on both 
# lists, everyone invited, and the total. Your turn: print who 
# only Ram invited, check if "Hari" is in Ram's set, then add() 
# one guest and discard() one.

ram = input("Ram's guests: ").split(",")
sita = input("Sita's guests: ").split(",")
ram = set(ram)
sita = set(sita)
print("On both lists:", sorted(ram & sita))
print("All guests:", sorted(ram | sita))
print("Total:", len(ram | sita))

# Step 6: Only Ram invited (Difference)
print("Only Ram invited:", sorted(ram - sita))

# Step 7: Check whether Hari is in Ram's set
print("Is Hari invited by Ram?", "Hari" in ram)

# Step 8: Add a new guest
ram.add("Anil")
print("After adding Anil:", sorted(ram))

# Step 9: Remove a guest
ram.discard("Dev")
print("After removing Dev:", sorted(ram))
