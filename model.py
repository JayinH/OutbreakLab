import random
import math

# Recursively sort individuals by their x-coordinate
def merge_sort(items):
    if len(items) <= 1:
        return items[:]

    # Divide the list into two halves
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    result = []
    i = j = 0

    # Merge the sorted halves
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]

# Use binary search to find the first coordinate greater than or equal to the target
def lower_bound(items, target):
    low = 0
    high = len(items)

    while low < high:
        mid = (low + high) // 2

        if items[mid][0] < target:
            low = mid + 1
        else:
            high = mid

    return low


# Generate a population containing clustered and isolated individuals
def make_population(size, rng=None):
    if rng is None:
        rng = random.Random()

    centers = [(rng.uniform(15, 85), rng.uniform(15, 85)) for _ in range(4)]
    points = []

    for _ in range(size):
        # Approximately 75% of individuals belong to clusters
        if rng.random() < 0.75:
            x, y = rng.choice(centers)
            x, y = rng.gauss(x, 7), rng.gauss(y, 7)
        else:
            x, y = rng.uniform(2, 98), rng.uniform(2, 98)

        # Keep individuals within the simulation area
        points.append((min(98, max(2, x)), min(98, max(2, y))))

    return points


# Find nearby individuals using merge sort and binary search
def find_neighbors(points, radius):
    ordered = merge_sort([(x, i) for i, (x, y) in enumerate(points)])
    neighbors = []

    for i, (x, y) in enumerate(points):
        start = lower_bound(ordered, x - radius)
        nearby = []

        # Search only individuals within the relevant horizontal range
        for k in range(start, len(ordered)):
            candidate_x, j = ordered[k]

            if candidate_x > x + radius:
                break

            # Check the actual distance between individuals
            if i != j and math.dist(points[i], points[j]) <= radius:
                nearby.append(j)

        neighbors.append(nearby)

    return neighbors


# Recursively trace infection chains using DFS
def trace_infections(children, root, day):
    visited = set()
    edges = []

    def dfs(person):
        visited.add(person)

        # Explore unvisited individuals infected by the current person
        for child, infection_day in children[person]:
            if infection_day <= day and child not in visited:
                edges.append((person, child))
                dfs(child)

    dfs(root)

    return visited, edges


# Simulate disease transmission throughout the population
def simulate(size, infected, vaccination, transmission, recovery_days,
             contact_rate, days, mortality, radius=15,
             experiment_id=None, vaccine_effectiveness=0.90):

    rng = random.Random(experiment_id)

    # Generate the population and identify nearby contacts using radius
    points = make_population(size, rng)
    neighbors = find_neighbors(points, radius)

    # Initialize population states and infection ages
    states = ['S'] * size
    ages = [0] * size
    order = rng.sample(range(size), size)

    # Assign initially infectious and vaccinated individuals
    vaccinated_count = round((size - infected) * vaccination)

    for i in order[:infected]:
        states[i] = 'I'

    for i in order[infected:infected + vaccinated_count]:
        states[i] = 'V'

    # Store population states and transmission relationships
    snapshots = [states.copy()]
    children = [[] for _ in range(size)]

    # Define infection probabilities for susceptible and vaccinated individuals
    probabilities = {
        'S': transmission,
        'V': transmission * (1 - vaccine_effectiveness)
    }

    # Simulate each day
    for day in range(1, days + 1):
        new_infections = {}

        # Simulate daily contacts for infectious individuals
        for i, state in enumerate(states):
            if state != 'I':
                continue

            targets = rng.sample(neighbors[i], min(contact_rate, len(neighbors[i])))

            # Attempt to infect susceptible or vaccinated contacts
            for j in targets:
                if states[j] in probabilities and j not in new_infections:
                    if rng.random() < probabilities[states[j]]:
                        new_infections[j] = i

        # Determine whether infectious individuals recover or die
        for i, state in enumerate(states):
            if state == 'I':
                ages[i] += 1

                if ages[i] >= recovery_days:
                    states[i] = 'D' if rng.random() < mortality else 'R'

        # Apply new infections after all daily transmission attempts
        for j, parent in new_infections.items():
            states[j] = 'I'
            children[parent].append((j, day))

        # Save the population states for the current day
        snapshots.append(states.copy())

    # Count individuals in each population state for every day
    history = [{state: snapshot.count(state) for state in 'SIRVD'} for snapshot in snapshots]

    return points, snapshots, history, children, neighbors