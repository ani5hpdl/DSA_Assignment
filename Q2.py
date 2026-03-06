# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_cascade_power(root):
    """
    Computes the maximum net power generation from any
    sequence of connected hydropower plants.

    Parameters:
        root (TreeNode): Root of the binary tree representing plant cascade

    Returns:
        int: Maximum net power generation
    """
    global_max = float('-inf')

    def dfs(node):
        nonlocal global_max
        if not node:
            return 0

        left_max = max(dfs(node.left), 0)
        right_max = max(dfs(node.right), 0)

        current_sum = node.val + left_max + right_max
        global_max = max(global_max, current_sum)

        return node.val + max(left_max, right_max)

    dfs(root)
    return global_max

# -------------------------
# Tree Visualization Helper
# -------------------------
def print_tree(root, prefix="", is_left=True):
    """Recursively prints a tree structure in the console."""
    if root.right:
        print_tree(root.right, prefix + ("│   " if is_left else "    "), False)
    print(prefix + ("└── " if is_left else "┌── ") + str(root.val))
    if root.left:
        print_tree(root.left, prefix + ("    " if is_left else "│   "), True)

# -------------------------
# Testing and Validation
# -------------------------
def run_tests():
    def build_tree(values):
        """Build binary tree from level-order list, None indicates missing node."""
        if not values:
            return None
        nodes = [None if val is None else TreeNode(val) for val in values]
        kid_index = 1
        for i in range(len(nodes)):
            node = nodes[i]
            if node:
                if kid_index < len(nodes):
                    node.left = nodes[kid_index]
                    kid_index += 1
                if kid_index < len(nodes):
                    node.right = nodes[kid_index]
                    kid_index += 1
        return nodes[0]

    test_cases = [
        {
            "input": build_tree([1, 2, 3]),
            "expected": 6,
            "description": "Optimal sequence is 2 → 1 → 3 → total generation = 2 + 1 + 3 = 6"
        },
        {
            "input": build_tree([-10, 9, 20, None, None, 15, 7]),
            "expected": 42,
            "description": "Optimal path = 15 → 20 → 7 → total generation = 15 + 20 + 7 = 42. The high-cost site (-10) is excluded."
        },
        {
            "input": build_tree([5]),
            "expected": 5,
            "description": "Single plant forms the maximum sequence."
        }
    ]

    for idx, test in enumerate(test_cases, 1):
        result = max_cascade_power(test["input"])
        if idx == 3:
            print("Edge Case\n")
        else:
            print(f"Test Case {idx}\n")
        
        print("Input:\n")
        print_tree(test["input"])
        print(f"\nOutput:\n\n{result}\n")
        print(f"{test['description']}\n")
        print("-" * 50)

# Run the tests
run_tests()