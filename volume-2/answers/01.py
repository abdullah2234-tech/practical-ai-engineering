from contract import read
order = read('briefs/studio.json')
print(len(order['jobs']))
print(order['jobs'][0]['name'])
