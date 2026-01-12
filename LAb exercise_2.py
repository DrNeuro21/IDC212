temps = [32 , 34 , 31 , 29 , 33 , 30 , 35]

print(sorted(temps))

print("Average :", sum(temps)/len(temps))

print("Maximum temps :", max(temps))

print("Minimum temps :", min(temps))

temps[2] = 19
print("After correction :", sorted(temps))

print("Average :", sum(temps)/len(temps))

print("Maximum temps :", max(temps))

print("Minimum temps :", min(temps))
