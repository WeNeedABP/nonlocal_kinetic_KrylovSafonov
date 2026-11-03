# Static receiving energy alone does not pay a kinetic Gaussian copy

Date: 3 November 2026. Author: /root.
Status: complete elementary scoped countertest; independent review requested.
Abbreviation: SCC. This is not a dynamic law or a target counterexample.

LRV uses the genuine continuous lower kernel and improves on LPT's
moment-only setting. Nevertheless its static error and receiving energy
cannot alone control a kinetic Gaussian observation at age C R^2.

## SCC1. Same continuous row and exact zero-energy sources

Work in d=1, fix 0<sigma<2, and 0<R<1. Give both sources the SAME row

    n_R(dw)=R^(sigma-2)|w|^(-1-sigma)1_{|w|<=R}dw.

Its covariance is a fixed positive finite constant and its fourth moment
is C_sigma R^2. It satisfies the normalized continuous truncated stable
lower AND upper bounds with equality.

Let the hidden label I be a fair bit, X=0 and V=3R I. Choose a fixed
smooth bump chi with values in [0,1], equal to one on [-1,1] and supported
in (-3/2,3/2), and put

    c_R(x,v)=chi((v-3R)/R).

At the low source V=0, all receiving velocities in [-R,R] have c_R=0.
At the high source V=3R, all receiving velocities in [2R,4R] have c_R=1.
Therefore for this SAME incoming population,

    c_R(X,V)=I,       e=0,       E integral |Delta_w c_R|^2 n_R(dw)=0.

In fact the actual generator of c_R is zero at both sources. No kernel
singularity, lattice restriction, or different receiver function is used.

## SCC2. A Gaussian copy has a strictly positive risk

For epsilon=C R^2 and fixed a>0, observe

    O=(X+epsilon V,V)+G,
    Cov(G)=2a Sigma_epsilon,
    Sigma_epsilon=[[epsilon^3/3,epsilon^2/2],
                   [epsilon^2/2,epsilon]].

The two observed laws are Gaussian translates, with displacement
d=(3R epsilon,3R). Direct inversion gives

    d^T Sigma_epsilon^(-1)d=36/C.

Thus their total variation is at most 3/sqrt(2aC), by the Gaussian
relative entropy formula and Pinsker. Choose one fixed C sufficiently
large that this is at most 1/2 (and, if desired, above BMK's structural
copy-floor constant). The balanced posterior risk is then at least 1/8,
uniformly as R decreases to zero. More generally it is strictly positive
for every fixed C>0 because the two Gaussian densities overlap.

The same conclusion applies to the spatial marginal alone: discarding
the copied velocity cannot improve prediction of I.

## SCC3. Exact scope

This rules out a STATIC estimate bounding the risk of this kinetic
Gaussian copy solely by the incoming profile error and receiving energy,
even with the genuine normalized continuous lower row. An additional
error tending to zero with R would not repair such a static assertion.

The incoming atoms are not asserted to be a positive-time occupation of
an actual kinetic process with the same nearly pure profile throughout
a length-R^2 block. Starting the true process from these atoms immediately
creates new receiving sources; their subsequent energies need not vanish.
The profile has no globally bounded PDE source uniform in R, and its two
anchors are not the normalized unit-separated sharp-failure anchors.

Accordingly this does not obstruct a DYNAMIC trace using the actual
two-time source, martingale and transport information. It specifies the
extra input that a successful combination of LRV and CGL/BMK must use.

