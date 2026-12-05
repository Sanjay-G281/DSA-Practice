class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        result: list[int] = []

        def dfs(node: TreeNode | None) -> None:
            if not node:
                return
            dfs(node.left)          # 1. Visit left subtree
            result.append(node.val) # 2. Visit current node (root)
            dfs(node.right)         # 3. Visit right subtree

        dfs(root)
        return result
