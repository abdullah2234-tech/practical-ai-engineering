policies = {"P1": "backup first", "P2": "review work"}
for q in ["backup", "invoice"]:
    ids = [k for k, v in policies.items() if q in v.split()]
    print(ids)
