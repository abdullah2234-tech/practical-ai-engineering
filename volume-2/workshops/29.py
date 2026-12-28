from operations import simulate
for steps in [('spaces','upper'),('trim','upper')]:
    print(repr(simulate(steps,'  a  b  ')))
