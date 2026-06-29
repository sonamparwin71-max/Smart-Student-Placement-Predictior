import pandas as pd
import random

data = []

for i in range(1000):

    cgpa = round(random.uniform(5.0, 10.0), 2)
    aptitude = random.randint(40, 100)
    communication = random.randint(1, 10)
    projects = random.randint(0, 6)
    internships = random.randint(0, 3)
    coding = random.randint(1, 10)

    if (cgpa >= 7.5 and aptitude >= 70 and coding >= 7):
        placement = 1
    else:
        placement = 0

    data.append([
        cgpa,
        aptitude,
        communication,
        projects,
        internships,
        coding,
        placement
    ])

df = pd.DataFrame(data, columns=[
    "CGPA",
    "AptitudeScore",
    "CommunicationSkills",
    "ProjectsCompleted",
    "Internships",
    "CodingSkills",
    "PlacementStatus"
])

df.to_csv("dataset/student_placement.csv", index=False)

print("Dataset created successfully!")