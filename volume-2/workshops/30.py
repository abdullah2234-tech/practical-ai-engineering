from learner import train
from developer import develop
j = dict(name='label',request='uppercase letters only',
         input='text',output='text',
         examples=[['a7B','AB']],review=[[' x-y ','XY']],
         audit=[['321','']])
r = develop(train(), j)
print(r['state'], r.get('steps'))
