"""Weekly Coding #5: Trees, Traversals, and BST Basics

E-Level Version
- Cleaner structure
- Better readability
- Extra helper methods
- Strong edge-case handling
- Professional docstrings
"""

from __future__ import annotations
from typing import Any


class TreeNode:
    """A binary tree node."""

    def __init__(
        self,
        value: Any,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.value = value
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        """Helpful representation for debugging."""
        return f"TreeNode({self.value})"


# =========================================================
# TREE TRAVERSALS
# =========================================================

def preorder_values(root: TreeNode | None) -> list[Any]:
    """Return tree values using preorder traversal.

    Order:
    1. Node
    2. Left
    3. Right
    """
    if root is None:
        return []

    result = [root.value]

    result += preorder_values(root.left)
    result += preorder_values(root.right)

    return result


def inorder_values(root: TreeNode | None) -> list[Any]:
    """Return tree values using inorder traversal.

    Order:
    1. Left
    2. Node
    3. Right
    """
    if root is None:
        return []

    result = inorder_values(root.left)

    result.append(root.value)

    result += inorder_values(root.right)

    return result


def postorder_values(root: TreeNode | None) -> list[Any]:
    """Return tree values using postorder traversal.

    Order:
    1. Left
    2. Right
    3. Node
    """
    if root is None:
        return []

    result = postorder_values(root.left)

    result += postorder_values(root.right)

    result.append(root.value)

    return result


# =========================================================
# BST OPERATIONS
# =========================================================

def bst_contains(root: TreeNode | None, target: int) -> bool:
    """Return True if target exists inside the BST."""
    if root is None:
        return False

    if target == root.value:
        return True

    if target < root.value:
        return bst_contains(root.left, target)

    return bst_contains(root.right, target)


def bst_insert(root: TreeNode | None, value: int) -> TreeNode:
    """Insert value into BST and return root.

    Duplicate values are ignored.
    """
    # Empty position found
    if root is None:
        return TreeNode(value)

    # Insert left
    if value < root.value:
        root.left = bst_insert(root.left, value)

    # Insert right
    elif value > root.value:
        root.right = bst_insert(root.right, value)

    # Duplicate values ignored
    return root


# =========================================================
# EXTRA HELPER FUNCTIONS (E-LEVEL IMPROVEMENTS)
# =========================================================

def bst_min(root: TreeNode | None) -> int | None:
    """Return the minimum value in the BST."""
    if root is None:
        return None

    current = root

    while current.left is not None:
        current = current.left

    return current.value


def bst_max(root: TreeNode | None) -> int | None:
    """Return the maximum value in the BST."""
    if root is None:
        return None

    current = root

    while current.right is not None:
        current = current.right

    return current.value


def tree_height(root: TreeNode | None) -> int:
    """Return the height of the tree.

    Empty tree height = -1
    Single node height = 0
    """
    if root is None:
        return -1

    left_height = tree_height(root.left)
    right_height = tree_height(root.right)

    return 1 + max(left_height, right_height)


def count_nodes(root: TreeNode | None) -> int:
    """Return total number of nodes in the tree."""
    if root is None:
        return 0

    return (
        1
        + count_nodes(root.left)
        + count_nodes(root.right)
    )


def is_leaf(node: TreeNode | None) -> bool:
    """Return True if node is a leaf node."""
    if node is None:
        return False

    return node.left is None and node.right is None


# =========================================================
# OPTIONAL TESTING
# =========================================================

if __name__ == "__main__":

    # Build BST
    root = None

    values = [10, 5, 15, 3, 7, 12, 18]

    for value in values:
        root = bst_insert(root, value)

    # Traversals
    print("Preorder Traversal:")
    print(preorder_values(root))
    print()

    print("Inorder Traversal:")
    print(inorder_values(root))
    print()

    print("Postorder Traversal:")
    print(postorder_values(root))
    print()

    # BST Search
    print("BST Contains Tests:")
    print("Contains 7:", bst_contains(root, 7))
    print("Contains 100:", bst_contains(root, 100))
    print()

    # Extra Features
    print("Tree Statistics:")
    print("Minimum Value:", bst_min(root))
    print("Maximum Value:", bst_max(root))
    print("Tree Height:", tree_height(root))
    print("Node Count:", count_nodes(root))
    print()

    # Leaf Check
    if root is not None:
        print("Leaf Checks:")
        print("Is 3 a leaf?", is_leaf(root.left.left))
        print("Is 5 a leaf?", is_leaf(root.left))