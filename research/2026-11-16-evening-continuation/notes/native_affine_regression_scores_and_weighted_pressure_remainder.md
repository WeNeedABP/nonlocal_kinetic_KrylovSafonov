# Affine regression scores and the exact weighted pressure remainder

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **ARS26**, version 2.
Status: complete auxiliary candidate; independent audit requested.
The weighted residual moment and native signed transport remain OPEN.

This refines ZAF's fixed-noise derivative estimate in the intrinsic
affine metric. It gives an exact projection identity, a risk-weighted
score bound, and an optional heat interpolation. The remaining moment
is written explicitly; the physical velocity coercivity is not
silently used to pay it.

## 1. Unchanged actual law and notation

Use ZAF26 v2, d2c5c15fb8a85feff665ae64adb598835bb55ad9:
the SAME actual ordinary full natural law, bounded harmonic field
0<=U<=1, original immutable bit when invoked, and fixed positive
raw-position Student noise epsilon. Keep its moment and elapsed-time
buffer hypotheses. In particular the actual conditional covariance
has the MAL floor and all zero-ridge coefficients are legal at this
fixed scale.

Write

    A=V-vbar(Y),  Sigma=E_y[A tensor A],
    u=E_y U,      c=E_y[(U-u)A],
    b=Sigma^(-1)c,  F(y,v)=u(y)+b(y) dot (v-vbar(y)),
    e=U-F(Y,V),    R(y)=E_y e^2,   R=int m R(y).

The normal equations are E_y e=0 and E_y(eA)=0. The kernel's
conditional centered score is

    s_j=partial_(y_j)log k_epsilon(y-X)
                   -E_y[partial_(y_j)log k_epsilon(y-X)].

It obeys |s_j|<=C/epsilon, and conditional differentiation is
partial_j E_y Z=E_y[Z s_j] for a latent quantity Z independent of y.
No derivative of the actual row or of U in x is used here.

## 2. Exact residual score identities

Differentiating centered moments gives

    partial_j vbar=E_y[A s_j],
    partial_j u=E_y[(U-u)s_j],
    partial_j Sigma=E_y[(A tensor A)s_j],
    partial_j c=E_y[(U-u)A s_j].

Terms involving derivatives of the conditional means cancel because
the corresponding centered expectations vanish. Differentiating
Sigma b=c therefore yields

    BOX:
    partial_j b=Sigma^(-1) E_y[e A s_j],
    partial_j u-b dot partial_j vbar=E_y[e s_j].      (ARS1)

At fixed latent v this gives

    partial_j F(y,v)
       =E_y[e s_j]
          +(v-vbar)^T Sigma^(-1)E_y[e A s_j]
       =Pi_aff,y(e s_j)(v),                         (ARS2)

where Pi_aff,y is the conditional L2 orthogonal projection onto
the affine span of 1 and V. This equality uses the CURRENT actual
posterior and the CURRENT regression error.

By Bessel/orthogonal projection,

    BOX:
    E_y|partial_j F(y,V)|^2
       =|partial_j u-b dot partial_j vbar|^2
           +(partial_j b)^T Sigma(partial_j b)
       <=E_y[e^2 s_j^2]
       <=C epsilon^(-2)R(y).                        (ARS3)

The first inequality has no dimension or inverse-covariance loss.
Summing j only adds the fixed spatial dimension constant.
In particular,

    E|grad_y F(Y,V)|^2<=C epsilon^(-2)R.             (ARS4)

This strengthens a bound in terms of the raw scalar variance.
It does not remove the actual velocity factor in transport.

## 3. Exact pressure estimate and its remaining moment

ZAF's entire ordinary transport is

    T=2 int m E_y[e A_j A_i] partial_j b_i
      =2 E[e A dot grad_y F(Y,V)].                  (ARS5)

The second identity follows from the normal equations; the intercept
part of grad F contributes E_y(eA)=0.

Define the SAME-law weighted residual moment

    M_e=E[e^2 |V-vbar(Y)|^2].                       (ARS6)

Whenever M_e is finite, Cauchy--Schwarz and ARS4 give

    BOX:
    |T|<=2 sqrt(M_e) sqrt(E|grad_y F|^2)
        <=C epsilon^(-1)sqrt(R M_e).                (ARS7)

This estimate is free of an inverse covariance factor. It is not
a bound by C R unless the displayed weighted residual is paid.

M_e is finite at fixed epsilon if the actual fourth velocity moment
is finite, because |b| is uniformly bounded there and U is bounded.
The stronger fourth-moment premise is needed ONLY for this absolute
quadratic estimate. The exact ZAF current and its direct third-moment
legality need only the previously stated p_0>3 moment.

NML can supply the fourth moment in its proper dimension range or
after a fixed-dimensional full native rebuild. Increasing dimension
does not turn an unproved estimate of M_e into a paid one.

## 4. Optional auxiliary heat identity

Add an independent Gaussian position observation noise of covariance
2a Id to the same Student noise, keeping the physical law and U fixed.
Let the kernel solve partial_a k=Delta_y k. All convolved moment
densities then solve the same heat equation. The original positive
Student factor retains relative score bounds, and observation
coarsening preserves the positive conditional covariance floor.

Put z(v)=(1,v), let

    M(y)=E[z(V)z(V)^T k(y-X)],
    c_U(y)=E[U z(V) k(y-X)],
    h_U(y)=E[U^2 k(y-X)].

The affine coefficient is theta=M^(-1)c_U and

    R(a)=int [h_U-c_U^T M^(-1)c_U].

Differentiating in a, integrating by parts, and using c_U=M theta
gives the EXACT identity

    BOX:
    partial_a R
       =2 int sum_j (partial_j theta)^T M(partial_j theta)
       =2 E|grad_y F(Y,V)|^2 >=0.                  (ARS8)

