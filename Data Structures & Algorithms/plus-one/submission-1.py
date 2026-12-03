class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        for i in range(len(digits)-1,-1, -1):
            new_val = digits[i] + carry

            if digits[i] + carry >= 10:
                digits[i] = 0
                carry = 1
            else:
                digits[i] = new_val
                carry = 0
        
        return digits if not carry else [carry] + digits





'''

1. recreate it and then add 1, 
then put it back into arr form 

2. iterate backwards if greater than 10 
then carry 1,

'''
        