from developer import develop
from learner import train
j = dict(name='kinds',request='count unique entries',
         input='numbers',output='number',
         examples=[[[7,7,3],2]], review=[[[],0]],
         audit=[[[5,5,5],1]])
r = develop(train(), j)
print(r['state'], r.get('steps'))
