# 5.1.0 Process-Screening Simulation Results

Runs per cell: 200.

## Confusion matrix

| true_class | noise | persistence | structure | unidentified | total |
| --- | --- | --- | --- | --- | --- |
| noise | 4061 | 0 | 139 | 0 | 4200 |
| persistence | 4 | 1539 | 257 | 0 | 1800 |
| structure | 28 | 117 | 5255 | 0 | 5400 |

## Precision and recall by route class

| class | precision | recall | f1 | tp | fp | fn |
| --- | --- | --- | --- | --- | --- | --- |
| noise | 0.992 | 0.967 | 0.979 | 4061 | 32 | 139 |
| persistence | 0.929 | 0.855 | 0.891 | 1539 | 117 | 261 |
| structure | 0.930 | 0.973 | 0.951 | 5255 | 396 | 145 |
