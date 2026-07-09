import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation
from IPython.display import HTML, display
import networkx as nx
import numpy as np
import random # Needed for hash table demonstration

# Set matplotlib style
plt.style.use('seaborn-v0_8-whitegrid')

# ---------------------------------------------------
# --- VISUALIZER CLASSES (Complete Implementations) ---
# ---------------------------------------------------

# 1. Singly Linked List (SLL)
class SinglyLinkedListVisualizer:
    # ... (SLL implementation as before) ...
    class Node:
        def __init__(self, val): self.val = val; self.next = None
    def __init__(self, initial_list=[]):
        self.states = []; self.head = None; self.list_values = initial_list.copy()
        self.build_list(); self.record_state()
    def build_list(self):
        self.head = None; prev = None
        for val in self.list_values:
            node = self.Node(val)
            if self.head is None: self.head = node
            else: prev.next = node
            prev = node
    def list_to_array(self):
        arr = []; curr = self.head
        while curr: arr.append(curr.val); curr = curr.next
        return arr
    def record_state(self, highlight=None): self.states.append((self.list_to_array(), highlight))
    def insert(self, val, pos):
        new_node = self.Node(val)
        if pos <= 0 or self.head is None: new_node.next = self.head; self.head = new_node
        else:
            curr = self.head; idx = 0
            while curr and idx < pos-1: curr = curr.next; idx += 1
            if curr is None:
                if self.head: curr = self.head;
                while curr.next: curr = curr.next; curr.next = new_node
            else: new_node.next = curr.next; curr.next = new_node
        self.record_state(min(pos, len(self.list_to_array())-1 if self.list_to_array() else 0))
    def delete(self, pos):
        if self.head is None: return
        if pos == 0: self.head = self.head.next; self.record_state(0); return
        curr = self.head; idx = 0
        while curr.next and idx < pos-1: curr = curr.next; idx += 1
        if curr.next: curr.next = curr.next.next; self.record_state(pos)
        else: self.record_state(None)
    def traverse(self):
        arr = self.list_to_array()
        for i in range(len(arr)): self.record_state(i)
        self.record_state(None)
    def draw_state(self, ax, state):
        ax.clear(); arr, hi = state; ax.set_xlim(0, max(len(arr)*1.6, 3)); ax.set_ylim(0, 2); ax.axis('off')
        for i, val in enumerate(arr):
            color = 'yellow' if i==hi else 'lightblue'
            rect = patches.Rectangle((i*1.6, 0.5), 1, 1, linewidth=2, edgecolor='black', facecolor=color); ax.add_patch(rect)
            ax.text(i*1.6+0.5, 1, str(val), fontsize=14, ha='center', va='center')
            if i < len(arr)-1: ax.annotate("", xy=((i+1)*1.6,1), xytext=(i*1.6+1,1), arrowprops=dict(arrowstyle="->", lw=2))
        ax.set_title("Singly Linked List")
    def animate(self):
        fig, ax = plt.subplots(figsize=(max(len(self.list_values)*1.6,5),2))
        def update(frame): self.draw_state(ax, self.states[frame]); return ax.patches
        ani = animation.FuncAnimation(fig, update, frames=len(self.states), interval=1000, repeat=False); plt.close(fig); return ani

