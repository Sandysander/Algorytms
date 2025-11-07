from collections  import deque #имитацаия очереди
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
start = 'A'
finish = 'F'
def BFS_ALGORITHM(start_key,finish_key):
    visited = {start_key}
    buffer = deque([start_key])
    while buffer:
        print(f'for log --- {buffer} ---') 
        value = buffer.popleft() # получаем значение
        if value == finish_key:
            return print('Get ur Value')

        values = graph[value] # получаем связи 

        for item in values:
            if item in visited:
                continue
            visited.add(item)
            buffer.append(item)
    return print('Cant find your value')
BFS_ALGORITHM(start,finish)
