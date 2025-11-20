m, n = map(int, input().split())
k = min(m, n)
sum = 0
if k % 2 == 1:
    sum = k * (k - 1)
else:
    sum = m * n - k
print(sum)