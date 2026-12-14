# Applying the decoder to the exact problem

**APC-CLB, v1.** Combine [APC1](axis_packet_coding.md), blob
cd6efd1ac0b4c1e8e121175a218548c3f340e942, with
[CLB39](classical_counterexample_transfer.md), blob
ffb24892867f9b277eb879d4b9c44ed1259a8a8d. The two notes use forward
flight with the same sign. Here $\theta$ in APC1 is a tolerance, not
the ellipticity ratio from other notes.

Take $d=64$, $s=1/20000$, one sufficiently large integer $b$
as in APC1 with $c_\lambda<1/8$, $\lambda=b^{-512B}$,
$B=10^8$, and $\Lambda=\lambda+C(b)$ with the uniform multiplier
bound in APC1. Fix these numbers before sending $n$ to infinity.
Set $\delta_n=b^{-.001n}$, $t_n=b^{-.002n}$ and use CLB39's
deterministic starts. The expected variation in APC1 (4) bounds
the early hit probability by $3C(b)t_n/\delta_n=o(1)$. Condition
on a common design. The compensators (1) of CLB39 have excess
$a^i_t(w)=|w|^{d+\sigma}p_i(t,Z_{t-},w)$. They satisfy the
fixed uniform bound and rate $M_n=C(b)b^n$. By Tonelli the sum
over both laws of the two decoding errors in CLB39 (2), including
the factor $M_n$ for the integrated error, has expectation at most
$2(1+M_n)b^{-1.02 n}=o(1)$. Select one design per $n$ with error
at most twice that bound. No pathwise assertion at every time is used.

To apply the annular version of CLB39 use $A_n=\{r_n^2\le|w|\le1\}$
with APC1's $r_n=b^{-Pn}$. Do **not** change either auxiliary law.
The density sum from APC1 Section 2 is at most
$C(b)r_n^{-d-\sigma}$ even at the origin. Consequently the rate
outside $A_n$ of the extra jumps is at most
$C(b)r_n^{d-\sigma}=o(1)$. Truncate the excess in the projection
and smoothing only. In the stopped formula the ignored integral,
with $|\Delta U|\le1$, has this same vanishing bound. The baseline
large jumps are separately paid at cost $c_\lambda$ in CLB39.
All assumptions for that comparison now hold. Thus the sequence
of bounded classical solutions given by CLB39 at this fixed tuple
violates the requested estimate for every exponent in $(0,1)$.
