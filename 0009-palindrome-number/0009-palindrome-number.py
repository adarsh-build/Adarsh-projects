class Solution(object):
    def isPalindrome(self, x):
        if x<0:
            return False

        og=x
        rev=0

        while x:
            rev=(rev*10)+(x%10)
            x=x/10

        return rev==og
        