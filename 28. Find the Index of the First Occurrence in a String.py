class Solution(object):
    def strStr(self, haystack, needle):
        char1 = list(haystack)
        char2 = list(needle)

        for i in range(len(char1)):
            if char1[i] == char2[0]:
                j = 0

                while j < len(char2) and i + j < len(char1):
                    if char1[i + j] != char2[j]:
                        break
                    j += 1

                if j == len(char2):
                    return i

        return -1