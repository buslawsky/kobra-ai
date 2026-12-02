def median(values):
    ordered=sorted(values)
    if not ordered: raise ValueError("median needs values")
    mid=len(ordered)//2
    return ordered[mid] if len(ordered)%2 else (ordered[mid-1]+ordered[mid])/2
