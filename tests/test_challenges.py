"""E-Level tests for Weekly Coding #5."""

from __future__ import annotations

from src.challenges import (
    TreeNode,
    bst_contains,
    bst_insert,
    inorder_values,
    postorder_values,
    preorder_values,
)


# =========================================================
# HELPER TREES
# =========================================================

def build_station_map_tree() -> TreeNode:
    """Build sample traversal tree."""
    return TreeNode(
        "Central",
        TreeNode(
            "North Line",
            TreeNode("Maple"),
            TreeNode("Elm"),
        ),
        TreeNode(
            "South Line",
            None,
            TreeNode("Harbor"),
        ),
    )


def build_single_station_tree() -> TreeNode:
    """Build single-node tree."""
    return TreeNode("Central")


def build_station_bst() -> TreeNode:
    """Build sample BST."""
    return TreeNode(
        40,
        TreeNode(
            20,
            TreeNode(10),
            TreeNode(30),
        ),
        TreeNode(
            60,
            TreeNode(50),
            TreeNode(70),
        ),
    )


# =========================================================
# PREORDER TESTS
# =========================================================

def test_preorder_values_returns_expected_order() -> None:
    root = build_station_map_tree()

    assert preorder_values(root) == [
        "Central",
        "North Line",
        "Maple",
        "Elm",
        "South Line",
        "Harbor",
    ]


def test_preorder_returns_empty_for_none() -> None:
    assert preorder_values(None) == []


def test_preorder_single_node_tree() -> None:
    root = build_single_station_tree()

    assert preorder_values(root) == ["Central"]


def test_preorder_left_heavy_tree() -> None:
    root = TreeNode(
        "C",
        TreeNode(
            "B",
            TreeNode("A"),
        ),
    )

    assert preorder_values(root) == ["C", "B", "A"]


def test_preorder_right_heavy_tree() -> None:
    root = TreeNode(
        "A",
        None,
        TreeNode(
            "B",
            None,
            TreeNode("C"),
        ),
    )

    assert preorder_values(root) == ["A", "B", "C"]


# =========================================================
# INORDER TESTS
# =========================================================

def test_inorder_values_returns_expected_order() -> None:
    root = build_station_map_tree()

    assert inorder_values(root) == [
        "Maple",
        "North Line",
        "Elm",
        "Central",
        "South Line",
        "Harbor",
    ]


def test_inorder_returns_empty_for_none() -> None:
    assert inorder_values(None) == []


def test_inorder_single_node_tree() -> None:
    root = build_single_station_tree()

    assert inorder_values(root) == ["Central"]


def test_inorder_left_heavy_tree() -> None:
    root = TreeNode(
        "C",
        TreeNode(
            "B",
            TreeNode("A"),
        ),
    )

    assert inorder_values(root) == ["A", "B", "C"]


def test_inorder_right_heavy_tree() -> None:
    root = TreeNode(
        "A",
        None,
        TreeNode(
            "B",
            None,
            TreeNode("C"),
        ),
    )

    assert inorder_values(root) == ["A", "B", "C"]


# =========================================================
# POSTORDER TESTS
# =========================================================

def test_postorder_values_returns_expected_order() -> None:
    root = build_station_map_tree()

    assert postorder_values(root) == [
        "Maple",
        "Elm",
        "North Line",
        "Harbor",
        "South Line",
        "Central",
    ]


def test_postorder_returns_empty_for_none() -> None:
    assert postorder_values(None) == []


def test_postorder_single_node_tree() -> None:
    root = build_single_station_tree()

    assert postorder_values(root) == ["Central"]


def test_postorder_left_heavy_tree() -> None:
    root = TreeNode(
        "C",
        TreeNode(
            "B",
            TreeNode("A"),
        ),
    )

    assert postorder_values(root) == ["A", "B", "C"]


def test_postorder_right_heavy_tree() -> None:
    root = TreeNode(
        "A",
        None,
        TreeNode(
            "B",
            None,
            TreeNode("C"),
        ),
    )

    assert postorder_values(root) == ["C", "B", "A"]


# =========================================================
# BST CONTAINS TESTS
# =========================================================

def test_bst_contains_existing_values() -> None:
    root = build_station_bst()

    assert bst_contains(root, 40) is True
    assert bst_contains(root, 10) is True
    assert bst_contains(root, 50) is True
    assert bst_contains(root, 70) is True


def test_bst_contains_missing_values() -> None:
    root = build_station_bst()

    assert bst_contains(root, 25) is False
    assert bst_contains(root, 65) is False
    assert bst_contains(root, 99) is False


def test_bst_contains_empty_tree() -> None:
    assert bst_contains(None, 100) is False


def test_bst_contains_root_value() -> None:
    root = build_station_bst()

    assert bst_contains(root, 40) is True


def test_bst_contains_negative_value() -> None:
    root = build_station_bst()

    assert bst_contains(root, -10) is False


# =========================================================
# BST INSERT TESTS
# =========================================================

def test_bst_insert_creates_root() -> None:
    root = bst_insert(None, 40)

    assert root.value == 40
    assert root.left is None
    assert root.right is None


def test_bst_insert_left_subtree() -> None:
    root = build_station_bst()

    updated = bst_insert(root, 25)

    assert inorder_values(updated) == [
        10,
        20,
        25,
        30,
        40,
        50,
        60,
        70,
    ]


def test_bst_insert_right_subtree() -> None:
    root = build_station_bst()

    updated = bst_insert(root, 65)

    assert inorder_values(updated) == [
        10,
        20,
        30,
        40,
        50,
        60,
        65,
        70,
    ]


def test_bst_insert_deeper_leaf() -> None:
    root = build_station_bst()

    updated = bst_insert(root, 55)

    assert bst_contains(updated, 55) is True

    assert inorder_values(updated) == [
        10,
        20,
        30,
        40,
        50,
        55,
        60,
        70,
    ]


def test_bst_insert_duplicate_ignored() -> None:
    root = build_station_bst()

    updated = bst_insert(root, 60)

    assert inorder_values(updated) == [
        10,
        20,
        30,
        40,
        50,
        60,
        70,
    ]


def test_bst_insert_can_build_complete_tree() -> None:
    root = None

    values = [40, 20, 60, 10, 30, 50, 70]

    for value in values:
        root = bst_insert(root, value)

    assert root is not None

    assert inorder_values(root) == [
        10,
        20,
        30,
        40,
        50,
        60,
        70,
    ]

    assert preorder_values(root) == [
        40,
        20,
        10,
        30,
        60,
        50,
        70,
    ]


def test_bst_insert_negative_numbers() -> None:
    root = None

    for value in [0, -10, 10, -20, -5]:
        root = bst_insert(root, value)

    assert root is not None

    assert inorder_values(root) == [-20, -10, -5, 0, 10]


def test_bst_insert_large_number() -> None:
    root = build_station_bst()

    updated = bst_insert(root, 1000)

    assert bst_contains(updated, 1000) is True


def test_bst_insert_many_values() -> None:
    root = None

    values = [50, 25, 75, 10, 30, 60, 90, 5, 15]

    for value in values:
        root = bst_insert(root, value)

    assert root is not None

    assert inorder_values(root) == [
        5,
        10,
        15,
        25,
        30,
        50,
        60,
        75,
        90,
    ]