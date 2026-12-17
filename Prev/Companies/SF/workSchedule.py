"""
Work Schedule

An employee has to work exactly as many hours as they are told to each week, scheduling no more than a 
given daily maximum number of hours. On some days, the number of hours worked wil be given. 
The employee gets to choose the remainder of their schedule, within the given limits.
A completed schedule consists of exactly 7 digits in the range 0 to 8 that represent each day's work hours.
A pattern string similar to the schedule is given, but some of its digits are replaced by a   
question mark. ? (ascii 63 decimal), Given a maximum number of hours that can be worked in a day, 
replace the question marks with digits so that the sum of the scheduled hours is exactiy the hours that must be 
worked in a week.
Determine all possible work schedules that meet the requirements and return them as a list of strings, sorted ascending

Example
pattern='08??840'
work_hours=24
day_hours=4

There are two days on which they must work 24 -20 = 4 more hours for the week. 
All of the possible schedules are listed below:

0804840
0813840
0822840
0831840
0840840

Function Description
Complete the function findSchedules in the editor below.
findSchedules has the following parameter(s):
    int work hours: the hours that must be worked in the week
    int day hours: the maximum hours that may be worked in a day
    int pattern: the partially completed schedule

Returns:
    string arr[]: represents all possible valid schedules (must be ordered lexicographically ascending)
"""

from typing import List

def findSchedules(work_hours: int, day_hours: int, pattern: str) -> List[str]:
    # Length of the pattern
    n = len(pattern)

    # Fixed hours in the pattern
    fixed_hours = sum(int(c) for c in pattern if c != '?')

    # if the fixed hours are greater than the work hours, return 0
    if fixed_hours > work_hours:
        return 0
    
    # remaining hours to be filled by "?"
    target_hours = work_hours - fixed_hours

    # dp table where dp[i][j] means the number of ways to 
    # have j hours in the first i days
    dp = [[0] * (target_hours + 1) for _ in range(n + 1)]
    dp[0][0] = 1 # there is one way to have 0 hours at the beginning

    # fill the dp table
    for i in range(n):
        # fixed hours for the day or "?" (which means we can vary it)
        if pattern[i] != '?':
            fixed_day_hours = int(pattern[i])
            for j in range(target_hours + 1):
                if dp[i][j] > 0 and j + fixed_day_hours <= target_hours:
                    dp[i+1][j+fixed_day_hours] += dp[i][j]
        
        else:
            # "?" case: try all possible hours from 0 up to day_hours
            for hours in range(day_hours + 1):
                if dp[i][j] > 0 and j + hours <= target_hours:
                    dp[i+j][j+hours] += dp[i][j]

    # answer is the number of ways to get "target_hours" after 7 days
    return dp[n][target_hours]
         



