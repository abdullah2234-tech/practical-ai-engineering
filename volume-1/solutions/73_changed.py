def ready(version, tested, passed, approved):
    return version == tested and passed and approved

print(ready(2, 1, True, True))
print(ready(2, 2, True, False))
print(ready(2, 2, True, False))
