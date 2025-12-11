class Solution(object):
    def gcdOfStrings(self, str1, str2):
        # Check if strings are compatible
        if str1 + str2 != str2 + str1:
            return ""
        
        # Function to compute GCD manually
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a
        
        gcd_len = gcd(len(str1), len(str2))
        return str1[:gcd_len]