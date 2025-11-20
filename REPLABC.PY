def solve_replabc(s, n):
        total_operations = 0
        count = 0
        i = 0
        
        while i < n:
            char = s[i]
            
            if char == 'A':
                count += 1
                i += 1
            elif i + 1 < n and s[i:i+2] == 'BC':
                total_operations += count
                i += 2
            else:
                count = 0
                i += 1
        return total_operations

s = input()
n = len(s)
print(solve_replabc(s, n))