# 2. Doubly Linked List (DLL)
class DoublyLinkedListVisualizer(SinglyLinkedListVisualizer):
    # ... (DLL implementation as before) ...
    class Node:
        def __init__(self, val): self.val = val; self.next = None; self.prev = None
    def build_list(self):
        self.head = None; prev = None
        for val in self.list_values:
            node = self.Node(val)
            if self.head is None: self.head = node
            else: prev.next = node; node.prev = prev
            prev = node
    def insert(self, val, pos):
        new_node = self.Node(val)
        if pos <= 0:
            if self.head: self.head.prev = new_node
            new_node.next = self.head; self.head = new_node
        else:
            curr = self.head; idx = 0
            while curr and idx < pos-1: curr = curr.next; idx +=1
            if curr is None:
                if self.head: curr = self.head;
                while curr.next: curr = curr.next; curr.next = new_node; new_node.prev = curr
            else:
                nxt = curr.next; curr.next = new_node; new_node.prev = curr; new_node.next = nxt
                if nxt: nxt.prev = new_node
        self.record_state(min(pos, len(self.list_to_array())-1 if self.list_to_array() else 0))
    def delete(self, pos):
        if self.head is None: return
        if pos == 0:
            self.head = self.head.next
            if self.head: self.head.prev = None; self.record_state(0); return
        curr = self.head; idx = 0
        while curr and idx < pos: curr = curr.next; idx += 1
        if curr:
            p = curr.prev; n = curr.next
            if p: p.next = n;
            if n: n.prev = p; self.record_state(pos)
        else: self.record_state(None)
    def draw_state(self, ax, state):
        ax.clear(); arr, hi = state; ax.set_xlim(0, max(len(arr)*2, 3)); ax.set_ylim(0, 3); ax.axis('off')
        for i, val in enumerate(arr):
            color = 'plum' if i==hi else 'thistle'
            rect = patches.Rectangle((i*2, 1), 1.4, 1, linewidth=2, edgecolor='purple', facecolor=color); ax.add_patch(rect)
            ax.text(i*2+0.7, 1.5, str(val), fontsize=14, ha='center', va='center')
            if i < len(arr)-1: ax.annotate("", xy=((i+1)*2, 1.5), xytext=(i*2+1.4,1.5), arrowprops=dict(arrowstyle="->", color='purple', lw=2))
            if i > 0: ax.annotate("", xy=((i-1)*2+1.4,1.2), xytext=(i*2,1.2), arrowprops=dict(arrowstyle="->", color='purple', lw=2))
        ax.set_title("Doubly Linked List")
    def animate(self):
        fig, ax = plt.subplots(figsize=(max(len(self.list_values)*2,6),3))
        def update(frame): self.draw_state(ax, self.states[frame]); return ax.patches
        ani = animation.FuncAnimation(fig, update, frames=len(self.states), interval=1000, repeat=False); plt.close(fig); return ani

