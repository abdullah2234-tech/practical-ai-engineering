from contract import read
order = read('briefs/counter.json')
job = order['jobs'][0]
print(order['project'], job['request'])
