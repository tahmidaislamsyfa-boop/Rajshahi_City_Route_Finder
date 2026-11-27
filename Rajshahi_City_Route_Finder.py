from collections import deque

# Simplified Rajshahi city graph for educational purposes.
# Each connection has equal cost; this is not a real navigation map.
graph = {
    'Railway Station': ['New Market', 'Talaimari'],
    'New Market': ['Railway Station', 'Shaheb Bazar', 'Talaimari'],
    'Shaheb Bazar': ['New Market', 'Talaimari', 'Padma Garden'],
    'Talaimari': ['Railway Station', 'New Market', 'Shaheb Bazar', 'Rajshahi College'],
    'Padma Garden': ['Shaheb Bazar'],
    'Rajshahi College': ['Talaimari']
}

# BFS finds a path with the minimum number of edges.
def bfs(start, end):
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == end:
            return path

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


def main():
    print('=== Rajshahi City Route Finder ===')
    print('Locations:', ', '.join(graph))

    start = input('Enter starting location: ').strip().title()
    end = input('Enter destination: ').strip().title()

    if start not in graph or end not in graph:
        print('Invalid location! Please use a listed location.')
    else:
        route = bfs(start, end)
        if route is not None:
            print('Shortest Path:', ' -> '.join(route))
            print('Number of connections:', len(route) - 1)
        else:
            print('No route found.')


if __name__ == '__main__':
    main()