# 3. Circular Linked List (CLL)
class CircularLinkedListVisualizer(SinglyLinkedListVisualizer):
    # ... (CLL implementation as before) ...
    def build_list(self):
        self.head = None; prev = None
        for val in self.list_values:
            node = self.Node(val)
            if self.head is None: self.head = node
            else: prev.next = node
            prev = node
        if prev: prev.next = self.head
    def list_to_array(self):
        arr = []; curr = self.head
        if curr is None: return arr
        arr.append(curr.val); curr = curr.next
        while curr != self.head: arr.append(curr.val); curr = curr.next
        return arr
    def insert(self, val, pos):
        new_node = self.Node(val); arr = self.list_to_array(); n = len(arr)
        if self.head is None: self.head = new_node; new_node.next = new_node; self.record_state(0); return
        if pos <= 0:
            last = self.head
            while last.next != self.head: last = last.next
            last.next = new_node; new_node.next = self.head; self.head = new_node; self.record_state(0); return
        curr = self.head; target_pos = min(pos, n); idx = 0
        while curr.next != self.head and idx < target_pos - 1: curr = curr.next; idx += 1
        new_node.next = curr.next; curr.next = new_node; self.record_state(target_pos)
    def delete(self, pos):
        if self.head is None: return
        arr = self.list_to_array(); n = len(arr)
        if pos < 0 or pos >= n: self.record_state(None); return
        if n == 1: self.head = None; self.record_state(0); return
        if pos == 0:
            last = self.head
            while last.next != self.head: last = last.next
            self.head = self.head.next; last.next = self.head; self.record_state(0); return
        curr = self.head; idx = 0
        while idx < pos - 1: curr = curr.next; idx += 1
        curr.next = curr.next.next; self.record_state(pos)
    def draw_state(self, ax, state):
        ax.clear(); arr, hi = state; n = len(arr); ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5); ax.axis('off')
        if n == 0: ax.set_title("Circular Linked List (Empty)"); return
        radius = 1.0; center = (0, 0)
        for i, val in enumerate(arr):
            angle = 2 * np.pi * i / n; x = center[0] + radius * np.cos(angle - np.pi/2); y = center[1] + radius * np.sin(angle - np.pi/2)
            color = 'lightgreen' if i==hi else 'mediumseagreen'
            circle = patches.Circle((x, y), 0.2, linewidth=2, edgecolor='darkgreen', facecolor=color, zorder=3); ax.add_patch(circle)
            ax.text(x, y, str(val), fontsize=12, ha='center', va='center', zorder=4)
            next_i = (i + 1) % n; next_angle = 2 * np.pi * next_i / n; mid_angle = 2 * np.pi * (i + 0.5) / n
            start_x = x + 0.2 * np.cos(mid_angle - np.pi/2); start_y = y + 0.2 * np.sin(mid_angle - np.pi/2)
            end_x = center[0] + radius * np.cos(next_angle - np.pi/2); end_y = center[1] + radius * np.sin(next_angle - np.pi/2)
            end_x -= 0.2 * np.cos(mid_angle - np.pi/2); end_y -= 0.2 * np.sin(mid_angle - np.pi/2)
            p = patches.FancyArrowPatch((start_x, start_y), (end_x, end_y),
                                        arrowstyle='simple, head_width=0.4, head_length=0.6',
                                        connectionstyle=f"arc3, rad={0.3/n}", color='darkgreen', lw=1.5, zorder=2); ax.add_patch(p)
        ax.set_title("Circular Linked List")
    def animate(self):
        fig_size = 4 + 0.5 * np.log(len(self.list_values) + 1)
        fig, ax = plt.subplots(figsize=(fig_size, fig_size))
        def update(frame): self.draw_state(ax, self.states[frame]); return ax.patches
        ani = animation.FuncAnimation(fig, update, frames=len(self.states), interval=1000, repeat=False); plt.close(fig); return ani

# 4. Stack (LIFO)
class StackVisualizer:
    # ... (Stack implementation as before) ...
    def __init__(self, initial_list=[]):
        self.states = []; self.stack = initial_list.copy(); self.record_state()
    def record_state(self, highlight=None, operation=None): self.states.append((self.stack.copy(), highlight, operation))
    def push(self, val): self.stack.append(val); self.record_state(len(self.stack) - 1, 'push')
    def pop(self):
        if not self.stack: self.record_state(None, 'pop'); return None
        self.record_state(len(self.stack) - 1, 'pop_highlight'); self.stack.pop(); self.record_state(None, 'pop')
    def draw_state(self, ax, state):
        ax.clear(); arr, hi, op = state; n = len(arr); ax.set_xlim(-1, 2); ax.set_ylim(0, max(n + 1.5, 4)); ax.axis('off')
        ax.plot([-0.5, 1.5], [0.1, 0.1], color='black', lw=3)
        for i, val in enumerate(arr):
            bottom = 0.1 + i * 1.0; color = 'teal';
            if i == hi and op == 'push': color = 'darkcyan'
            elif i == hi and op == 'pop_highlight': color = 'red'
            rect = patches.Rectangle((0, bottom), 1, 1, linewidth=1, edgecolor='black', facecolor=color, alpha=0.8); ax.add_patch(rect)
            ax.text(0.5, bottom + 0.5, str(val), fontsize=14, ha='center', va='center')
        if n > 0: ax.text(1.7, 0.1 + n * 1.0 - 0.5, "TOP", fontsize=12, color='darkred', ha='center', va='center', rotation=90)
        title = "Stack (LIFO)";
        if op == 'push': title += f": PUSH {arr[-1]}"
        elif op == 'pop_highlight' or op == 'pop': title += ": POP"
        ax.set_title(title)
    def animate(self):
        fig, ax = plt.subplots(figsize=(3, max(len(self.stack)*1.2, 5)))
        def update(frame): self.draw_state(ax, self.states[frame]); return ax.patches
        ani = animation.FuncAnimation(fig, update, frames=len(self.states), interval=1000, repeat=False); plt.close(fig); return ani

