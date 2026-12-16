class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        newList = list(dict.fromkeys(nums))
        return (len(newList) != len(nums))

        