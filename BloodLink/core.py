"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    index = {}
    duplicates = []

    for r in records:
        if r[key] in index:
            duplicates.append(r[key])
        else:
            index[r[key]] = r

    return (index, duplicates)
    # raise NotImplementedError("Part 1: build_index")


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """

    # if len(items) == 0 or len(items) == 1:
    if len(items) <= 1:
        # must be sorted
        # return
        # cant be return blank because its our base case
        # everytime list is less than 1 returns empty..
        return list(items)
        # return a copy of it
    
    half = len(items) // 2
    left = merge_sort(items[:half], key)
    right = merge_sort(items[half:], key)
    #  since we are sorting dict values. must specify
    #  what the key will be since dict cant inheriently
    #  be compared 

    result = []
    left_pointer = 0 
    right_pointer =0

    # smallest 1st
    while left_pointer < len(left) and right_pointer < len(right): 
        if key(left[left_pointer]) <= key(right[right_pointer]):
            result.append(left[left_pointer])
            left_pointer += 1
        else:
            result.append(right[right_pointer])
            right_pointer += 1

    result.extend(left[left_pointer:])
    result.extend(right[right_pointer:])
    # if list is sorted at all.. may fail..
    # want to extend the rest of the already 
    # sorted list into result

    return result
    
    # raise NotImplementedError("Part 2: merge_sort")


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """

    left = 0
    right = len(sorted_items)

    while left < right:
        half = (left + right) //2 
        if key(sorted_items[half]) >= target:
            right = half
        else: 
            left = half + 1
    return left



    # raise NotImplementedError("Part 2: lower_bound")


# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""

        # pushes into the tree
        self._a.append( (priority, self._count, item) )
        self._count += 1

        # balances the tree
        # parent equation: (i - 1) // 2 
        # children eq: 2*i + 1 (<- left) and 2*i + 2 (<- right)
        # compare (priority, counter) 
        i = len(self._a) - 1
        while i > 0:
            parent_i = (i-1) // 2
            child_val = (self._a[i][0], self._a[i][1])
            parent_val = (self._a[parent_i][0], self._a[parent_i][1])
            # ex. child_val = (1, 5) parent_val = (1, 2)
            #  parent will always have alower count then child btw
            if child_val < parent_val:
                temp = self._a[i]
                self._a[i] = self._a[parent_i]
                self._a[parent_i] = temp
                i = parent_i
            else:
                break

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        if len(self._a) > 0:
            return (self._a[0][0], self._a[0][2])
        else:
            raise IndexError("Peeking into empty heap")

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""

         # children eq: 2*i + 1 (<- left) and 2*i + 2 (<- right)

        if len(self._a) == 0:
            raise IndexError("Popping empty heap")

        popped_value = self._a[0]
        # self._a[0] = self._a[len(self._a) - 1]    
        # del self._a[len(self._a) - 1]
        last = self._a.pop()
        

        
        # possibility tree was only a len of 1 when popped
        if len(self._a) > 0:
            self._a[0] = last
            i = 0
            while True:
                left_i  = 2*i + 1
                right_i = 2*i + 2
                smallest_i = i

                # every parent must be <= its children**
                # if left child is real and is less than parent 
                # try:
                # if self._a[left_i] is not None and (self._a[left_i][0], 
                #     self._a[left_i][1]) < (self._a[smallest_i][0], 
                #                            self._a[smallest_i][1]):
                #     smallest_i = left_i
                # except:

                # ^^weird. instead just check is i is within length of tree
                if left_i < len(self._a) and (self._a[left_i][0], 
                    self._a[left_i][1]) < (self._a[smallest_i][0], 
                                           self._a[smallest_i][1]):
                    smallest_i = left_i

                # if left fails: if right child is real and less than parent
                if right_i < len(self._a) and (self._a[right_i][0], 
                    self._a[right_i][1]) < (self._a[smallest_i][0], 
                                           self._a[smallest_i][1]):                
                    smallest_i = right_i
                # if both failed: does smallest_i = our current i?
                # if so break. both sides are smaller than parent
                if smallest_i == i:
                    break

                # isnt?: keep going deeper and swap parent and child
                temp = self._a[i]
                self._a[i] = self._a[smallest_i]
                self._a[smallest_i] = temp
                i = smallest_i

        return (popped_value[0], popped_value[2])
        
        # raise NotImplementedError("Part 3: MinHeap.pop")


# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    #Step 1: This will sort the items by value per weight and will help navigate ratio makes merge_sort put the highest ratio first
    ordered = merge_sort(
        items, 
        key = lambda item: -(item["value"] / item["weight"])
    )

    #Step 2: This will initilize our results
    chosen_ids = []
    total_value = 0
    total_weight = 0

    #step 3: This will check each item
    for item in ordered:

        #step 4: Takes the item if it fits
        if total_weight + item["weight"] <= capacity:

            chosen_ids.append(item["id"])
            total_value += item["value"]
            total_weight += item["weight"]

    #step 5: Returns the results
    return (chosen_ids, total_value, total_weight)


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    n = len(items)

    #step:1 This creates a table filled with zeros
    best = []

    for i in range(n + 1):
        row = [0] * (capacity + 1)
        best.append(row)

    #step 2: This function fills the table
    for i in range(1, n + 1):
        weight = items[i - 1]["weight"]
        value = items[i - 1]["value"]

        for c in range (capacity + 1):

            #option 1: skips the item
            skip = best[i - 1][c]

            #option 2: Takes the item, if it fits
            take = 0

            if weight <= c:
                take = best[i - 1][c - weight] + value

            #keep whichever option has a greater value
            best[i][c] = max(skip, take)

    #Step 3: Find which items were selected.
    chosen_ids = []
    total_weight = 0
    c = capacity

    for i in range(n, 0, -1):

        if best[i][c] != best[i - 1][c]:

            item = items[i - 1]

            chosen_ids.append(item["id"])
            total_weight += item["weight"]

            c -= item["weight"]

    #Step 4: Reverse to restore original item order.
    chosen_ids.reverse()

    #Step 5: Return the answer.
    total_value = best[n][capacity]

    return (chosen_ids, total_value, total_weight)

# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    # Step 1: Keep track of visited hospitals.
    distances = {start: 0}

    # Step 2: Create a queue and add the starting hospital.
    queue = deque([start])

    # Step 3: Continue while hospitals remain in the queue.
    while queue:

        current = queue.popleft()

        # Step 4: Check every connected neighbor.
        for neighbor, weight in graph.get(current, []):

            # Step 5: Skip a blocked road in either direction.
            if blocked_edge is not None:
                if ((current, neighbor) == blocked_edge or
                    (neighbor, current) == blocked_edge):
                    continue

            # Step 6: Visit neighbors we haven't seen.
            if neighbor not in distances:

                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    # Step 1: Initialize distances and previous nodes.
    dist = {start: 0}
    prev = {start: None}

    # Step 2: Create our priority queue.
    heap = MinHeap()
    heap.push(0, start)

    # Step 3: Process hospitals by shortest distance.
    while len(heap) > 0:

        current_distance, current = heap.pop()

        # Step 4: Ignore outdated entries.
        if current_distance != dist[current]:
            continue

        # Step 5: Examine connected hospitals.
        for neighbor, weight in graph.get(current, []):

            new_distance = current_distance + weight

            # Step 6: Check whether we found a shorter route.
            if neighbor not in dist or new_distance < dist[neighbor]:

                dist[neighbor] = new_distance
                prev[neighbor] = current

                # Step 7: Add the updated route to the heap.
                heap.push(new_distance, neighbor)

        return (dist, prev)


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    # Step 1: Sort edges from cheapest to most expensive.
    ordered_edges = merge_sort(edges, key=lambda edge: edge[2])

    # Step 2: Initialize each node as its own component.
    parent = {}
    rank = {}

    for node in nodes:
        parent[node] = node
        rank[node] = 0

    # Step 3: Find the root of a node's component.
    def find(node):

        if parent[node] != node:
            parent[node] = find(parent[node])

        return parent[node]

    # Step 4: Combine two different components.
    def union(u, v):

        root_u = find(u)
        root_v = find(v)

        if root_u == root_v:
            return False

        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v

        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u

        else:
            parent[root_v] = root_u
            rank[root_u] += 1

        return True

    # Step 5: Build the minimum spanning tree.
    tree_edges = []
    total_cost = 0

    for u, v, cost in ordered_edges:

        if union(u, v):

            tree_edges.append((u, v, cost))
            total_cost += cost

    # Step 6: Return the selected connections.
    return (tree_edges, total_cost)


# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    
    if text is None:
        return []
    if pattern is None:
        return []
    if len(pattern) == 0:
        return []
    if len(pattern) > len(text):
        return []

    # table failure:
    pattern_len = len(pattern)
    fail = [0] * pattern_len
    matching_len = 0

    for i in range(1,pattern_len):
        while matching_len > 0 and pattern[i] != pattern[matching_len]:
            matching_len = fail[matching_len - 1]
            # last position that was correct and matched. 
        if pattern[i] == pattern[matching_len]:
            matching_len += 1
        fail[i] = matching_len

    # scan

    matches = []
    matched_upto = 0
    # how far can i skip forward^
    for i in range(len(text)):
        while matched_upto > 0 and text[i] != pattern[matched_upto]:
            matched_upto = fail[matched_upto-1]
            # can skip forward this much
        if text[i] == pattern[matched_upto]:
            matched_upto += 1
        if matched_upto == pattern_len:
            matches.append(i - pattern_len + 1)
            matched_upto = fail[matched_upto-1]
            # can skip forward this much

    return matches
        
    # raise NotImplementedError("Part 7: kmp_search")


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    if len(stops) == 0:
        return ([start], 0)

    best_order = None
    best_cost = float("inf")

    for arrangement in permutations(stops):
        order = [start] + list(arrangement)
        cost = tour_cost(order, dist)

        if cost < best_cost:
            best_cost = cost
            best_order = order

    return (best_order, best_cost)
    # raise NotImplementedError("Part 8: tour_brute_force")


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    if len(stops) == 0:
        return ([start], 0)

    # Stage A: Nearest neighbor
    unvisited = list(stops)
    order = [start]
    current = start

    while len(unvisited) > 0:
        closest = unvisited[0]
        closest_cost = dist[current][closest]

        for stop in unvisited[1:]:
            cost = dist[current][stop]

            if cost < closest_cost:
                closest = stop
                closest_cost = cost

        order.append(closest)
        unvisited.remove(closest)
        current = closest

    # Stage B: 2-opt improvement
    improved = True

    while improved:
        improved = False
        current_cost = tour_cost(order, dist)

        for i in range(1, len(order) - 1):
            for j in range(i + 1, len(order)):
                # Reverse the section from i through j
                new_order = (
                    order[:i]
                    + order[i:j + 1][::-1]
                    + order[j + 1:]
                )

                new_cost = tour_cost(new_order, dist)

                if new_cost < current_cost:
                    order = new_order
                    current_cost = new_cost
                    improved = True

    return (order, tour_cost(order, dist))
    # raise NotImplementedError("Part 8: tour_heuristic")


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
