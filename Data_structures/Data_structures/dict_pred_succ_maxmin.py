def predecessor(D, k):
    keys = sorted(D.keys())
    pred = None
    for key in keys:
        if key < k:
            pred = key
        else:
            break
    return pred

def successor(D, k):
    keys = sorted(D.keys())
    for key in keys:
        if key > k:
            return key
    return None

def maximum(D):
    if not D:
        return None
    key = max(D.keys())
    return key

def minimum(D):
    if not D:
        return None
    key = min(D.keys())
    return key


D = {10: 'a', 20: 'b', 30: 'c', 40: 'd'}
print(predecessor(D, 30))  # 20
print(predecessor(D, 10))  # None

print(successor(D, 30))  # 40
print(successor(D, 40))  # None

print(maximum(D))  # 40
print(minimum(D))  # 10

