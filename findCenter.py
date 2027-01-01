#   author: sdeabhi



def findCenter(edges):
    return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]

print(findCenter([[1,2],[2,3],[4,2]]))