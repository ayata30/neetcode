class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}
        
        for i in range(len(nums)):
            complement = target - nums[i]
 # target = 7 - 3 = 4 would be  complement 

            if complement in seen:
                # queestion asks for indices not an actual number 
                return [seen[complement], i] 

                #storing the wrong dictionary structure -- we need number: index 
            seen[nums[i]] = i

        





        

        '''
        Read the problem and explain it in your own words.
Write down an example and manually trace it.
Think of a brute-force solution.
Identify whether a data structure or pattern improves it.
Write the Python solution yourself.
Test edge cases.
Explain time and space complexity.
[2:23 PM]
Why did you choose this approach?
What is the time complexity?
What is the space complexity?
What happens with an empty input?
Can you optimize your solution?
'''

        
        