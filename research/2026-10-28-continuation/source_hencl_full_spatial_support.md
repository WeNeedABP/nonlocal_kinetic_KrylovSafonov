# The two-density diagnostic can have full spatial support at every time

Date: 2026-10-28. Author: /root/l1_countertest.
Status: short HTC/HBP strengthening; independent audit requested.
This remains a deterministic finite-variation-velocity diagnostic, not an
actual stable law. Fix any 1<=p<2 as in HTC.

## HFS1. Every component is strictly increasing in the physical space variable

Use the global tiled homeomorphism and F_i(t,x) from HTC5. Their cone
inequalities imply that F_i(t,.) is nondecreasing. It is in fact strictly
increasing at EVERY t.

Suppose F_i(t_0,x_0)=F_i(t_0,x_1) for x_0<x_1. Monotonicity makes the
component constant on that spatial interval. The inequalities
|partial_t F_i|<=B partial_x F_i, valid on every corresponding line by
continuity and Sobolev slicing, imply

    F_i(t_0,x-B|t-t_0|)<=F_i(t,x)
                            <=F_i(t_0,x+B|t-t_0|).

On a sufficiently small open diamond inside the interval, both bounds
equal the same constant. Thus F_i is constant on an open planar set.
But (F_0,F_1) is a homeomorphism, being H composed with an invertible
linear coordinate change. Its image of that open set is open and cannot
be contained in a line. This contradiction proves strict increase.

The bounded displacement from x-t or x+t also gives limits -infinity
and +infinity. Hence each F_i(t,.) is an increasing homeomorphism of R.
No quantitative lower bound on its spatial derivative is inferred.

## HFS2. Replace the compact rank profile by a positive integrable one

In HTC5 take instead

    eta_infinity(r)=1/[pi(1+r^2)],
    Psi_infinity(r)=integral_{-infinity}^r eta_infinity(a)da,
    G_i(t,x)=Psi_infinity(F_i(t,x)).

At every deterministic time these are continuous STRICTLY increasing
probability CDFs. Therefore each tagged spatial marginal is nonatomic
and has full support on R at every time, including the exceptional
times at which it might be singular.

The complete spacetime densities and currents are still

    rho_i=eta_infinity(F_i)(F_i)_x,
    j_i=-eta_infinity(F_i)(F_i)_t.

They remain segregated, satisfy the exact continuity equations, and
obey HTC's uniformly opposite current-speed bounds. On every compact
time interval they belong globally to Lp in (t,x). Indeed the tiled H
has a uniform W^{1,p} norm per unit tile, and for bounded t,
eta_infinity(F_i(t,x))<=C_T/(1+x^2). Summing the resulting cellwise
Lp bounds converges. They also have finite spatial beta moments for
every beta<1, uniformly on a compact time interval.

The explicit quantile paths and the two-sided speed inequalities from
HTC6 are unchanged. Their positions are no longer uniformly bounded
over all initial ranks, but each path remains in a bounded spatial
interval on every compact time interval, with a uniform speed bound.

## HFS3. The BV expected-variation budget still sums over all tiles

If the HBP rank-weighted packing refinement is used, the bounded cadlag
velocity conclusion and finite expected total variation remain valid
for this positive rank profile. Here is the additional summation check.

An image unit tile indexed by integers (m,n) stays that same tile under
H and every intermediate construction. For color zero, its active
rank coordinate belongs to [m,m+1]. On that tile, HBP3.2 may use

    sup_{r in [m,m+1]} eta_infinity(r)

instead of the global sup norm. A physical point has image-preimage
coordinates (x-t,x+t), so on |t|<=T a visited domain tile must satisfy
|n-m|<=2T+2. There are uniformly finitely many possible n for each m.
Consequently the global expected variation is bounded by

    C_T [sum_m sup_{[m,m+1]} eta_infinity]
        [sum_{j,k} epsilon_(j,k)] < infinity.

For color one interchange m and n. The same estimate pays the expected
sup norms of corrections. Thus the almost-sure uniform BV/cadlag
construction is valid without a compact rank cutoff.

## HFS4. Cross-rank changes on every nontrivial time interval

The color-zero quantile path is strictly increasing in physical time,
with speed increments bounded below by c>0. The color-one CDF G_1 is
nondecreasing in time, because (F_1)_t>=0, and is strictly increasing
in space by HFS1--2. Therefore for every s<t and every chosen color-zero
rank,

    G_1(t,X^0_t)>G_1(t,X^0_s)>=G_1(s,X^0_s).

Its cross-rank is continuous and strictly increasing on every time
interval. Likewise the opposite cross-rank is strictly decreasing.
No derivative formula for this composition has been used or claimed.

This strengthened diagnostic has ordinary Lp occupations for any fixed
p<2, bounded currents, full tagged spatial support at every time,
nonatomic marginals at every time, and bounded BV/cadlag velocities
when HBP is used. It still lacks a velocity martingale, a stable jump
compensator, and full tagged PHASE support. Those missing actual-source
conditions cannot be replaced by the listed marginal and path facts.
