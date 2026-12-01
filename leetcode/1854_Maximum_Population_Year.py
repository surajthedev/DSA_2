# You are given a 2D integer array logs where each logs[i] = [birthi, deathi] indicates the birth and death years of the ith person.

# The population of some year x is the number of people alive during that year. The ith person is counted in year x's population if x is in the inclusive range [birthi, deathi - 1]. Note that the person is not counted in the year that they die.

# Return the earliest year with the maximum population.



# Example 1:

# Input: logs = [[1993,1999],[2000,2010]]
# Output: 1993
# Explanation: The maximum population is 1, and 1993 is the earliest year with this population.
# Example 2:

# Input: logs = [[1950,1961],[1960,1971],[1970,1981]]
# Output: 1960
# Explanation:
# The maximum population is 2, and it had happened in years 1960 and 1970.
# The earlier year between them is 1960.


# Constraints:

# 1 <= logs.length <= 100
# 1950 <= birthi < deathi <= 2050
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# ### Brute Force Approach

python

```python
class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        max_pop = 0
        ans = 1950

        for year in range(1950, 2051):
            count = 0

            for birth, death in logs:
                if birth <= year < death:
                    count += 1

            if count > max_pop:
                max_pop = count
                ans = year

        return ans
```

### Optimal Approach (Difference Array)

python

```python
class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        population = [0] * 101

        for birth, death in logs:
            population[birth - 1950] += 1
            population[death - 1950] -= 1

        max_pop = 0
        current_pop = 0
        ans = 1950

        for i in range(101):
            current_pop += population[i]

            if current_pop > max_pop:
                max_pop = current_pop
                ans = 1950 + i

        return ans
```
