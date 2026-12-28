text = input("Request? ").strip().lower()
minutes = int(input("Minutes waiting? "))
if not text or minutes < 0:
    print("Check the request and time")
else:
    if minutes >= 60:
        status = "late"
    elif minutes >= 30:
        status = "soon"
    else:
        status = "normal"
    print("Request", text)
    print("Queue", status)
    print("Full hours", minutes // 60)
    print("Extra minutes", minutes % 60)
