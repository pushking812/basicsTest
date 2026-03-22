def fu1(y):
    y=y
    def fu2(x):
            nonlocal y
            
            y+=x
            return y
    return fu2

y=fu1(0)

res = [y(x) for x in [1,2,3,4,5]]
print(res)