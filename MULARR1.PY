def phan_tich_thua_so_nt(n):
    i = 2
    factors = []
    while n > 1:
        if n % i == 0:
            factors.append(i)
            n //= i
        else:
            i += 1
    return factors

N, M = map(int, input().split())
modu = (10**9 + 7)
m = phan_tich_thua_so_nt(M)
tich = 1
for x in m:
    for i in range(N):
        tich += i**x
print(tich)