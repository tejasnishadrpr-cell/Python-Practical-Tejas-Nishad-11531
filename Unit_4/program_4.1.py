from datetime import datetime
from collections import Counter

levels = ['INFO', 'WARNING', 'ERROR']

with open("server.log", "w") as f:
    for i in range(20):
        f.write(f"{datetime.now()} {levels[i%3]} Server request processed\n")

with open("server.log", "r") as f:
    data = f.read()

words = data.split()

print("Lines:", len(data.splitlines()))
print("Words:", len(words))
print("Characters:", len(data))

for level in levels:
    print(level, data.count(level))

print("Top 5 words:", Counter(words).most_common(5))

with open("report.txt", "w") as f:
    f.write("Log Report\n")
    f.write("Lines: " + str(len(data.splitlines())))

with open("audit.txt", "a") as f:
    f.write("\nExecuted: " + str(datetime.now()))