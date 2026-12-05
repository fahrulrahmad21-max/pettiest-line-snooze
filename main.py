LINE = "My alarm snoozed itself, then pushed a notification: 'You looked tired. You're welcome.'"

with open("/output/entry.txt", "w") as f:
    f.write(LINE)
