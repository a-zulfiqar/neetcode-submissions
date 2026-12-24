class TimeMap:

    def __init__(self):
        self.map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        l = 0
        r = len(self.map[key]) - 1
        targetI = -1
        minDiff = -1

        # [1, 4, 5, 7, 8, 11, 17] timestamp = 6

        while l <= r:
            m = (l + r) // 2

            diff = timestamp - self.map[key][m][1]

            if diff == 0:
                return self.map[key][m][0]

            if diff > 0:
                if diff < minDiff or minDiff == -1:
                    targetI = m
                    minDiff = diff

                l = m + 1
            else:
                r = m - 1

        if targetI >= 0:
            return self.map[key][targetI][0]
        else:
            return ""
            


        
