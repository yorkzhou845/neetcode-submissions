class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []#holds fleets. beginnign is the closest to the target
        cars = sorted(zip(position, speed), key = lambda x: x[0], reverse = True)#want the closest first so in descending
        for p, s in cars:
            time = (target - p) / s
            if not stack:
                stack.append(time)
            elif stack[-1] >= time:#if a car in front of the current will take >= time then you, then you will be stuck and will become a fleet
                continue
            else:
                stack.append(time)
        return len(stack)
            