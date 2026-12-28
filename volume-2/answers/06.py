from contract import read, plan
o = read('briefs/studio.json')
o['jobs'][1]['needs'] = ['clean_tags']
try:
    plan(o)
except ValueError as e:
    print(type(e).__name__)
