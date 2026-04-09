def find_mean (var):
    return sum(var)/len(var)

#variables

x = [3,6,9,12,15]
y = [2,4,6,8,10]

meanx = find_mean(x)
meany = find_mean(y)

num = 0
den = 0

#action

for i in range(len(x)):
    num = num + ((x[i] - meanx) * (y[i] - meany))
    den = den + pow((x[i] -  meanx), 2)

m = num/den
print(m)

c = round(meany - m * meanx, 1)
print(c) 