# 5. Queue (FIFO)
class QueueVisualizer(StackVisualizer):
    # ... (Queue implementation as before) ...
    def enqueue(self, val): self.stack.append(val); self.record_state(len(self.stack) - 1, 'enqueue')
    def dequeue(self):
        if not self.stack: self.record_state(None, 'dequeue'); return None
        self.record_state(0, 'dequeue_highlight'); self.stack.pop(0); self.record_state(None, 'dequeue')
    def draw_state(self, ax, state):
        ax.clear(); arr, hi, op = state; n = len(arr); ax.set_xlim(0, max(n * 1.6 + 2, 5)); ax.set_ylim(-1, 2); ax.axis('off')
        for i, val in enumerate(arr):
            left = 1.6 * i; color = 'chocolate'
            if op == 'enqueue' and i == hi: color = 'peru'
            elif op == 'dequeue_highlight' and i == 0 and hi == 0: color = 'red'
            rect = patches.Rectangle((left, 0.5), 1.2, 1, linewidth=1, edgecolor='saddlebrown', facecolor=color, alpha=0.8); ax.add_patch(rect)
            ax.text(left + 0.6, 1.0, str(val), fontsize=14, ha='center', va='center')
        if n > 0:
            ax.text(0.6, -0.2, "FRONT", fontsize=12, color='darkgreen', ha='center', va='center')
            ax.text(1.6 * (n - 1) + 0.6, -0.2, "REAR", fontsize=12, color='darkred', ha='center', va='center')
        title = "Queue (FIFO)"
        if op == 'enqueue' and len(arr) > 0 and hi == len(arr) - 1: title += f": ENQUEUE {arr[-1]}"
        elif op == 'dequeue_highlight' or op == 'dequeue': title += ": DEQUEUE"
        ax.set_title(title)
    def animate(self):
        fig, ax = plt.subplots(figsize=(max(len(self.stack)*1.6, 5), 3))
        def update(frame): self.draw_state(ax, self.states[frame]); return ax.patches
        ani = animation.FuncAnimation(fig, update, frames=len(self.states), interval=1000, repeat=False); plt.close(fig); return ani

