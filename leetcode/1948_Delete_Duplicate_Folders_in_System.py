# Due to a bug, there are many duplicate folders in a file system. You are given a 2D array paths, where paths[i] is an array representing an absolute path to the ith folder in the file system.

# For example, ["one", "two", "three"] represents the path "/one/two/three".
# Two folders (not necessarily on the same level) are identical if they contain the same non-empty set of identical subfolders and underlying subfolder structure. The folders do not need to be at the root level to be identical. If two or more folders are identical, then mark the folders as well as all their subfolders.

# For example, folders "/a" and "/b" in the file structure below are identical. They (as well as their subfolders) should all be marked:
# /a
# /a/x
# /a/x/y
# /a/z
# /b
# /b/x
# /b/x/y
# /b/z
# However, if the file structure also included the path "/b/w", then the folders "/a" and "/b" would not be identical. Note that "/a/x" and "/b/x" would still be considered identical even with the added folder.
# Once all the identical folders and their subfolders have been marked, the file system will delete all of them. The file system only runs the deletion once, so any folders that become identical after the initial deletion are not deleted.

# Return the 2D array ans containing the paths of the remaining folders after deleting all the marked folders. The paths may be returned in any order.



# Example 1:


# Input: paths = [["a"],["c"],["d"],["a","b"],["c","b"],["d","a"]]
# Output: [["d"],["d","a"]]
# Explanation: The file structure is as shown.
# Folders "/a" and "/c" (and their subfolders) are marked for deletion because they both contain an empty
# folder named "b".
# Example 2:


# Input: paths = [["a"],["c"],["a","b"],["c","b"],["a","b","x"],["a","b","x","y"],["w"],["w","y"]]
# Output: [["c"],["c","b"],["a"],["a","b"]]
# Explanation: The file structure is as shown.
# Folders "/a/b/x" and "/w" (and their subfolders) are marked for deletion because they both contain an empty folder named "y".
# Note that folders "/a" and "/c" are identical after the deletion, but they are not deleted because they were not marked beforehand.
# Example 3:


# Input: paths = [["a","b"],["c","d"],["c"],["a"]]
# Output: [["c"],["c","d"],["a"],["a","b"]]
# Explanation: All folders are unique in the file system.
# Note that the returned array can be in a different order as the order does not matter.


# Constraints:

# 1 <= paths.length <= 2 * 104
# 1 <= paths[i].length <= 500
# 1 <= paths[i][j].length <= 10
# 1 <= sum(paths[i][j].length) <= 2 * 105
# path[i][j] consists of lowercase English letters.
# No two paths lead to the same folder.
# For any folder not at the root level, its parent folder will also be in the input.
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# ### 1. Brute Force Approach

Repeated subtree comparison — conceptually brute force, not recommended for the given constraints.

python

```python

class Solution:
    def deleteDuplicateFolder(self, paths: List[List[str]]) -> List[List[str]]:
        class Node:
            def __init__(self):
                self.children = {}

        root = Node()

        for path in paths:
            node = root
            for folder in path:
                if folder not in node.children:
                    node.children[folder] = Node()
                node = node.children[folder]

        def serialize(node):
            return tuple(
                (name, serialize(child))
                for name, child in sorted(node.children.items())
            )

        def find_duplicates(node):
            signatures = {}

            for child in node.children.values():
                sig = serialize(child)
                signatures.setdefault(sig, []).append(child)

            duplicates = set()

            for sig, nodes in signatures.items():
                if sig and len(nodes) > 1:
                    for child in nodes:
                        duplicates.add(id(child))

            return duplicates

        duplicate_ids = set()

        def collect(node):
            signatures = {}

            for child in node.children.values():
                sig = serialize(child)
                signatures.setdefault(sig, []).append(child)

            for sig, nodes in signatures.items():
                if sig and len(nodes) > 1:
                    for child in nodes:
                        duplicate_ids.add(id(child))

            for child in node.children.values():
                collect(child)

        collect(root)

        ans = []

        def dfs(node, path):
            for name, child in node.children.items():
                if id(child) in duplicate_ids:
                    continue

                new_path = path + [name]
                ans.append(new_path)
                dfs(child, new_path)

        dfs(root, [])
        return ans
```

Time Complexity: O(N² × H) or worse due to repeated serialization.

Space Complexity: O(N × H)

### 2. Optimal Approach (Trie + Postorder DFS + Hashing)

Optimalpython

```python

class Solution:
    def deleteDuplicateFolder(self, paths: List[List[str]]) -> List[List[str]]:
        class Node:
            def __init__(self):
                self.children = {}
                self.serial = ""

        root = Node()
        count = {}

        # Build Trie
        for path in paths:
            node = root

            for folder in path:
                if folder not in node.children:
                    node.children[folder] = Node()

                node = node.children[folder]

        # Generate subtree serialization
        def serialize(node):
            if not node.children:
                return ""

            parts = []

            for name, child in sorted(node.children.items()):
                child_serial = serialize(child)
                parts.append("(" + name + child_serial + ")")

            node.serial = "".join(parts)

            count[node.serial] = count.get(node.serial, 0) + 1

            return node.serial

        serialize(root)

        ans = []

        # Remove duplicate folders
        def dfs(node, path):
            for name, child in node.children.items():

                if child.serial and count[child.serial] > 1:
                    continue

                new_path = path + [name]
                ans.append(new_path)

                dfs(child, new_path)

        dfs(root, [])

        return ans
```

Time Complexity: O(N log N) approximately, where N is the total number of folders (sorting child names included).

Space Complexity: O(N × H) for the Trie and serialized structures.
