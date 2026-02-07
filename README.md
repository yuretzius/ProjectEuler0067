# ProjectEuler0067
My work on

[problem #67 of projecteuler.net](https://projecteuler.net/problem=67):

Maximum Path Sum II

By starting at the top of the triangle below and moving to adjacent numbers on the row below, the maximum total from top to bottom is $23$.

**3**<br>
**7** 4<br>
2 **4** 6<br>
8 5 **9** 3<br>

That is, $3 + 7 + 4 + 9 = 23$.

Find the maximum total from top to bottom in [0067_triangle.txt](https://github.com/yuretzius/ProjectEuler0067/blob/main/0067_triangle.txt), a 15K text file containing a triangle with one-hundred rows.

**NOTE:** This is a much more difficult version of [Problem 18](https://github.com/yuretzius/ProjectEuler0018). It is not possible to try every route to solve this problem, as there are $2^{99}$ altogether! If you could check one trillion ($10^{12}$) routes every second it would take over twenty billion years to check them all. There is an efficient algorithm to solve it. ;o)

Completed on Thu, 25 Feb 2021, 14:50

#######################################################################################
Please note: Project Euler's policy allows publication of solutions for the first 100 problems,
that's why I am sharing my work here for reference and educational purposes.
#######################################################################################

This is the same solution as in [Problem 18](https://github.com/yuretzius/ProjectEuler0018), only with different input.

As noted above, trying the paths from top to bottom is extremely inefficient here. But if we go *from the bottom to the top* in the way of dynamic programming,
the task becomes very simple. And since it does not matter in what order we add the numbers, the answer is the same. Let's see how it is done using the example triangle:

3<br>
7 4<br>
2 4 6<br>
8 5 9 3<br>

Assume we are already at the line before the last. If we are at $2$, we have to choose between $8$ and $5$, and the maximum choice is $8$, so we can record $8 + 2 = 10$.
At $4$ we choose between $5$ and $9$, and the larger choice is $9$, so we record $9 + 4 = 13$. Finally, at $6$ we choose between $9$ and $3$, the larger choice is $9$, so
we record $9 + 6 = 15$. We write the answers as a new, smaller triangle:

03<br>
07 04<br>
10 13 15<br>  

Repeating the same logic starting at the next row, we get the next iteration:

03<br>
20 19<br>

Finally, from the top we have to choose only one of two numbers, the maximum is $20$, so the answer is $23$. The triangle "collapsed" into the maximal path automatically.

An implementation of this algorithm takes just a couple of lines with two enclosed cycles.


