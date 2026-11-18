# Localized squared-risk true sinks and exact Gaussian-copy boundaries

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **LZR28**, version 2.
Version 2 adds the exact concave three-candidate auxiliary overlap in
section 7; the receiving and covariance statements are unchanged.
Status: exact receiving and copy ledger. No complete native current
inequality or target resolution is asserted.

## 1. One original law, bounded features, and the localized functional

Let mu be a finite positive phase measure carrying two actual bounded
features f_0,f_1 with

    0<=f_i<=1, f_0 f_1=0, S=f_0^2+f_1^2<=1.

For the bounded shifted hinges one takes f_i=a_i/delta. Retain the
actual original law and its subprobability after any declared killing;
there is no normalization by surviving mass or original-color refit.

At one positive Gaussian covariance Gamma, define on free phase

    P(y)=int g_Gamma(y-z)mu(dz),
    Q_i(y)=int g_Gamma(y-z)f_i(z)^2 mu(dz),
    R=P-Q_0-Q_1>=0.

Fix C>0 and put

    X_i=Q_i-C R,
    F(y)=[min(X_0,X_1)]_+
        =[min(Q_0,Q_1)-C R]_+,
    E=int F(y)dy.                                      (LZR1)

Each candidate is a linear observation of the SAME signed
per-particle coefficient

    x_i(f)=f_i^2-C(1-S).

The outer positive part is taken AFTER the observation. It is not
a per-particle transformation.

## 2. Exact finite receiving deletion, including atoms

Suppose a positive actual receiving submeasure zeta is removed from
a post-arrival population mu, with zeta<=mu and with its TRUE
receiving features satisfying

    S<=theta_C:=C/(C+1).                                (LZR2)

For both candidate indices,

    x_i(f)<=S-C(1-S)=(C+1)S-C<=0.                       (LZR3)

Consequently, at every output y,

    X_i(mu-zeta)=X_i(mu)-int g_Gamma(y-z)x_i(f)zeta(dz)
                                                       >=X_i(mu).

The map (x_0,x_1)->[min(x_0,x_1)]_+ is nondecreasing in
each argument. Therefore

    E(mu-zeta)>=E(mu).                                  (LZR4)

This is a FINITE-secant statement. It covers arbitrary removal
mass, a single atom, a simultaneous time-atomic cohort, and a
receiving measure singular in phase. No posterior denominator,
Taylor approximation, or infinitesimal-mass assumption occurs.

The post-arrival convention matters. At a triggering jump one first
uses its actual receiving phase and actual receiving features, then
deletes that same measure. Replacing the receiver by the sender is
not justified by LZR4. Multiplying the genuine receiving contribution
by any nonnegative deterministic time or horizon weight preserves
its favorable sign.

At a differentiable active output the same fact reads

    D E(mu)[-zeta]=-int psi_receiver dzeta >=0,

where psi_receiver is the selected candidate x_i backprojected
through the actual Gaussian kernel. At a tie or outer-zero corner,
LZR4 supplies the exact statement and avoids an arbitrary derivative
selection.

## 3. A legitimate cap stop and its native mass scope

On a cadlag actual process, stop at first actual entry into the
closed set S<=theta_C, together with the declared true kinetic box
exit. Continuous entry has S=theta_C. A jump whose receiver crosses
from one high endpoint to the other while S>theta_C remains alive:
neither its original bit nor its actual feature is reset.

If the true box receiving features are both zero, as supplied by
the bounded-hinge cutoff construction, every box receiver also
satisfies LZR2. Thus ALL these sinks are favorable in LZR4. A
first-record own-error stop is not needed for this statement.

There is also an independent mass bound when the same law has
the bounded-feature submartingale property. For

    r=1-f_0^2-f_1^2,

Ito's formula gives b r<=0 and r>=0. Optional stopping then yields

    P(cap stop by T)<= (C+1) E r_0.                    (LZR5)

The estimate includes the actual trigger and overshoots because
r_tau>=1/(C+1) at a cap stop. If other box killing occurs first,
the same argument bounds the cap-stop event. This mass estimate
is not used to replace the exact favorable receiving sign.

For the killed subprobability,

    int r dmu_t^alive<=E r_0,                           (LZR6)

since both the interior drift and removal of nonnegative receiving
r decrease its total. Equations LZR5--6 require the actual same-row
native submartingale premise; bounded features alone do not imply
them. Their constants may depend on C, and C must be tracked if it
depends on the research parameter alpha.

## 4. Exact finite Gaussian-channel identity

Freeze the population and feature values. For a positive semidefinite
additional covariance H, write G_H for convolution by its centered
Gaussian, with a degenerate Gaussian interpreted in its usual measure
sense. Then X_i at Gamma+H is G_H X_i at Gamma.

Let

    D=X_0-X_1=Q_0-Q_1,
    K(x_0,x_1)=max(0,-x_0,-x_1).

The pointwise identity

    [min(x_0,x_1)]_+
        =(x_0+x_1-|x_0-x_1|)/2+K(x_0,x_1)             (LZR7)

gives the exact finite channel difference

    E(Gamma+H)-E(Gamma)
      = (1/2)[ ||D||_1-||G_H D||_1 ]
        -[ int K(X)dy-int K(G_H X)dy ].                (LZR8)

BOTH square brackets are nonnegative: the first is L1 contraction,
and the second is Jensen's inequality for the convex function K.
Thus the Gaussian-copy sign is not determined merely by the
nonnegativity of F. The second term is the complete outer-boundary
correction; omitting it changes the functional.

Because min(X_i)=min(Q_i)-C R and min(Q_i)>=0,

    0<=K(X)=[C R-min(Q_0,Q_1)]_+<=C R.
    int K(X)dy<=C int r dmu.                            (LZR9)

