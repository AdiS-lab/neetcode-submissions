class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        return str(self.conv(num1) * self.conv(num2))


    def conv(self, string):
        digits = []
        for ch in string[::-1]:
            match ch:
                case "0": digits.append(0)
                case "1": digits.append(1)
                case "2": digits.append(2)
                case "3": digits.append(3)
                case "4": digits.append(4)
                case "5": digits.append(5)
                case "6": digits.append(6)
                case "7": digits.append(7)
                case "8": digits.append(8)
                case "9": digits.append(9)

        digit_sum = 0
        for i, digit in enumerate(digits):
            digit_sum += digit * (10**i)
        
        return digit_sum



'''

1. take the ascii input and use that to find the number
2. switch case for 10 digits and then rebuild integer

'''