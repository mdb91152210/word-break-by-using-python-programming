def WordBreak(s: str, wordDict: list[str]) -> bool:
    Wordset = set(wordDict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in Wordset:
                dp[i] = True
                break
    return dp[n]
s1 = "mohamedbilal"
dict1 = ["mohamed", "bilal"]
print(f"can '{s1}' be segmented? : {WordBreak(s1, dict1)}")

