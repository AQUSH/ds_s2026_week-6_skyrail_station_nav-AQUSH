# Weekly Coding #5: Skyrail Station Navigator

## Summary

This project explores binary trees and binary search trees (BSTs) using recursive algorithms and tree traversal techniques.  
The assignment focuses on:

- recursive tree traversal
- binary search tree logic
- recursive problem solving
- searching and insertion efficiency
- tree structure analysis
- testing and edge-case handling

The program includes:

1. Preorder traversal
2. Inorder traversal
3. Postorder traversal
4. BST search operation
5. BST insertion operation
6. Additional recursive tree analysis helpers

The project demonstrates how recursive algorithms naturally fit hierarchical structures like trees and how BST ordering improves search efficiency compared to linear searching.

---

# Approach

## Tree Structure

I used a `TreeNode` class to represent each node in the tree.

Each node stores:

- `value`
- `left`
- `right`

This recursive structure allows traversal functions to naturally process subtrees using recursion.

---

# Tree Traversals

## Preorder Traversal

Traversal order:

```text
Node → Left → Right