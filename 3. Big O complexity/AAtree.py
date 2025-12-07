# -*- coding: utf-8 -*-
"""
Created on Wed Apr 10 09:27:48 2019

@author: Ruud

Based on: https://en.wikipedia.org/wiki/AA_tree

"""

class CNode:
    _sentinel = None # There is only one leaf node object, a sentinel, used for alle leaves
                     # Uses the flyweight design pattern
    def __init__(self, value):
        self._left = CNode._sentinel
        self._right = CNode._sentinel
        self._level = 1
        self._value = value

    def _skew(self):
        if self == CNode._sentinel:
            return CNode._sentinel
        elif self._left._level == self._level:
            result = self._left
            self._left = result._right
            result._right = self
            return result
        else:
            return self

    def _split(self):
        if self == CNode._sentinel:
            return CNode._sentinel
        elif self._level == self._right._level:
            result = self._right
            self._right = result._left
            result._left = self
            result._level += 1
            return result
        else:
            return self

    def _decrease_level(subtree):
        new_level = min(subtree._left._level, subtree._right._level) + 1
        if subtree._level > new_level:
            subtree._level = new_level
            if subtree._right._level > new_level:
                subtree._right._level = new_level

    def _is_leaf(self):
        return self._left == CNode._sentinel and self._right == CNode._sentinel

    @property
    def _predecessor(self):
        # Note: does probably not find predecessor in any case, but sufficient for here (for a child always exists)
        node = self._left
        if node != CNode._sentinel:
            while node._right != CNode._sentinel:
                node = node._right
        return node

    @property
    def _successor(self):
        # Note: does probably not find successor in any case, but sufficient for here (for a child always exists)
        node = self._right
        if node != CNode._sentinel:
            while node._left != CNode._sentinel:
                node = node._left
        return node

    @property
    def value(self):
        return self._value

    def _insert(self, node):
        if self == CNode._sentinel:
            return node
        elif node._value < self._value:
            self._left = self._left._insert(node)
        else: # if node._value >= self._value: # Equal valued nodes are inserted to the right
            self._right = self._right._insert(node)
        result = self._skew()
        result = result._split()
        return result

    def _delete(self, node):
        if node._value > self._value:
            self._right = self._right._delete(node)
            result = self
        elif node._value < self._value:
            self._left = self._left._delete(node)
            result = self
        else:
            if self._is_leaf():
                return CNode._sentinel
            elif self._left == CNode._sentinel:
                result = self._successor
                self._right = self._right._delete(result)
                result._left = self._left
                result._right = self._right
                result._level = self._level
            else:
                result = self._predecessor
                self._left = self._left._delete(result)
                result._left = self._left
                result._right = self._right
                result._level = self._level
        self._decrease_level()
        result = result._skew()
        result._right = result._right._skew()
        result._right._right = result._right._right._skew()
        result = result._split()
        result._right = result._right._split()
        return result

    def _find(self, value):
        if self == CNode._sentinel:
            return self
        else:
            if value < self._value:
                return self._left._find(value)
            elif value > self._value:
                return self._right._find(value)
            else:
                return self

    def is_sentinel(self):
        return False

    # https://www.geeksforgeeks.org/print-binary-tree-2-dimensions/
    def _print_structure(self, space, direction):
        if self != CNode._sentinel:
            # Increase distance between levels
            space += 10
            # Process right child first
            self._right._print_structure(space, "/")
            # Print current node after space
            if direction != "":
                for i in range(10, space - 5):
                    print(end = " ")
                print(end = direction + "    ")
            print(self._value)
            # Process left child
            self._left._print_structure(space, "\\")


class CSentinelNode(CNode):
    def __init__(self):
        self._left = None
        self._right = None
        self._level = 0
        self._value = None # Sentinel has no value

    def is_sentinel(self):
        return True


# CAATree must alway be instantiated before any CNode!
class CAATree:
    def __init__(self):
        if CNode._sentinel == None:
            CNode._sentinel = CSentinelNode() # Lazy initialisation
        self._root = CNode._sentinel

    def insert(self, node): # Inserts a new node into the tree
        self._root = self._root._insert(node)

    def delete(self, node): # Deletes the given node from the tree
        self._root = self._root._delete(node)

    def find(self, value): # Searches for a given value in the tree
        return self._root._find(value)

    def print_structure(self): # Prints a semi graphical image of the tree structure
        self._root._print_structure(0, "")



## Example code 1, examine the search timing of a large tree
## =========================================================
# print("\nExample 1\n=========")
# tree = CAATree()
# for i in range(101):
#     tree.insert(CNode(i))

# def test(): # The duration of this function is measured
#     tree.find(100)

# import timeit
# time = timeit.timeit("test()", setup="from __main__ import test", number=1000000)
# print("Execution time = %.2f μs" % time)

# Example code 2, use words as value to create a dictionary
# =========================================================
# print("\nExample 2\n=========")
# class CDictionaryNode(CNode):
#     def __init__(self, value, meaning):
#         super().__init__(value)
#         self._meaning = meaning

#     @property
#     def meaning(self):
#         return self._meaning

# tree = CAATree()
# # For examples, see: https://moeilijkewoorden.org/moeilijke-woorden-met-betekenis/
# tree.insert(CDictionaryNode("accuraat",        "zeer nauwkeurig"))
# tree.insert(CDictionaryNode("baliekluiver",    "nietsnut"))
# tree.insert(CDictionaryNode("eidetiek",        "het inbeelden"))
# tree.insert(CDictionaryNode("frugaal",         "somber, matig"))
# tree.insert(CDictionaryNode("hautain",         "hooghartig"))
# tree.insert(CDictionaryNode("idiosyncratisch", "met een eigen, afwijkend karakter"))
# tree.insert(CDictionaryNode("jobstijding",     "ongeluksbericht"))
# tree.insert(CDictionaryNode("myopie",          "bijziendheid"))
# tree.insert(CDictionaryNode("palpatie",        "betasting (voor bv onderzoek)"))
# tree.insert(CDictionaryNode("rotrombine",      "bloedstollingsfactor"))
# tree.insert(CDictionaryNode("zotisch",         "het leven betreffend"))

# tree.print_structure()
# print()

# def explain(word): # Print the given word with its meaning
#     node = tree.find(word)
#     if node.is_sentinel():
#         print("%-20s = [ --- meaning unknown --- ]" % word) # Word not in tree
#     else:
#         print("%-20s = %s" % (word, node.meaning))

# explain("myopie")
# explain("rotrombine")
# explain("xantippe")
