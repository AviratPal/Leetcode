
class Solution(object):
    def countNodes(self, root):
        if root is None:
            return 0
        def leftHeight(node):
            height = 0
            while node:
                height += 1
                node = node.left
            return height
        def rightHeight(node):
            height = 0
            while node:
                height += 1
                node = node.right
            return height
        lh = leftHeight(root)
        rh = rightHeight(root)
        if lh == rh:
            return (2 ** lh) - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
        