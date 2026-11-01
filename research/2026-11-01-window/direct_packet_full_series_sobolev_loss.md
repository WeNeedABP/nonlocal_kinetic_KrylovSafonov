# A compatible full series loses part of the fixed-order Sobolev range

Date: 2026-11-01. Author: `/root/direct_route`.
Status: actual-law lower bound from one coefficient at each N; independent
audit requested. This is neither an L² counterexample nor a counterexample
to the original kinetic Holder estimate.

Input: the complete compatible construction and fixed-subset proof in
`direct_second_packet_sharpness_audit.md` (SPS). Unlike the abstract PAC
example, the result below retains the exact powers of ONE actual kinetic
Duhamel operator and the same coefficient through all interaction orders.

## FSL1. Statement

Fix d=1, 0<sigma<2, a0>epsilon>0, and a buffered interval [a,b]. Put
p=1+sigma. There is a structural c>0, which can be reduced so that
c epsilon<1/2, and a family of admissible per-mark Fourier-budget
coefficients k_N, such that their actual kinetic laws from the origin
have spatial characteristic f_N(t,xi,0) satisfying

    integral_a^b integral_N^(N+delta_xi) f_N(t,xi,0)^2 dxi dt
       >=C epsilon² N^(-delta_eff),                    (FSL1)

    delta_eff=[1-log_4(1+c²epsilon²)]/(1+sigma)
                         <1/(1+sigma).                 (FSL2)

All constants are independent of N. In particular no bound uniform over
this coefficient class can hold for the full solution in
L²([a,b];H_x^beta) when beta>delta_eff/2. There is a nonempty interval

    delta_eff/2<beta<1/[2(1+sigma)]

in which EVERY FIXED Duhamel correction has the uniform Sobolev bound
proved in FOP, but the full actual solution has no such uniform bound.

This proves a genuine obstruction to summing the fixed-order bounds
without losing any Sobolev exponent. It leaves open full L² occupation,
smaller positive Sobolev exponents, and the original problem.

## FSL2. Make every exact Neumann term nonnegative

Use precisely SPS2's coefficient and initial point mass, changing each
displayed cosine amplitude from +epsilon to -epsilon. Its per-mark
Fourier variation remains epsilon, its values remain in
[a0-epsilon,a0+epsilon], and its finite collection of mark bands permits
the actual-law interlacing construction. Let A_N be the positive Fourier
integral operator obtained by replacing those negative Fourier atoms by
their positive masses. The exact Duhamel operator is T_N=-A_N.

Since the initial characteristic is identically one, the free F0 is a
positive real exponential. The BCS/ODP contraction is
||A_N||_(infinity->infinity)<=q=epsilon/a0<1. Consequently the ACTUAL
characteristic is exactly

    f_N=sum_(r>=0) A_N^r F0,                            (FSL3)

with uniform convergence, and every term is nonnegative at every real
Fourier frequency. Thus the lower bound from any selected compatible
word is also a lower bound for f_N itself. This is an equality from the
actual generator, not a free positive majorant substituted for its law.

## FSL3. All subsets occur for the same coefficient, with uniform constants

The SPS levels are A_j=A_min 4^j, j=0,...,J_N-1, with
A_(J_N-1)<=N^(1/p)/20 maximal. For each outer time cell indexed by k
and each subset E of these levels, place a terminal interval at

    t_k+(sum_(j in E) A_j)/N,

of length 2eta/N, using the same spatial frequency interval
[N,N+delta_xi]. Select the outer writing branch and then the negative
velocity writes in decreasing order of the selected levels.

SPS's estimates are uniform not merely for a separately fixed r but
simultaneously over all subsets at this N:

* Each incoming inner velocity is the remaining level sum plus the same
  bounded endpoint error, hence lies between A_j and (4/3)A_j up to that
  error. Its mark and damping lower bounds are structural constants.
* The SUM of every selected inner flight duration is bounded by
  2 A_min^(-sigma)/(1-4^(-sigma)), independently of the subset size.
  Thus every earlier interaction remains buffered, and the transported
  residual frequency error and the final free-payoff lower bound are
  also independent of the number of selected levels.
* Each mark/time rate-volume product has a structural positive lower
  bound, and each Fourier atom has mass epsilon/2.

Therefore structural c0,c1>0 give, for every subset E at the same N,

    f_N(t,xi,0)>=c0(c1 epsilon)^(|E|+1)                (FSL4)

on its entire output bin. The empty subset is included: the single
outer write leaves both frequencies bounded when t is within eta/N of
t_k, so the buffered free payoff supplies the same lower bound with
no inner flights. Constants can be reduced to absorb c0 into one
structural prefactor and to ensure c1 epsilon<1/2; their independence
of N and subset size is the important point.

Distinct subsets have distinct base-four sums, separated by at least
A_min. Their largest possible sum is at most
(4/3)A_(J_N-1)<=N^(1/p)/15. Hence all subset bins are disjoint within
a cell and lie in a neighborhood of width H/10, where H=N^(-sigma/p).
Different outer-cell centers are separated by 4H. There are at least
C H^(-1) such cells. The construction's single coefficient supplies
every one of these words; no frequency or amplitude is reselected for
an output bin.

## FSL4. Sum the squared lower bounds across disjoint bins

There are binomial(J_N,k) subsets of size k. Integrating the square of
FSL4 over their disjoint time bins and the common frequency interval gives

    integral_a^b integral_N^(N+delta_xi) f_N²
      >=C H^(-1) N^(-1) epsilon²
                       sum_(k=0)^(J_N) binomial(J_N,k)(c1epsilon)^(2k)
      =C epsilon² N^(-1/p)(1+c1²epsilon²)^(J_N).        (FSL5)

This is a binomial sum over DISJOINT output bins. It neither interchanges
unjustified signed series nor adds incompatible pointwise optima. The
actual nonnegative series FSL3 justifies each individual lower bound.

By maximality of J_N,

    J_N >= (log N)/(p log 4)-C_(A_min).

Substituting this into FSL5 proves FSL1--FSL2, after renaming c1 as c
and absorbing its fixed lower-order factor in C. The H_x^beta Fourier
weight on this interval is comparable to N^(2beta). Whenever
2beta>delta_eff the resulting uniform norm lower bound tends to infinity
with N, proving the claimed failure of a uniform Sobolev estimate.

## FSL5. Limits of the conclusion

Because c epsilon<1/2, delta_eff remains positive. The lower bounds
therefore do not show failure of L² occupation, much less singular
occupation. They also say nothing against a contrast-dependent positive
Sobolev exponent below delta_eff/2. The coefficient has one spatial
writing frequency and many velocity levels; it remains compatible with
the repository's bounded-copy L² occupation theorem.

The concrete lesson for the summation problem is narrower: even the
same-generator powers, with a positive full Fourier series, can convert
the fixed-order logarithmic factors into a smaller power of frequency.
Any uniform full-series theorem must account for this exponent loss or
use a weaker conclusion. The much cruder factorial upper majorant still
does not determine the optimal full-series exponent.
