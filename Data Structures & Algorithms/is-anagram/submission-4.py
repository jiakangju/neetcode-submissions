class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap1 = {}
        hashmap2 = {}
        for letter in s:
            if letter not in hashmap1:
                hashmap1[letter] = 1
            else:
                hashmap1[letter] += 1
        for letter in t:
            if letter not in hashmap2:
                hashmap2[letter] = 1
            else:
                hashmap2[letter] += 1
        for key, val in hashmap1.items():
            if key in hashmap2:
                if hashmap2[key] != val:
                    return False
            else:
                return False
        
        for key, val in hashmap2.items():
            if key in hashmap1:
                if hashmap1[key] != val:
                    return False
            else:
                return False

        return True