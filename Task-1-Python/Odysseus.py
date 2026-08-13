 # Odysseus and the Prophecy of Ithaca

target = "ITHACA"

# Take input from the user
letters = input("Enter the sequence of letters: ").upper()

# Count the letters required to form ITHACA
required = {}

for letter in target:
    required[letter] = required.get(letter, 0) + 1

# Count the letters collected so far
collected = {}

answer = -1

# Check the letters one by one
for i in range(len(letters)):

    letter = letters[i]

    collected[letter] = collected.get(letter, 0) + 1

    # Check whether all required letters are available
    possible = True

    for letter in required:

        if collected.get(letter, 0) < required[letter]:
            possible = False
            break

    # If ITHACA can be formed, this is the earliest step
    if possible:
        answer = i + 1
        break

print("Earliest valid step:", answer)