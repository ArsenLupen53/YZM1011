"""
Task 15 – Charts with matplotlib:
Given a list of scores, write draw_charts(scores), which saves two charts as PNG files:
1. pass_fail.png: a bar chart of how many scores pass (at least 60) and how many fail
2. score_hist.png: a histogram of the scores with the bins 0, 20, 40, 60, 80, 100
Give both charts a title and axis labels, and call plt.close() after saving each one.
Return the number of passing and failing scores as a tuple.
Then write one sentence as a comment: what does the histogram show that the bar chart hides?

Expected output:
(5, 5)
"""

import matplotlib.pyplot as plt


def draw_charts(scores):
    # TODO: write your solution here
    pass


print(draw_charts([35, 58, 59, 60, 62, 71, 88, 95, 15, 59]))
