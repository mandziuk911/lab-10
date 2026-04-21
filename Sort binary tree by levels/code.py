from collections import deque
def tree_by_levels(node):
    if node is None:
        return []
    res = []
    deq = deque([node])
    while deq:
        actual = deq.popleft()
        res.append(actual.value)
        if actual.left:
            deq.append(actual.left)
        if actual.right:
            deq.append(actual.right)
    return res
