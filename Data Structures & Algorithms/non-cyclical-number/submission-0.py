class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()
        digits = []
        temp = n

        while temp not in visit:
            visit.add(temp)

            #  calculate digits
            while temp > 0:
                digit = temp % 10
                temp = temp // 10
                digits.append(digit)
            
            # true condition
            if sum(digits) == 1:
                return True

            # calculate new number
            digit_sum = 0
            for d in digits:
                digit_sum += d**2
            
            print(f"{digit_sum=}")
            
            # check if new number has already been cycled
            temp = digit_sum
            digits = []

        return False
            
            





'''

gather digits by % 10
can only be 1 at some 1o^n -> 1, 10, 100



'''
        