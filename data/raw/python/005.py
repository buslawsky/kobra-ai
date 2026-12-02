def running_average(values):
    total=0
    for count,value in enumerate(values,1):
        total+=value
        yield total/count
print(list(running_average([2,4,9])))
