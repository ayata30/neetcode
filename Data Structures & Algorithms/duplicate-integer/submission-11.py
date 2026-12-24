class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        #set cecks to see i any duplcaites exist 

        seen = set()


        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False


    

       
            

        #given an array return true if any value appera more than onc3 in array y or re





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


        