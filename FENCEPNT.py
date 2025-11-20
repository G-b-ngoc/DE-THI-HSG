T, K = map(int, input().split())
a = []
z = []
cnt = 0
for _ in range(T):
    L, R = map(int, input().split())
    a.append([L, R])
# 
a.sort(key=lambda x: x[0])
z.append(a[0])

for i in range(1, len(a)):
    L, R = a[i]
    last_L, last_R = z[-1]

    if L <= last_R + 1:
                new_R = max(last_R, R)
                z[-1][1] = new_R
    else:
        z.append([L, R])
#
for x in range(len(z)):
    lst = z[x]
    for num in range(min(lst), max(lst)):
        if num % K == 0:
            cnt += 1
      
print(len(z), cnt)
