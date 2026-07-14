from collections import deque

class StopSearch(Exception): pass

def _catch(exceptions, f, *args):
    try:
        return None, f(*args)
    except exceptions as exc:
        return exc, None

def bfs(start, expand, key=lambda x: x):
    queue = deque()
    def push_back(item): queue.append(item)
    def pop_front(): return queue.popleft()

    visited = set()
    searching = True
    push_back(start)

    while len(queue) > 0 and searching:
        item = pop_front()
        if key(item) in visited:
            continue
        visited.add(key(item))
        new_items = expand(item) # must be a generator
        while searching:
            exc, new_item = _catch((StopSearch, StopIteration), next, new_items)
            match exc:
                case None: push_back(new_item)
                case StopSearch(): searching = False; break
                case StopIteration(): break

    return not searching, visited
    
