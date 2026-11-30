class Solution:
    def validPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1

        while i < j:
            if s[i] != s[j]:
                skpl = s[i+1:j+1]  # Skip left character
                skpr = s[i:j]       # Skip right character

                return skpl == skpl[::-1] or skpr == skpr[::-1]

            i += 1
            j -= 1

        return True