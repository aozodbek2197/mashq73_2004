# 1-mashq
def wildcard_matching(s, p):
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(1, n + 1):
        if p[j-1] == '*':
            dp[0][j] = dp[0][j-1]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j-1] == '*':
                dp[i][j] = dp[i][j-1] or dp[i-1][j]
            elif p[j-1] in {s[i-1], '?'}:
                dp[i][j] = dp[i-1][j-1]
    return dp[m][n]

print(wildcard_matching("adceb", "*a*b"))
# 2-mashq
def minimum_window_substring(s, t):
    from collections import Counter
    if not t or not s: return ""
    dict_t = Counter(t)
    required = len(dict_t)
    l, r = 0, 0
    formed = 0
    window_counts = {}
    ans = float("inf"), None, None
    while r < len(s):
        character = s[r]
        window_counts[character] = window_counts.get(character, 0) + 1
        if character in dict_t and window_counts[character] == dict_t[character]:
            formed += 1
        while l <= r and formed == required:
            character = s[l]
            if r - l + 1 < ans[0]:
                ans = r - l + 1, l, r
            window_counts[character] -= 1
            if character in dict_t and window_counts[character] < dict_t[character]:
                formed -= 1
            l += 1
        r += 1
    return "" if ans[0] == float("inf") else s[ans[1]: ans[2] + 1]

print(minimum_window_substring("ADOBECODEBANC", "ABC"))
# 3-mashq
def serialize_deserialize_binary_tree():
    class Codec:
        def serialize(self, root):
            def helper(node):
                if not node:
                    vals.append("null")
                    return
                vals.append(str(node.val))
                helper(node.left)
                helper(node.right)
            vals = []
            helper(root)
            return ",".join(vals)
        
        def deserialize(self, data):
            def helper():
                val = next(vals)
                if val == "null":
                    return None
                node = TreeNode(int(val))
                node.left = helper()
                node.right = helper()
                return node
            vals = iter(data.split(","))
            return helper()
    return Codec()
