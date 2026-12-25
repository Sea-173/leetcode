"""
给定两个字符串形式的非负整数 num1 和num2 ，计算它们的和并同样以字符串形式返回。

你不能使用任何內建的用于处理大整数的库（比如 BigInteger）， 也不能直接将输入的字符串转换为整数形式。
"""

class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        cur = 1
        num1 = num1[::-1]
        num2 = num2[::-1]
        up = 0
        len1 = len(num1)
        len2 = len(num2)
        ans = ""

        for i in range(max(len1, len2)):
            if i >= len1:
                count1 = 0
            else:
                count1 = int(num1[i])

            if i >= len2:
                count2 = 0
            else:
                count2 = int(num2[i])

            count = count1 + count2
            if up:
                count += 1
            up = 1 if count >= 10 else 0
            ans += str(count-10*up)
            cur *= 10
        if up == 1:
            ans += "1"
        return ans[::-1]