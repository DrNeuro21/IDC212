maths = [78, 65, 89, 90, 56]
physics = [88, 72, 95, 85, 66]
chemistry = [92, 70, 86, 80, 60]
names = ["Arun", "Meena", "Kiran", "Divya", "Rahul"]

students={}

for i in range(len(names)):
    students[names[i]] = {
        "Maths" : maths[i],
        "Physics": physics[i],
        "Chemistry": chemistry[i]

    }

print(students)    