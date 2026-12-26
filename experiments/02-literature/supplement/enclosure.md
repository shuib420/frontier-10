# Enclosing the mean with directed rounding

This is an extra calculation by the coordinator. It uses the factor obtained in equation (2) of the blind note, which only uses the first moment and quadratic test. The correction to the lower tail argument does not enter.

Take N = 16,384. Run the survivor recursion from time 1 with unit probability at 1, keeping integer multiples of 10^(-32). At a positive surviving position x at time n, multiply its retained mass by the two exact probabilities (n+x)/(2n+2) down and (n+2−x)/(2n+2) up. Round each result down separately. Drop the mass known to have reached zero. Accumulate all rounding losses and all mass that crosses above position 1,024 in a single error account. Never decrease this account.

Inductively, the retained mass is a coordinatewise lower bound, since all transitions have nonnegative entries. The missing live mass is bounded by the error account at every step since discarding returns can only decrease previously missing mass. The total live mass therefore lies between the retained sum and this sum plus the account. Sum over times 0 to N−1. The [calculation](mean.py) yields [integer bounds](../analysis/mean.txt) implying

$$10.1000 < E[\min(T,16384)] < 10.1001.$$

Equation (2) of the blind note gives E[T] ≤ E[min(T,N)] exp(8/√N). Using exp(1/16) < 16/15 by comparison with a geometric series, we obtain

$$\boxed{10.10 < E[T] < 10.78}.$$

This interval uses a finite recursion plus an infinite-tail inequality. The finite calculation alone supplies no upper bound on the untruncated mean.
