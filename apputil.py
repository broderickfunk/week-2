import numpy as np


# update/add code below ...

def ways(n):
    t = n // 5 + 1
    return t
ways(20)

names = np.array(['Hannah', 'Astrid', 'Abdul', 'Mauve', 'Jung'])
scores = np.array([99, 71, 85, 62, 91])
def lowest_score(names,scores):
    low = np.argmin(scores),
    return names[low]
print(lowest_score(names, scores)) 

names = np.array(['Hannah', 'Astrid', 'Abdul', 'Mauve', 'Jung'])
scores = np.array([99, 71, 85, 62, 91])
def sort_names(names,scores):
    sorting = scores.argsort()[::-1] ,
    return names[sorting]
print(sort_names(names, scores)) 
