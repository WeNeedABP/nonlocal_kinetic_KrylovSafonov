# The maximal moment range for a single tagged reset

Date: 2026-10-26. Author: /root/independent_route.
Status: elementary companion calculation, author checked; separate audit pending.
This extends the moment calculation in sharp_single_reset_likelihood_20261026.md
and supplies no additional geometric overlap or target regularity.

## RMP1. Exact bound above the second moment

Use exactly the actual marked one-tag laws and stopping convention of RLM1.
Fix beta>=1 and M>0. Define

    d_beta(M)=1+beta-[(1+M)^beta-1]/M.

If d_beta(M)>0, then

    E_P R_T^(1+beta)=E_Q R_T^beta
                 <=(1+M)^beta/d_beta(M).                (RMP1.1)

At beta=1 this is the sharp bound 1+M.

To prove this, let W=1_no_tag R^beta as in RLM2. Its killed Q-drift
at a ratio r>0 is

    -R^beta j d_beta(r),

with the continuous extension d_beta(0)=1. Since beta>=1, the secant
[(1+r)^beta-1]/r is nondecreasing in r; hence
d_beta(r)>=d_beta(M)>0 for 0<=r<=M.
The tag payout factor (1+r)^beta is at most (1+M)^beta.
Thus the same stopped identity gives

    E_Q W_T+d_beta(M) E_Q int 1_no_tag J R_-^beta <=1,

and the tag payout is bounded by (1+M)^beta times the displayed integral.
The ratio (1+M)^beta/d_beta(M) is at least one because d_beta(M)<=1
for beta>=1. Combining survival and tag terms proves (RMP1.1).
All localization uses the bounded-rate, bounded-ratio construction of RLM1;
for any finite p the initial crude bound follows from
int[(1+r)^p-1-pr]K<=C_(p,M) int j.

## RMP2. Sharp threshold and exact constant-rate law

For the constant-rate model K=J/M, j=J in RLM3, the exact formula is

    E_P R_T^(1+beta)
      =exp(-d_beta(M)JT)
       +(1+M)^beta [1-exp(-d_beta(M)JT)]/d_beta(M),       (RMP2.1)

when d_beta(M) differs from zero. At d_beta(M)=0 the value is
1+(1+M)^beta JT. This follows by summing the untagged Poisson jumps
while the independent tag clock has rate J.

If d_beta(M)>0, letting JT tend to infinity attains the right side
of (RMP1.1), so that universal constant is sharp. If d_beta(M)<=0,
the moment diverges as JT tends to infinity. Therefore no uniform
one-tag bound independent of active duration or total hazard can
hold at that exponent in the general bounded-ratio class.

There is a unique beta_*(M)>1 solving

    (1+M)^beta=1+(1+beta)M.                              (RMP2.2)

Indeed the strictly convex function
F(beta)=(1+M)^beta-1-(1+beta)M is negative at beta=1,
tends to infinity, and has strictly increasing derivative.
The permissible above-second-moment range is
1<=beta<beta_*(M). Together with RLM2, this identifies the exact
uniform moment threshold q_*(M)=1+beta_*(M).

For large M,

    beta_*(M)=1+[log 2+o(1)]/log M,

so q_*(M) approaches 2 from above. A very large jump-rate ratio
does not permit a fixed higher uniform moment, even with only one tag.

## RMP3. Consequences and limit of the improvement

For N sequential stages with deterministic ratio bounds M_k, a common
beta>=1 satisfying d_beta(M_k)>0 yields

    E_P R_T^(1+beta)
       <=product_k [(1+M_k)^beta/d_beta(M_k)].

This is proved by the same conditional backward induction as RLM4.
It may improve the power of an original bounded rare event when every
M_k is uniformly small. For stages whose ratios grow like a negative
power of a strip width, the largest permitted beta converges to one;
the second-moment transfer remains the robust scale-uniform conclusion.

No linear unconditioned transfer of arbitrary rare bounded events follows
from these moment bounds. The capped-record linear statement RLM6 is a
different conclusion and deliberately discards a controlled amount of
actual Q mass.

