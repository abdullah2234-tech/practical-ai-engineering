from operations import source
try:
    source(('total','lower'))
except ValueError as exc:
    print(str(exc))
