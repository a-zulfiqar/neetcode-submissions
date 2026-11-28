class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        tDict = {}
        sDict = {}
        for letter in t:
            tDict[letter] = tDict.get(letter, 0) + 1
            sDict[letter] = 0

        goal = len(tDict)
        tracker = [[-1, -1], float('inf')]
        leftPointer = 0

        for rightPointer, rightLetter in enumerate(s):
            if rightLetter in tDict:
                sDict[rightLetter] += 1
                if sDict[rightLetter] == tDict[rightLetter]:
                    goal -= 1

            while goal == 0 and leftPointer <= rightPointer:
                if rightPointer - leftPointer < tracker[1]:
                    tracker[0][0] = leftPointer
                    tracker[0][1] = rightPointer
                    tracker[1] = rightPointer - leftPointer

                leftLetter = s[leftPointer]
                if leftLetter in tDict:
                    if sDict[leftLetter] == tDict[leftLetter]:
                        goal += 1
                    sDict[leftLetter] -= 1

                leftPointer += 1

        if tracker[0][0] == -1:
            return ""

        outputList = []
        for i in range(tracker[0][0], tracker[0][1] + 1):
            outputList.append(s[i])
        return "".join(outputList)

