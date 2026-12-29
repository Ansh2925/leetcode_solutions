class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        basket = {}
        maximum = 0
        left = 0
        right = 0

        while right < len(fruits):

            basket[fruits[right]] = basket.get(fruits[right], 0) + 1

            while len(basket) > 2:
                basket[fruits[left]] -= 1

                if basket[fruits[left]] == 0:
                    del basket[fruits[left]]
                left += 1

            maximum = max(maximum, right - left +1)

            right += 1

        return maximum