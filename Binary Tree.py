class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self,data):
        new_node = Node(data)
        if self.root is None:
            self.root = new_node
        else:
            current = self.root
            while True:
                if data < current.data:
                    if current.left is None:
                        current.left = new_node
                        break
                    else:
                        current = current.left
                elif data > current.data:
                    if current.right is None:
                        current.right = new_node
                        break
                    else:
                        current = current.right

    def inorder_traversal(self,node):
        if node is None:
            self.inorder_traversal(node.left)
            print(node.data, end= " ")
            self.inorder_traversal(node.right)

tree = BinaryTree()

tree.insert(4)
tree.insert(2)
tree.insert(5)
tree.insert(1)
tree.insert(3)

print("In-order Traversal:")
tree.inorder_traversal(tree.root)
