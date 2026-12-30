class Solution:
    def numberOfSteps(self, num: int) -> int:
        count = 0
        temp = num
        while True:
            if temp == 0:
                break
            if temp % 2 == 0:
                temp = temp // 2
            else:
                temp = temp - 1
            count += 1
        return count

            