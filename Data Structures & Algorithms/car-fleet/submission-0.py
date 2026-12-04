class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        positionSpeed = []

        for i in range(len(position)):
            iPosition = position[i]
            iSpeed = speed[i]
            positionSpeed.append([iPosition, iSpeed])

        positionSpeed.sort(key=lambda x: x[0], reverse=True)

        stack = []

        for iPosition, iSpeed in positionSpeed:
            time = (target - iPosition) / iSpeed
            
            if stack and time <= stack[-1]:
                continue
            else:
                stack.append(time)

        return len(stack)