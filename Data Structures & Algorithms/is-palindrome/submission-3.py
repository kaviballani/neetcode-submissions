class Solution:
    def isPalindrome(self, s: str) -> bool:
        sea = list(s)

        sea = []
        for c in s:
            if c.isalnum():
                sea.append(c.lower())
        #please do not remove items from a list while you are looping through it
        # it's not going to work
        # just don't do it

        r = len(sea)   
        for i in range(len(sea) // 2):
            l = i
            r -= 1
            if sea[l] != sea[r]:
                return False
        return True






# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         # remove non alphanumeric characters
#         alnum = [i.lower() for i in s if i.isalnum()]
#         for i in range(len(alnum)):
#             if not alnum[i] == alnum[::-1][i]:
#                 return False
#         return True
              