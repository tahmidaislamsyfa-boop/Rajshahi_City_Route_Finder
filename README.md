# Rajshahi City Route Finder Using BFS

A beginner-friendly Python algorithm lab project that finds a route with the fewest connections between selected Rajshahi landmarks in a simplified, undirected, unweighted graph. The connections are illustrative, not verified road routes. The project is not a real navigation service and does not calculate distance or travel time.

## Concepts
- Graph represented by an adjacency list (dictionary)
- Breadth-First Search (BFS)
- Queue using collections.deque and FIFO
- Visited set to avoid revisiting vertices

## How to run
Python 3 is required; no third-party libraries are needed.

```bash
python Rajshahi_City_Route_Finder.py
```

Enter any listed location as the start and destination.

## Sample output
```
Enter starting location: Railway Station
Enter destination: Padma Garden
Shortest Path: Railway Station -> New Market -> Shaheb Bazar -> Padma Garden
Number of connections: 3
```

## Locations
Railway Station, New Market, Shaheb Bazar, Talaimari, Padma Garden, Rajshahi College.

## Limitation
BFS minimizes the number of edges, not physical distance. Standard BFS visits vertices and edges in O(V + E) time; this beginner implementation copies paths into the queue, adding overhead.