# 6. Binary Search Tree (BST)
class BSTVisualizer:
    # ... (BST implementation as before) ...
    class Node:
        def __init__(self, val): self.val = val; self.left = None; self.right = None
    def __init__(self, initial_list=[]):
        self.states = []; self.root = None
        for val in initial_list: self._insert_node(val, record=False)
        self.record_state(op='initial')
    def _insert_node(self, val, record=True):
        if not self.root: self.root = self.Node(val); return
        curr = self.root
        while True:
            if val < curr.val:
                if curr.left is None: curr.left = self.Node(val); break
                curr = curr.left
            else:
                if curr.right is None: curr.right = self.Node(val); break
                curr = curr.right
        if record: self.record_state(val, 'insert')
    def insert(self, val): self._insert_node(val)
    def search(self, val):
        curr = self.root; path = []
        while curr:
            path.append(curr.val); self.record_state(path.copy(), 'search')
            if val == curr.val: self.record_state(path + ['FOUND'], 'search'); return True
            elif val < curr.val: curr = curr.left
            else: curr = curr.right
        self.record_state(path + ['NOT_FOUND'], 'search'); return False
    def record_state(self, highlight=None, op=None): self.states.append((self._get_graph_data(), highlight, op))
    def _get_graph_data(self):
        G = nx.DiGraph(); pos = {}; labels = {}
        def traverse(node, x, y, level_spacing):
            if not node: return
            G.add_node(node.val); pos[node.val] = (x, y); labels[node.val] = str(node.val)
            if node.left: G.add_edge(node.val, node.left.val); traverse(node.left, x - level_spacing, y - 1, level_spacing / 2)
            if node.right: G.add_edge(node.val, node.right.val); traverse(node.right, x + level_spacing, y - 1, level_spacing / 2)
        def get_max_depth(node):
            if not node: return 0
            return 1 + max(get_max_depth(node.left), get_max_depth(node.right))
        max_depth = get_max_depth(self.root); initial_spacing = 2**max_depth / 4
        traverse(self.root, 0, 0, initial_spacing); return G, pos, labels
    def draw_state(self, ax, state):
        ax.clear(); G, pos, labels = state[0]; highlight = state[1]; op = state[2]
        highlight_nodes = []
        if op == 'insert' and highlight is not None: highlight_nodes = [highlight]
        elif op == 'search' and isinstance(highlight, list):
            if highlight[-1] in ['FOUND', 'NOT_FOUND']: highlight_nodes = [highlight[-2]] if len(highlight) > 1 else []
            else: highlight_nodes = [highlight[-1]]
        node_colors = ['#F8BBD0' if n in highlight_nodes else '#4CAF50' for n in G.nodes()]
        nx.draw(G, pos, ax=ax, with_labels=False, node_size=2000, node_color=node_colors, font_weight='bold', edge_color='gray', linewidths=2, edgecolors='black')
        for node, (x, y) in pos.items(): ax.text(x, y, str(node), fontsize=10, ha='center', va='center', color='white', zorder=10)
        ax.set_title(f"Binary Search Tree: {op or ''} {highlight if not isinstance(highlight, list) else highlight[-1]}")
        ax.axis('off')
    def animate(self):
        fig, ax = plt.subplots(figsize=(8, 5))
        def update(frame): self.draw_state(ax, self.states[frame]); return ax.patches
        ani = animation.FuncAnimation(fig, update, frames=len(self.states), interval=1500, repeat=False); plt.close(fig); return ani

# 7. Graph (DFS/BFS)
class GraphVisualizer:
    # ... (Graph implementation as before) ...
    def __init__(self, edges):
        self.G = nx.Graph(); self.G.add_edges_from(edges)
        self.pos = nx.spring_layout(self.G, seed=42)
        self.states = []
        self.record_state(op_name='Initial State')
       
    def record_state(self, highlight_nodes=None, highlight_edges=None, op_name=''):
        self.states.append((highlight_nodes, highlight_edges, op_name))

    def dfs(self, start_node):
        visited = set(); stack = [start_node]
        self.record_state({start_node}, op_name=f"DFS Start at {start_node}")
        while stack:
            u = stack.pop()
            if u not in visited:
                visited.add(u)
                self.record_state(visited.copy(), op_name=f"DFS Visit: {u}")
                neighbors = sorted([v for v in self.G.neighbors(u) if v not in visited], reverse=True)
                for v in neighbors:
                    stack.append(v)
                    self.record_state(visited.copy(), {(u, v)}, op_name=f"DFS Push: {v}")
   
    def bfs(self, start_node):
        visited = {start_node}; queue = [start_node]
        self.record_state(visited.copy(), op_name=f"BFS Start at {start_node}")
        while queue:
            u = queue.pop(0)
            self.record_state(visited.copy(), op_name=f"BFS Dequeue: {u}")
            neighbors = sorted([v for v in self.G.neighbors(u) if v not in visited])
            for v in neighbors:
                visited.add(v); queue.append(v)
                self.record_state(visited.copy(), {(u, v)}, op_name=f"BFS Enqueue: {v}")
               
    def draw_state(self, ax, state):
        ax.clear(); highlight_nodes, highlight_edges, op_name = state
        node_colors = ['#FF5252' if n in (highlight_nodes or set()) else '#2196F3' for n in self.G.nodes()]
        edge_colors = [];
        for u, v in self.G.edges():
            is_highlighted = False
            if highlight_edges and ((u, v) in highlight_edges or (v, u) in highlight_edges): is_highlighted = True
            edge_colors.append('red' if is_highlighted else 'gray')
        nx.draw(self.G, self.pos, ax=ax, with_labels=True, node_size=1500, node_color=node_colors, font_color='white', font_size=10, edge_color=edge_colors, width=2.5)
        ax.set_title(f"Graph Traversal: {op_name}"); ax.axis('on')
    def animate(self):
        fig, ax = plt.subplots(figsize=(7, 7))
        def update(frame): self.draw_state(ax, self.states[frame]); return ax.patches
        ani = animation.FuncAnimation(fig, update, frames=len(self.states), interval=1500, repeat=False); plt.close(fig); return ani

