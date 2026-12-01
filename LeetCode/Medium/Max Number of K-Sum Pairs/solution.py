class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        hashmap1 = {}
        hashmap2 = {}
        answer = 0

        for num in nums:
            hashmap1[num] = hashmap1.get(num, 0) + 1

        for num in nums:
            partner = k - num

            if hashmap2.get(num, 0) == 0 and hashmap2.get(partner, 0) == 0:
                if num == partner:
                    ans = hashmap1[num]
                    answer += ans // 2
                else:
                    answer += min(hashmap1.get(num, 0), hashmap1.get(partner, 0))

            hashmap2[num] = 1
            hashmap2[partner] = 1

        return answer