For a fixed population the total loss of K along any increasing
Gaussian covariance channel is bounded by its initial integral,
hence by C int r dmu. This is an exact finite-channel bound, not a
bound on the physical and covariance variations of K separately
when the population itself evolves.

Under LZR6 its VALUE is uniformly <=C E r_0 at every time. A small
endpoint value does not control an arbitrarily weighted variation
of K; any such claim requires a joint evolution identity or a new
estimate.

## 5. Differential covariance formula and both interfaces

Suppose first that the relevant level surfaces are regular and all
displayed integrals are finite. For a covariance increment A>=0,
the Gaussian heat identity is

    partial_Gamma[A] X_i=(1/2) A:D_y^2 X_i.

Set |v|_A^2=v^T A v. Distributional chain rule and integration by
parts yield

    partial_Gamma[A] E
      = (1/2) int 1_{X_0>0} delta_0(X_0-X_1)
                            |grad(X_0-X_1)|_A^2 dy
        -(1/2) sum_{i=0,1} int 1_{X_{1-i}>0}
                         delta_0(X_i)|grad X_i|_A^2 dy. (LZR10)

Equivalently, each delta integral is its coarea surface integral,
with numerator divided by the Euclidean gradient magnitude.
The first term is the active minimum-decision interface and is
nonnegative. The last two terms are the outer-zero interfaces
and are nonpositive. A shrinking Gaussian covariance reverses
these signs.

For nongeneric coincidences or nonsmooth interfaces, LZR8 is the
primary exact statement. LZR10 is interpreted after positive
Gaussian smoothing and a piecewise-linear functional approximation,
or in integrated distributional form; it is not a declaration that
delta_0(0) times a vanishing gradient is a pointwise expression.
At a fixed positive covariance floor, convex Lipschitz chain-rule
energy measures and the L1 Gaussian derivative bound justify the
integrated identity. Their densities are finite for almost every
channel time. The finite identity does not require subtracting
undefined infinite surface terms.

In kinetic free coordinates, use the actual covariance and the
actual matrix A=-Gamma'(s)>=0. No scalar isotropic replacement is
made. In particular, the true copy term is obtained from LZR10
with that matrix, or from LZR8 for the corresponding covariance
increment.

## 6. Regularization that preserves the receiving sign

Any pointwise regularization of the map
theta(x_0,x_1)=[min(x_0,x_1)]_+ that remains nondecreasing in both
arguments retains LZR4 EXACTLY. For example, mollify theta in its
two candidate variables with a compactly supported nonnegative
kernel of radius epsilon rho(y), where rho is one fixed positive
smooth probability density. This gives a coordinatewise monotone
regularization and an integrable O(epsilon rho(y)) approximation
error. It does not add positive loss to an actual stopped receiver.

Such a y-dependent regularization has its own spatial derivative
terms if differentiated before passage to the limit. The clean
copy identity is LZR8, or the justified limit LZR10; the
regularization's spatial terms must not silently be discarded.
The regularization changes a test functional, not the path law.

## 7. An exact concave three-candidate auxiliary overlap

There is a second useful decomposition that preserves the actual
order of observation and positive part. Define

    B=min(Q_0,Q_1),
    H=min(Q_0,Q_1,C R)=min(B,C R).

Then, pointwise and after output integration,

    F=B-H,
    K(X)=C R-H,
    0<=H<=C R, H<=B.                                  (LZR11)

The three channels Q_0,Q_1,C R are nonnegative linear observations
of the same population. Therefore H is a nonnegative, homogeneous,
concave functional of that positive population measure. Its native
value is at most C E r_0 under LZR6, and its fine face is at most
the fine face of B. Both statements use the original same law.

For a frozen population, Gaussian convolution increases each of
the integrated concave overlaps B and H. Consequently the exact
copy difference also has the form

    E(Gamma+H_cov)-E(Gamma)
      =[int B_(Gamma+H_cov)-int B_Gamma]
       -[int H_(Gamma+H_cov)-int H_Gamma].             (LZR12)

Each square bracket is nonnegative. In particular, the outer
boundary correction is the covariance change of an actual
concave auxiliary overlap, not just an arbitrary signed remainder.
Here H_cov denotes covariance and is distinct from the overlap H.

At an active output, the minimizing branch of the auxiliary
overlap is C R. The actual negative native drift of the reservoir
can then contribute favorably in -H. At an inactive output its
minimizer agrees with B. These are exact derivative identities at
regular points; genuine finite corner changes must still be kept.
Neither the concavity of H in the phase measure nor its small
value supplies an upper bound for its complete physical current.
Thus LZR11--12 do not close the native transport/copy ledger on
their own. They identify a structured auxiliary potential on
which such a joint estimate could be attempted.

## 8. What remains

LZR4 proves that a genuine near-cap alive population can be selected
without an ordinary positive exit debit for this post-averaging
localized risk. LZR8--10 identify the exact Gaussian-copy correction.
Neither statement proves a favorable complete physical current:
live feature transport, original-row tangents, optimizer changes
and the active output interfaces still belong to that current.

A one-time counterexample to a uniform current inequality would
not by itself refute a time-integrated native estimate. Conversely,
the small native reservoir value in LZR9 does not establish such
an estimate without controlling its actual weighted evolution.

## Sources and provenance

The bounded shifted-hinge input is BSH28 v1,
notes/root_bounded_shifted_hinges_exact_reservoir.md,
blob 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3.
The same-row native requirements may alternatively be supplied by
the declared SBR28 or SAC28 hypotheses; they are not inferred from
a new auxiliary row.

The post-averaging localized functional and cap-stop observation
were proposed by /root and /root/product_current. The finite-secant,
finite-channel and full interface identities above are derived
here. They do not use CTI28's per-particle transformation.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
