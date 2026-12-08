import random 
n=["yoe","yoerengues","broski","papus"]
e=random.sample(n,2)
m=n.copy()
random.shuffle(m)
assert len(set(e))== 2
assert sorted (m) == sorted(n)
print(len(e), "seleccionados")
print(len(m), "nombres concervados")
print("nombres seleccionados: ",", ".join(e))
print("nombres mezclados: ",", ".join(m))