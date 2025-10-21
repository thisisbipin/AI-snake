class HamiltonianCycle2D:
    def __init__(self, grid_size):
        self.grid_size = grid_size
        self.N = grid_size * grid_size
        self.cycle = []
        self.visited = set()
        self.path = []

    def get_neighbors(self, x, y):
        neighbors = []
        dx = [-1, 1, 0, 0]
        dy = [0, 0, -1, 1]

        for d in range(4):
            nx, ny = x + dx[d], y + dy[d]
            if 0 <= nx < self.grid_size and 0 <= ny < self.grid_size:
                neighbors.append((nx, ny))

        # random.shuffle(neighbors) # to make the path look a little beautiful
        return neighbors

    def fill_cycle(self, x, y):
        self.path.append((x, y))
        # print(f"Visiting: ({x}, {y}), Visited: {self.visited}")
        if len(self.visited) == self.N and (0, 0) in self.get_neighbors(x, y):
            # print("Cycle found!")
            self.path.append((0, 0))
            self.cycle.append(self.path.copy())
            self.path.pop()
            return True

        for nx, ny in self.get_neighbors(x, y):
            if (nx, ny) not in self.visited:
                self.visited.add((nx, ny))
                if self.fill_cycle(nx, ny):
                    return True
                self.visited.remove((nx, ny))

        self.path.pop()
        return False

    def generate_cycle(self):
        print("Generating Hamiltonian Cycle in 2D...")
        self.visited.add((0, 0))
        if self.fill_cycle(0, 0):
            print("Hamiltonian Cycle generated successfully.")
        else:
            print("No Hamiltonian Cycle found.")


def get_grid_gradient(grid_size):
    hamiltonian_cycle = HamiltonianCycle2D(grid_size)
    hamiltonian_cycle.generate_cycle()
    cycle = hamiltonian_cycle.cycle[0]
    gradient = [[-1 for _ in range(grid_size)] for _ in range(grid_size)]
    step = 0
    for x, y in cycle:
        if step < len(cycle) - 1:
            gradient[y][x] = (cycle[step + 1][0] - x, cycle[step + 1][1] - y)
        step += 1
    return gradient


if __name__ == "__main__":
    grad = get_grid_gradient(4)

    for i in range(len(grad)):
        for j in range(len(grad[i])):
            print(grad[j][i], end=" ")
        print()
