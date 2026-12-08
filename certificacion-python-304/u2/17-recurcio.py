#carlos yair bartolo rivera
def ao(n,o):
    r=[]
    for nu in n:
        r.append(o(nu))
    return r
def cu(nu):
    return nu ** 2
print(ao([2,3,4], cu))