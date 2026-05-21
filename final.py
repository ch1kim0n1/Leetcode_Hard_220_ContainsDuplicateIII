class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], indexDiff: int, valueDiff: int) -> bool:
        buckets = {}
        width = valueDiff + 1

        for i, x in enumerate(nums):
            bucket = x // width

            if bucket in buckets:
                return True

            if bucket - 1 in buckets and abs(x - buckets[bucket - 1]) <= valueDiff:
                return True

            if bucket + 1 in buckets and abs(x - buckets[bucket + 1]) <= valueDiff:
                return True

            buckets[bucket] = x

            if i >= indexDiff:
                old_bucket = nums[i - indexDiff] // width
                del buckets[old_bucket]

        return False
