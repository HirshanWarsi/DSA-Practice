# 4 Sum – Count Quadruplets with Sum

## Difficulty: Medium

## Platform: GeeksForGeeks

## Problem Link
[View Problem](https://www.geeksforgeeks.org/problems/count-quadruplets-with-given-sum/1)

## Solved On
10 Dec 2026 at 12:32 pm

<h2><a href="https://www.geeksforgeeks.org/problems/count-quadruplets-with-given-sum/1">4 Sum – Count Quadruplets with Sum</a></h2><h3>Difficulty Level: Medium</h3><hr><p><span style="font-size: 14pt;">Given an array <strong>arr[]</strong> and an integer <strong>target</strong>, you need to find and return the count of quadruplets such that the index of each element of the&nbsp;</span><span style="font-size: 18.6667px;">quadruplet is unique and the sum of the elements is equal to target.</span><br><br><strong><span style="font-size: 14pt;">Examples:</span></strong></p><pre><span style="font-size: 14pt;"><strong>Input:</strong> arr[] = [1, 5, 3, 1, 2, 10], target = 20</span><br><span style="font-size: 14pt;"><strong>Output:</strong> 1</span><br><span style="font-size: 14pt;"><strong>Explanation:</strong> Only quadruplet satisfying the condition is arr[1] + arr[2] + arr[4] + arr[5] = 5 + 3 + 2 + 10 = 20. Hence, the answer is 1.<br></span></pre><pre><span style="font-size: 14pt;"><strong>Input:</strong> arr[] = [1, 1, 1, 1, 1], target = 4</span><br><span style="font-size: 14pt;"><strong>Output:</strong> 5</span><br><span style="font-size: 14pt;"><strong>Explanation:</strong> Three quadruplets with sum 4 are:</span><br><span style="font-size: 14pt;">arr[0] + arr[1] + arr[2] + arr[3] = 1 + 1 + 1 + 1 = 4</span><br><span style="font-size: 14pt;"><span style="font-size: 14pt;">arr[1] + arr[2] + arr[3] + arr[4] = 1 + 1 + 1 + 1 = 4<br></span><span style="font-size: 18.6667px;">arr[0] + arr[2] + arr[3] + arr[4] = 1 + 1 + 1 + 1 = 4<br>arr[0] + arr[1] + arr[3] + arr[4] = 1 + 1 + 1 + 1 = 4</span><span style="font-size: 14pt;"><br></span><span style="font-size: 18.6667px;">arr[0] + arr[1] + arr[2] + arr[4] = 1 + 1 + 1 + 1 = 4</span></span></pre><pre><span style="font-size: 18.6667px;"><strong>Input: </strong>arr = [4, 3, -13, 3], target = -3<strong>
Output: </strong>1<strong>
Explanation: </strong>There is only 1 quadruplet with sum = -3, that is [4, 3, -13, 3].</span></pre>