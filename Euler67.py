from time import perf_counter

# same as problem 18, just different input

data = []
with open('0067_triangle.txt') as f:
  d = f.readline()
  while d:
    data.append([int(_) for _ in d.strip().split()])
    d = f.readline()

start = perf_counter()

for i in range(len(data)-2,-1,-1):
  for j in range(len(data[i])):
    data[i][j] += max(data[i+1][j],data[i+1][j+1])
    
end = perf_counter()
print(data[0][0])
print(end - start,'sec')

