#Part 1
names = ["Aarav","Priya","Dev","Meera","Kabir"]
scores = [90,    75,     88,    62,     95]

n = len(scores)
print("Player's Score Tracker , n = ",n, "players")
for i in range(n):
    print( i + 1, ".", names[i], ":", scores[i], sep = "")
print()


# Part 2
steps = 2
print("Scores at index 0 :", scores[0], "steps = ",steps, "Theta(1) tight bound.")
print()

#Part 3
target = "Aarav"
steps = 0
for name in names:
    steps += 1
    if name == target:
        break

print("Search for ",target, ",Steps =",steps, "Omega(1) - The best case lower bound.")

target = "Kabir"
steps = 0
for name in names:
    steps += 1
    if name == target:
        break

print("Search for ",target, ",Steps =" ,steps, "O(n)=", n," -The worst case upper bound.")
print()

#Part 4
steps = 0
target_sum = 150
print("Pairs with total scores = ", target_sum, ":")
for i in range(n):
    for j in range(i + 1, n):
        steps += 1
        if scores[i] + scores[j] == target_sum:
            print(" ", names[i] ,"+", names[j], "=", scores[i] ,"+", scores[j])
print("Total comparisons : ",steps, "O(n^2) drops constants - keep n^2")
print()

#Part 5
print("=====Asymptotic Summary=====")
print("Theta(1) : Index access - always 1 step, tight bound")
print("Omega(1) : best case - found in 1 step, lower bound")
print("O(n) : worst case - found after n = ",n,"steps,  upper bound")
print("O(n^2) : pair check - n*(n-1)/2 =", n*(n-1)//2 ,"comparisons.")
print()
print("Drop constants. Keep the dominant term. This is the ASYMPTOTIC ANALYSIS!")