For example, the derivative of the subtracted integral is
int[2 theta^T Delta c_U-theta^T(Delta M)theta];
all terms with a derivative of M cancel after integration by parts,
leaving -2 int (partial theta)^T M(partial theta).

At fixed positive Student epsilon, the kernel derivative bounds,
finite actual moments and localization justify this identity.
Equivalently one may first localize and add a matrix ridge and then
remove it using the same fixed-scale covariance floor. No physical
generator or future payoff is altered by this independent observation
noise.

Combining ARS5 with ARS8 gives, for every eta>0,

    BOX:
    |T|<=eta partial_a R+M_e/(2eta).                (ARS9)

The coefficient follows from
|T|<=sqrt(2 M_e partial_a R) and scalar Young.

Together with ZAF's complete physical collision, this yields the
honest same-law upper bound

    -partial_t R
       <=4 C_L R+W_U+eta partial_a R+M_e/(2eta)
                       -(1/4)E[b^T Gamma_Q(V)b].    (ARS10)

Changing the observation noise in physical time adds its own chain
term. ARS10 does not choose or pay a noise-boundary schedule, and the
unsigned M_e term has not been replaced by a source-fidelity budget.

## 5. Literal product edge and a precise moment-only obstruction

At a genuine eta-product birth with an immutable ORIGINAL spatial
bit I, fresh V is independent of (I,X,Y). Since eta is centered,

    b_I=0,
    H_I(y):=E_y[(I-E_yI)A tensor A]=0,
    T_I=0,
    M_e=B_I tr(Sigma_eta).                          (ARS11)

Thus this particular remainder is paid at the exact immutable
product edge. Its actual evolution, and a live-U replacement at a
fresh source, are additional statements. The true parent/source
law cannot be replaced by the product edge at later ages.

The following elementary snapshot rules out one possible algebraic
shortcut. It is NOT an actual-native counterexample and has no
claim about time evolution or future rewards.

Fix p_0>4 and L>=2. Take one output, and in one velocity dimension
let the common color I=0 have mass 1-p and velocities +/-1 equally,
while rare color I=1 has mass p=L^(-p_0) and velocities +/-L equally.
Both conditional color means vanish and both color variances are
at least one. Every p_0 velocity moment is bounded by two, uniformly
in L. The unpenalized affine slope is b=0, so

    R=p(1-p),
    M_e=(1-p)p^2+p(1-p)^2 L^2,
    M_e/R=p+(1-p)L^2 -> infinity.                   (ARS12)

At these same states any full natural row may be attached for the
purpose of evaluating its instantaneous feature generator, but

    E[b^T Gamma_Q(V)b]=0

identically because b=0. Consequently uniform actual moment bounds,
a positive uncolored AND per-color covariance floor, and the retained
b Gamma(V) b term do not, by THEMSELVES, imply a bound

    M_e<=C R+C E[b^T Gamma_Q(V)b]

with C depending only on a fixed p_0 moment bound and the ellipticity
tuple. Smoothing the four velocity atoms by fixed narrow symmetric
bumps gives the same conclusion if smooth snapshot densities are
preferred.

This example does not refute a direct bound on T: with a single
constant output the predictor derivative and T are zero. It refutes
only the proposed intermediate linear payment of M_e from those
algebraic inputs. A restriction from the exact native birth/reward
chronology could still matter and is not assumed absent.

## 6. Literal source remains unchanged

For a renewal source h^(-1)(B-nu), the exact current affine envelope
still contributes

    h^(-1)[R_nu-R_B-E_B(F_nu-F_B)^2],                (ARS13)

whenever its current and incoming optimizers are legal. ARS1--10
do not modify either prior or that source term. At a literal product
birth with I, R_B is its raw-position Brier risk, as in ARS11.

The next exact mathematical obligation is therefore to pay the
signed pressure current ARS5, or a suitable actual-chronology
weighted version of M_e in ARS9, while preserving ARS13 whenever
a recent population is used. The score identities alone provide
neither the source sign nor the required noise-boundary control.

## 7. Provenance

ZAF26 v2 supplies the exact zero-ridge current and scope.
MAL26 v2, 339fb2fb8f461747a991a78c011f0af2b1660066, supplies
fixed-scale conditional spread.
NVR26 v1, 9076534d2c74641282dcd294fae3d4d1a6f0c625, supplies
the full natural directional drift sector and retained feature work.
NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758, supplies
moments and the fixed-rebuild restriction.

The COMPLETE HPG26 v2, blob
3fb9425f337c5384ea615b9d7ca9849f0522181e, was read before v2.
HPG2--6 already give the general affine Gaussian heat/Fisher identity
and its pressure Cauchy geometry (with Gaussian covariance h Id,
whereas ARS uses 2a Id). HPG8 also gives the positive-ridge same-prior
pressure-norm transfer, and HPG9 records the immutable product edge.
Those identities are inherited. ARS's distinct interface is the exact
intrinsic residual-score projection at ZERO ridge under MAL's actual
conditional spread, together with the explicitly retained weighted
remainder and its limited algebraic calibration. No novelty is claimed
for the generic heat identity or the pressure Cauchy step.

The author and challenge_geometry independently derived the exact
projection score formula while reviewing ZAF. Root emphasized that
the retained feature work does not automatically control the fourth
conditional moment in M_e. The snapshot above tests only that
specific proposed intermediate payment. The physical row and actual
source remain those already specified, with all tails.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.

Version 2 preserves v1 and adds only the complete HPG provenance
paragraph. All statements, formulas and proofs are unchanged.
