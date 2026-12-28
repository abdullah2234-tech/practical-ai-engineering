from contract import read, validate
o = read('briefs/counter.json')
j = o['jobs'][0]
j['audit'].append(j['examples'][0])
try:
    validate(o)
except ValueError as e:
    print(e)
