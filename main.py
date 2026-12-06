import math, json, glob
for row in glob.glob('/input/*'):
 queue = [0]
 rows = []
 for line, *b, v, w, c, i, value in map(dict.values, json.load(open(row))['games']):
  value = [math.log(value) for value in value if value]
  n = len(value)
  if value and all(value[i]-value[i-1]<1 for i in range(1, n)):
   b = sum((2*i-n+1)*value for i, value in enumerate(value))
   if v<25e3: rows.append((math.log((1e5-v)**2/min(20, c)/(4+740*w/v))-2*sum(value)/n-b*(n+30)/(n**3/6+20), line))
   else: queue.append(b)
 n = sorted(queue)[len(queue)//2]
 json.dump([line for i, (b, line) in enumerate(sorted(rows)[:(n>-8)*10]) if not i or n>8*b], open('/output'+row[6:-2]+'out', 'w'))