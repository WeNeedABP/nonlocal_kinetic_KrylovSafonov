# Complementary contact ledgers do not control completed spatial gaps

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **CML31**, version 1.
Status: explicit auxiliary obstruction, with an actual unchanged
Gaussian-center fan. It violates the full off-contact PDE source
hypothesis and is NOT a native or Holder-target counterexample.

SMF31 v2, `9a9f6cdb777bab068a06433387de8bbd9e3ad9cb`, closes the smooth
true-minimizer cofactor source ledger. This example shows why merely
preserving its ordinary contact height and material-work summaries
cannot justify filling discontinuous spatial minimizer gaps. It uses
an exactly complementary pair, full velocity receiving tails, and the
same actual Brownian-center flow for both colors. Its failure is
precisely the original PDE away from the selected contact points.

## 1. Smooth complementary fields with exact initial receiving seeds

Fix delta,b>0 and let

    F(y)=sin^2(pi y/2),
    h_(0,M)(t,y,v)=M F(y),
    h_(1,M)(t,y,v)=M[1-F(y)],             M>=1.           (CML1)

Both fields are smooth, nonnegative and bounded by M, and
`h_(0,M)+h_(1,M)=M` exactly. The color-0 zero wells are 2Z, and
the color-1 zero wells are 1+2Z. Choose initial positions x_0=0,
x_1=1 and initial velocity zero. At each own anchor the field is
zero at EVERY receiving velocity. Thus its complete velocity
receiving seed is zero, without a finite-radius omission.

For each color define the actual joint quadratic proximal envelope

    U_i(x,c)=inf_(y,v)
       [h_(i,M)(y,v)+(y-x)^2/(2delta)+b(v-c)^2].          (CML2)

The velocity minimizer is uniquely V=c, so U_i is independent of c.
The spatial minimizer is any global minimizer Y_i of

                         M F_i(y)+(y-x)^2/(2delta),
       F_0=F, F_1=1-F.

The nearest own zero well is within distance one of every x. Hence
every global minimizer satisfies, uniformly in x,c,M,

    0<=U_i<=1/(2delta),
    |Y_i-x|<=1,
    0<=h_(i,M)(Y_i,V)<=1/(2delta).                      (CML3)

The first-order stationary identity is exact:

                    M F_i'(Y_i)=(x-Y_i)/delta.          (CML4)

Because F_i is quadratically positive near its nondegenerate zeroes,
(CML3) first places every minimizing Y_i within O(M^(-1/2)) of its
own zero lattice. Then (CML4) improves this to

                    dist(Y_i,L_i)<=C_delta/M,
    L_0=2Z,        L_1=1+2Z.                            (CML5)

All implied constants are independent of x by periodicity.

## 2. The actual center law and its complete contact work

Take any of the independent smooth initial priors used in FRC/BRF,
and the ORIGINAL center C_t=Z+sqrt(2)a B_t. Since V=C for both fields,
the actual comparison trajectories are explicitly

    X_i(t)=x_i+tZ+sqrt(2)a integral_0^t B_s ds.           (CML6)

No future conditioning or new drift has been imposed. Select a Borel
global spatial minimizer Y_i(X_i(t)); at a tie one may select the
leftmost minimizer. This does not affect the physical flow (CML6).

For EVERY original even stable velocity row, at every phase,

                 L_k h_(i,M)=0,
                 (delta_w^2 h_(i,M))_+=0.              (CML7)

Thus all finite and full positive receiving-curvature integrals at
the true selected contacts are zero. Their material source is

    H_i(t)=Th_(i,M)(Y_i(t),V_i(t))
          =C_t M F_i'(Y_i(t))
          =C_t[X_i(t)-Y_i(t)]/delta.                    (CML8)

Consequently for every finite horizon and every finite p,

    E integral_0^T |H_i(t)|^p dt<=C_(p,T,delta,a,prior),
    E sup_(t<=T) U_i^p<=[1/(2delta)]^p,                 (CML9)

uniformly in M. The same is true with any fixed polynomial weight
in Z,C or in the bounded active height. On a bounded actual center
gate |C|<=C_0 the pointwise source is at most C_0/delta. Globally
the source bound here grows linearly in |C|; the example is not
silently assigned a uniform deterministic source constant outside
that compact.

At almost every physical time the minimizer is unique and the
ordinary material identity dU_i=C_t U_(i,x)dt holds. Indeed U_i is
globally Lipschitz, X_i is absolutely continuous, and every positive
time X_i has a continuous density. The finitely many tie points per
spatial period therefore have zero expected ordinary-time occupation.
No ordinary work term is hidden on a future-selected crossing law.

## 3. Actual contact images become disjoint; completed images do not

For M sufficiently large, at every unique minimizing branch,
`F_i''(Y_i)>=c>0`. Differentiating (CML4) gives

    A_i=partial_x Y_i
            =[1+delta M F_i''(Y_i)]^(-1)
                         <=C/(delta M).                (CML10)

The map x to Y_i is nondecreasing. Color 0 has a Maxwell tie at
each odd integer x, and color 1 at each even integer. Symmetry gives
equality of the two adjacent well branches there; their value
difference is strictly monotone between adjacent well neighborhoods,
so these are the only ties for large M. Each tie jumps over an open
interval whose length tends to 2. The actual images stay within
the disjoint O(1/M) neighborhoods of L_0 and L_1 in (CML5).

The fan responses in (CML6) are particularly simple:

                         J=t, Q=t/2, W=t/2.             (CML11)

The true absolutely continuous minimizing-Y current therefore has
weight A_i W and total mass bounded by

                         E[A_i W]<=C t/(delta M).        (CML12)

In particular its common part across the two colors vanishes for
large M; in fact the true image supports in y are disjoint. Assigning
an atom to one of the two actual endpoint minimizers at a tie also
does not fill the intervening y interval with true minimizers.

In contrast, condition on Z=z,C_T=c. The comparison endpoint is
affine in z, with derivative T/2. Its composition with the monotone
Y_i map has all the jumps just described. The COMPLETED image
current, obtained by filling their skipped intervals, has the usual
positive area-formula floor on a fixed y,c rectangle after choosing
remote parameter brackets. The prior and terminal Gaussian densities
are strictly positive on those fixed brackets. In the limit M to
infinity, nearly all of this completed current is supplied by the
noncontact jump intervals, while (CML12) tends to zero.

This is the exact defect which a rough version of the smooth SMF
calculation cannot discard. On a fixed middle portion of each such
gap, the original own field h_(i,M) is of order M. A smooth dual
completion which assigns a bounded proximal height to those filled
points has not evaluated h there and cannot use its receiving or
material source as if it had.

## 4. The missing hypothesis is the off-contact equation

The pair (CML1) DOES NOT satisfy the original uniform full-phase
source inequalities. Away from selected contacts,

                 (T+L_k)h_(i,M)=M v F_i'(y).             (CML13)

On a fixed bounded phase compact containing points with vF_i'(y)>0,
this grows linearly in M. The same fact holds for the opposite color
on the opposite sign region. Thus no allowed choice of the original
velocity row repairs the full source defect, because the velocity
generator is identically zero here.

The example proves only the following interface obstruction:
exact complementarity, nonnegativity, perfect initial receiving
seeds, bounded actual contact heights, zero full contact receiving
curvature, and uniformly bounded actual contact material work do
not by themselves control the noncontact part of a completed
spatial proximal current. A successful rough native passage must
use the original PDE away from those selected contacts, or prove
a new actual-law comparison which forces that missing source to
be charged. It cannot be deduced just by preserving the listed
contact work summaries from the smooth calculation.
