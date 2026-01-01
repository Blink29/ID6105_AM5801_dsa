D = {'apple': 3, 'banana': 5, 'orange': 2}

def search(D, k):
    if k in D:
        return D[k]
    else:
        return None

def insert(D, x):
    k, v = x
    D[k] = v   # In Python, this adds or updates
    return D

def delete(D, x):
    if x in D:
        del D[x]
    return D


print(search(D, 'banana'))  # 5
print(search(D, 'pear'))    # None

D = {'apple': 3}
insert(D, ('banana', 5))
print(D)  # {'apple': 3, 'banana': 5}

D = {'apple': 3, 'banana': 5}
delete(D, 'banana')
print(D)  # {'apple': 3}

