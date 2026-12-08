def rc(c):
    m=min(c)
    M=max(c)
    p = sum(c)/len(c)
    return m,M,p
minima,maxima,media=rc([80,90,100])
print(maxima,minima,media)
