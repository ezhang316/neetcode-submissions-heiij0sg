"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        link = {}

        def create_nodes(cur):
            if cur in link:
                return link[cur]
            
            if cur is None:
                return None
            
            new_node = Node(cur.val)
            link[cur] = new_node
            new_node.next = create_nodes(cur.next)
            new_node.random = create_nodes(cur.random)


            return new_node

        return create_nodes(head)