# 8. Hash Table (Chaining)
class HashTableVisualizer:
    def __init__(self, size=5):
        self.size = size
        # Buckets: List of lists (representing chains)
        self.table = [[] for _ in range(size)]
        self.states = []
        self.record_state(op_name='Initial State')

    def _hash(self, key):
        # A simple modulo hash function
        return key % self.size

    def record_state(self, op_name='', hi_bucket=None, hi_node=None):
        # State stores the current table and highlighting info
        current_table_view = [bucket.copy() for bucket in self.table]
        self.states.append((current_table_view, op_name, hi_bucket, hi_node))

    def insert(self, key):
        index = self._hash(key)
        val_str = str(key)
       
        self.record_state(op_name=f'Hashing {key} -> Index {index}', hi_bucket=index)
       
        # Check for collision (if the bucket is not empty)
        if self.table[index]:
            self.record_state(op_name=f'Collision at Index {index}', hi_bucket=index)

        # Insert key into the bucket (chain)
        self.table[index].append(val_str)
       
        # Highlight the final inserted node
        self.record_state(op_name=f'Inserted {key}', hi_bucket=index, hi_node=val_str)
   
    def draw_state(self, ax, state):
        ax.clear(); table_view, op_name, hi_bucket, hi_node = state
        ax.set_xlim(-0.5, self.size * 2 + 1); ax.set_ylim(-4, 1); ax.axis('off')

        # Draw Buckets (The Array)
        for i in range(self.size):
            # Bucket box (Main Array Slot)
            color = 'lightcoral' if i == hi_bucket else 'crimson'
            rect = patches.Rectangle((i * 2, 0), 1.5, 0.8, linewidth=2, edgecolor='black', facecolor=color, alpha=0.7)
            ax.add_patch(rect)
            ax.text(i * 2 + 0.75, 0.4, f'Index {i}', fontsize=10, ha='center', va='center', color='white')
           
            # Draw Chain (Linked List)
            chain = table_view[i]
            x_start = i * 2 + 1.5
           
            for j, val in enumerate(chain):
                node_x = x_start + j * 1.5 + 0.5
                node_y = 0.4
               
                # Node Box
                node_color = 'yellow' if val == hi_node and i == hi_bucket else 'orange'
                node_rect = patches.Rectangle((node_x, node_y - 0.4), 1.2, 0.8, linewidth=1, edgecolor='black', facecolor=node_color)
                ax.add_patch(node_rect)
                ax.text(node_x + 0.6, node_y, str(val), fontsize=12, ha='center', va='center')

                # Draw Arrow to next node
                if j < len(chain) - 1:
                    ax.annotate("", xy=(node_x + 1.2, node_y), xytext=(node_x + 1.2 + 0.3, node_y),
                                arrowprops=dict(arrowstyle="->", lw=1.5, color='black'))
       
        ax.set_title(f"Hash Table (Chaining): {op_name}", fontsize=14, y=1.1)

    def animate(self):
        fig, ax = plt.subplots(figsize=(self.size * 2, 3))
        def update(frame): self.draw_state(ax, self.states[frame]); return ax.patches
        ani = animation.FuncAnimation(fig, update, frames=len(self.states), interval=1500, repeat=False); plt.close(fig); return ani


