from contract import read, validate
o = read('briefs/counter.json')
o['jobs'][0]['review'][0][1] = 'seven'
try:
    validate(o)
except ValueError as e:
    print(e)
