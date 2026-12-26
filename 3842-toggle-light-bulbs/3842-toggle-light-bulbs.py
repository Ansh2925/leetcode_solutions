class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = []

        for bulb in bulbs:
            if bulb in res:
                res.remove(bulb)
            else:
                res.append(bulb)

        return sorted(res)