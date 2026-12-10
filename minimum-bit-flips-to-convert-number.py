star = 10 
goal = 7
count = 0
ans = star^goal
for i in range(0,32):
    if ans&(1<<i) != 0:
        count += 1
print(count)