# A scoped failure of full frozen-decision energy as a native reserve target

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **FDT37**.
Status: proved static comparison countertest. This is not a native
own-zero history, not the actual capped-copy current, and not a
counterexample to the kinetic target.

## 1. Exact question being tested

HCC37, exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, bounds
the actual capped-copy gain by a full UNCAPPED frozen-sender-height
decision energy P_theta. Its scalar rank-one example already shows
that joint convexity alone does not retain a fixed fraction of this
energy. Here is a global static test showing that nonnegative smooth
complementary caps and the native NCF receiving lower barrier, by
themselves, still do not give a uniform inequality

    P_theta <= C [B_joint + S_J].                       (F1)

B_joint is the actual full joint Bregman floor and S_J its exact
old-hinge-weighted curvature source. The two source positions are
equal, so restricting to a near-spatial channel does not fix F1.
The test does not exclude an inequality using the actual history.

## 2. Smooth complementary wells and the actual old decision

Take d=1, H>2L, a>2 and 0<r<a/4 small enough that 2(a-2r)>1.
Fix 0<c<1 and put h_*=L(1-c). Let smooth caps f_0,f_1, independent
of physical position, equal h_* on |v-a|<=r and |v+a|<=r,
respectively, equal H outside the respective intervals of radius
2r, and take values in [h_*,H] in between. Their active supports
are disjoint, hence max(f_0,f_1)=H everywhere. Use zero buffer in
this static test. Their full even curvatures J_i at the two centers
are finite and independent of the observer covariance.

These fields satisfy the entire clipped NCF-type receiving lower
bound B_H(d) used in HAC/JBR: if both opposite caps are active, their
velocity distance exceeds one and the logarithmic lower bound is
zero; if either is inactive, its value H pays the clipped bound.
At a common receiving velocity one cap is always H. This verifies
that the test is not evading that receiving geometry. It does not
assert that these fields are the exact native cap construction.

Let the prior have equal atoms at z_0=(0,a), z_1=(0,-a), with the
corresponding own cap h_* and opposite cap H. For any positive
scalar-block phase Gaussian write

    kappa^2=(Gamma^(-1))_vv,
    R_y=y_v+lambda y_x,
    lambda=(Gamma^(-1))_vx/(Gamma^(-1))_vv.

Its two likelihoods have ratio exp(2kappa^2 a R_y). The unique
hinge minimizer is therefore exactly

    theta(y)=c tanh(kappa^2 a R_y).                     (F2)

Both relevant raw hinges are positive for finite y. Under the
Gaussian issued from z_i, R_y has mean +a or -a and variance
kappa^(-2). A physical velocity mark w adds w to R_y. Thus all
quantities below depend on this one scalar Gaussian experiment,
even when the phase covariance has a nonzero position/velocity block.

## 3. The genuine floor and source tend to zero

As kappa tends to infinity, the source's own amplitude tends to
zero almost surely in its Gaussian noise. Since J_i(z_i) is fixed
and the amplitude is bounded, the exact weighted source obeys

    S_J=(2delta_src/L)sum_i (1/2)J_i(z_i)
                     int K(y-z_i)P_i(z_i,y)dy ->0.    (F3)

For each fixed mark w, the true receiving loss tends to zero as
well. Every active color-zero receiver has positive velocity and
theta tends to +c there; its raw hinge is at most c-theta. The
color-one statement is symmetric. Outside the two active supports
both receiving hinges vanish. The old amplitude and both old
linear derivatives tend to zero. Hence the full joint Bregman
integrand tends to zero for every fixed mark, including marks that
switch the active color.

Here the small marks must be checked separately. For |w|<r the
heights stay on their source plateaus, and the joint Bregman is
exactly [theta(y+(0,w))-theta(y)]^2. Under the color-zero Gaussian,
split R_y>=a/2 and its complement. On the first event every
intermediate R_y+tw is at least a/4, so |theta'|<=C kappa^2
exp(-c_1 kappa^2). The complementary event has Gaussian probability
at most C exp(-c_2 kappa^2), while always |theta'|<=C kappa^2.
Consequently its integrated small-mark contribution is at most

    C kappa^4 exp(-c_3 kappa^2)
                          int_(|w|<r)|w|^2 nu(dw) ->0. (F4)

The other source is identical. For |w|>=r the stable measure is
finite and the complete Bregman is bounded by C(1+H/L), uniformly
in kappa. Dominated convergence therefore proves

    B_joint ->0.                                      (F5)

The same bounds are uniform over kappa>0, after enlarging the
constant on a bounded kappa interval. For an actual independently
sampled scaled RTO covariance, kappa=tau^(-1/sigma)sqrt(g_N) tends
to infinity almost surely as tau tends to zero, with g_N>0.
Dominated convergence thus also proves the ANNEALED versions of
F3 and F5. This uses the actual covariance distribution, but still
uses the specified static prior and fields rather than a native law.

## 4. The full frozen-height decision energy stays positive

For the color-zero source, restrict to marks w<-a. Its frozen
height remains h_* while the output decision tends to -c. The
receiving frozen hinge tends to 2c, and the old hinge tends to zero.
Its Bregman therefore tends to 4c^2. For the other source, use w>a.
These mark sets have strictly positive finite stable measure, so

    liminf_(kappa->infinity) P_theta
                  >=4c^2 int_a^infinity nu(dw)>0.       (F6)

In fact the same small-mark estimate and bounded large-mark
integrands give equality in F6. The annealed lower bound follows
by Fatou. Equations F3--F6 disprove F1 with any finite universal
constant on this declared static class, even though its two source
positions coincide and its full receiving barrier is valid.

## 5. Exact limitation and positive lesson

There is no native own-zero entrance, preserved coarse face,
source-feasible complete physical history, or shared sharp-profile
realization in this construction. None is inferred from the static
receiving barrier. It is therefore not an obstruction to a history
estimate on the actual selected native law.

Nor is P_theta the literal capped-copy gain. The bound of that copy
by P_theta discards the small actual variance cap and is very loose
for this experiment. ACD37's whole averaged-copy dilation retains
that cap and the changed decision and is not contradicted here.
The useful conclusion is narrow: a complete comparison should keep
the actual copy, rather than try to absorb the entire uncapped
frozen-height decision energy using only static receiving geometry.
