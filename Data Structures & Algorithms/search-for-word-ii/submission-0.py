class Node:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie: 
    def __init__(self):
        self.storage = Node()
    
    def addWord(self, w: str) -> None:
        cur = self.storage
        for ch in w:
            if ch not in cur.children:
                cur.children[ch] = Node()
            cur = cur.children[ch]

        cur.end = True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        for w in words:
            trie.addWord(w)
        
        ROWS, COLS = len(board), len(board[0])
        res = []

        def dfs(r, c, node, w):
            ch = board[r][c]
            if ch not in node.children:
                return
            node = node.children[ch]
            w += ch
            if node.end:
                res.append(w)
                node.end = False          # avoids duplicate results
            board[r][c] = '#'             # mark visited for THIS path only
            for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    dfs(nr, nc, node, w)
            board[r][c] = ch              # unmark (backtrack)

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, trie.storage, '')
        
        return res






'''

1. create a trie from words
2. search if curr in trie
3. move layer down for those that match continue down layer until none match


'''