# ---------------------------------------------------
# --- Main Interactive Function (Simplified) ---

def run_predefined_visualization():
    """Asks the user for a DS type and runs a complete example visualization."""
   
    print("\n--- Simple Data Structure Visualizer ---")
    print("Available options: SLL, DLL, CLL, STACK, QUEUE, BST, DFS, BFS, HASH")
    print("------------------------------------------------------------")
   
    user_input = input("Enter the data structure/algorithm type: ").strip().upper()
   
    ds_instance = None
    ds_type = None

    # --- Predefined Examples Mapping ---
    graph_edges = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]
   
    if user_input == 'SLL':
        ds_type = 'Singly Linked List'; sll = SinglyLinkedListVisualizer([10, 20, 30]); sll.insert(99, 1); sll.delete(0); sll.traverse(); ds_instance = sll
    elif user_input == 'DLL':
        ds_type = 'Doubly Linked List'; dll = DoublyLinkedListVisualizer([10, 20, 30]); dll.insert(5, 0); dll.delete(2); dll.traverse(); ds_instance = dll
    elif user_input == 'CLL':
        ds_type = 'Circular Linked List'; cll = CircularLinkedListVisualizer(['A', 'B']); cll.insert('C', 2); cll.delete(0); cll.traverse(); ds_instance = cll
    elif user_input == 'STACK':
        ds_type = 'Stack'; stack_viz = StackVisualizer([10, 20]); stack_viz.push(30); stack_viz.pop(); stack_viz.push(40); ds_instance = stack_viz
    elif user_input == 'QUEUE':
        ds_type = 'Queue'; queue_viz = QueueVisualizer(['X', 'Y']); queue_viz.enqueue('Z'); queue_viz.dequeue(); queue_viz.enqueue('W'); ds_instance = queue_viz
    elif user_input == 'BST':
        ds_type = 'Binary Search Tree'; bst_viz = BSTVisualizer([50, 30, 70, 20]); bst_viz.insert(45); bst_viz.search(70); bst_viz.search(99); ds_instance = bst_viz
    elif user_input == 'DFS':
        ds_type = 'Graph Traversal (DFS)'; graph_viz = GraphVisualizer(graph_edges); graph_viz.dfs(1); ds_instance = graph_viz
    elif user_input == 'BFS':
        ds_type = 'Graph Traversal (BFS)'; graph_viz = GraphVisualizer(graph_edges); graph_viz.bfs(1); ds_instance = graph_viz
    elif user_input == 'HASH':
        ds_type = 'Hash Table (Chaining)'; hash_viz = HashTableVisualizer(size=5); hash_viz.insert(12); hash_viz.insert(23); hash_viz.insert(7); hash_viz.insert(17); ds_instance = hash_viz
    else:
        print(f"\n❌ Error: Unknown choice '{user_input}'. Please select from the available options.")
        return

    # --------------------------------------
    # --- Generate and Display Animation ---
    # --------------------------------------
    if ds_instance:
        print(f"\n✅ Generating {ds_type} visualization...")
        try:
            ani = ds_instance.animate()
            # This line displays the animation in a Jupyter/Colab environment
            display(HTML(ani.to_jshtml()))
            print("\n✨ Visualization complete. Scroll up to see the animation.")
        except Exception as e:
            print(f"\n❌ Error generating animation. Ensure you are running this code in a Jupyter Notebook or Google Colab environment. Error: {e}")

# Main execution block
if __name__ == '__main__':
    run_predefined_visualization()
