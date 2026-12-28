from developer import develop
from learner import train
j = dict(name='even_sum',request='sum even numbers',
         input='numbers',output='number',
         examples=[[[1,2,4],6]],review=[[[3,5],0]],
         audit=[[[2,2,1],4]])
r = develop(train(), j)
print(r['state'], r.get('steps'))
