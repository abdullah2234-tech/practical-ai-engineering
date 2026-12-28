minutes = 60
if minutes >= 60:
    queue = "late"
elif minutes >= 30:
    queue = "soon"
else:
    queue = "normal"
print(queue)
