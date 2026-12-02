class Solution:
    def isPalindrome(self, s: str) -> bool:
        # remove non alphanumeric characters
        alnum = [i.lower() for i in s if i.isalnum()]
        for i in range(len(alnum)):
            if not alnum[i] == alnum[::-1][i]:
                return False
        return True
              