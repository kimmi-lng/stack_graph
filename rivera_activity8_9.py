class StackOverflowError(Exception):
    pass # when pushing on empty stack
class InvalidWeightError(Exception):
    pass #when a negative weight is passed

class BoundedStack:
    def __init__(self, capacity): # initializes an empty stack with a given capacity
        if capacity <= 0:
            raise ValueError
        self.capacity = capacity
        self.items = []

    def push(self, item) -> None: # add items on the top of the stack
        if len(self.items) >= self.capacity:
            raise StackOverflowError
        self.items.append(item)

    def pop(self): # removes and returns the top item
        if not self.items:
            raise IndexError # if full it raisss and exception
        return self.items.pop()
    
    def __len__(self): # this returns the current number of items in the stack
        return len(self.items)
    
    def __contains__(self, item): # this check if an item exist in the stack
        return item in self.items
        
class Graph:

    def __init__(self):
        self.adj_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adj_list:
            self.adj_list[vertex] = {}

class WeightedGraph(Graph):
    def add_edge(self, u, v, weight):
        if weight < 0: #custom InvalidWeightError
            raise InvalidWeightError
#override add_edge method to add edges with weights
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj_list[u][v] = weight
'''
as instructed:
        i created a boundedstack (2) and pushing 3 items and catching a StackOverflowError.
        i created weightedgraph adding a valid edge and catching an InvalidWeightError.
        i included a finally block to print "Execution cleanup complete."
'''
def main() -> None:
    try:
        stack = BoundedStack(2)
        for items in ["A", "B", "C"]:
            try: 
                print (f"Pushing {items} to stack")
                stack.push(items)
            except StackOverflowError:
                print(f"Failed to push {items} to stack")

        print ("Current stack size:", len(stack))
        print ("Is B in stack?", "B" in stack)
        print ("Popped items from stack:", stack.pop())

        graph = WeightedGraph()
        for edge_u, edge_v, w in [("Start", "Node1", 5), ("Node1", "Goal", -2)]:
            try: # try adding valid edges 
                print (f"Adding edge from {edge_u} to {edge_v} with weight {w}")
                graph.add_edge(edge_u, edge_v, w)
            except InvalidWeightError: #catching invalid weight error
                print(f"Failed to add edge from {edge_u} to {edge_v} with weight {w}")
                    
        print("Graph adjacency list:", graph.adj_list)

    finally: #finally block s
        print("Execution cleanup complete.")

if __name__ == "__main__":
    main()