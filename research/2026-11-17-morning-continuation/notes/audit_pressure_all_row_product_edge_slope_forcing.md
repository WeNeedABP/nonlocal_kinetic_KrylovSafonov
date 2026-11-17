# All-row product-edge slope forcing with a bounded force correction

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **AEF27**, version 1.
Status: complete auxiliary trace calculation; independent audit requested.

At a genuine original eta-product birth, the exact slope equation
has a spatial-gradient forcing even when the full natural row depends
arbitrarily on the base point. Its only additional birth term is a
bounded binary force covariance. This gives a quantitative derivative
bound at the true edge. It gives no uniform positive-time growth claim.

## 1. Exact birth and trace scope

Fix one classical stage of NLA's complete smooth natural row Q, in
ambient dimension D. Keep its canonical drift and every physical
receiving mark. Its original multiplier is increment-even and has the
same structural upper/lower bounds. Let the actual birth at time s be

    mu(dx,di) eta_D(dv),

with any finite original spatial/color measure, normalized once if
desired. The immutable bit I is original and birth-measurable. The
velocity receiver is independent of (X,I) and has mean zero and a
positive finite covariance Sigma_eta. Choose the fixed moment range
so the third velocity moment needed by the copied second-moment
equation is finite; the current BAM/PJF p_*>=4 hypotheses suffice.

Observe Y=PX+epsilon Z_m, with PP^T=Id_m and one fixed positive
Student width epsilon. Regression features are all of V. Write rho,
p(y), b(y) for the output density, posterior bit and affine slope.

Assume the right trace of the copied moment equations at this birth
exists and equals the actual generator moment. This holds at a fixed
NLA classical stage: the row is individually smooth, the positive
kernel derivatives are bounded, and moment localization with a strict
third-moment margin permits the right generator trace. No uniform
time modulus of these derivatives in the classical index is assumed.

For retained original birth time S, the formulas hold on its actual
birth fibers and may be integrated homogeneously. A later positive-age
mixture is not relabeled as a product birth. For a merely Borel limiting
row, this note does not create a right trace that has not been proved.

## 2. The complete natural force averaged at the receiver

Define the D-vector

    ell_eta(s,x)=int eta_D(v) L_Q V(s,x,v)dv.         (AEF1)

The full natural bound |L_QV(s,x,v)|<=C<V>, together with the fixed
eta first moment, gives

    sup_(s,x) |ell_eta(s,x)|<=C_0.                   (AEF2)

The constant has no derivative of the original multiplier. All its
base dependence remains inside ell_eta. This is not the force of a
projected process, and it is not assumed to vanish for a general row.

At the true product edge, conditional on Y,

    mu_V=0, Sigma=Sigma_eta, c=Cov(I,V|Y)=0,
    b=0, grad_y b=0, K=grad_y mu_V=0,
    H_j=E_y[e A(PA)_j]=0.                           (AEF3)

These identities hold at every output. In particular the spatial
derivative of H_j at that edge is zero as well. They follow from
independence of the complete receiving V and (X,I,Y), not from any
assumption on later velocity distributions.

The surviving force term in SLO6 is

    f(y)=Cov(I,ell_eta(s,X)|Y=y).

For r(y)=p(y)(1-p(y)), binary conditioning gives EXACTLY

    f(y)=r(y)[E(ell_eta|I=1,Y=y)
                        -E(ell_eta|I=0,Y=y)],
    |f(y)|<=2C_0 r(y).                              (AEF4)

Zero-mass colors give the trivial zero formula. No future event has
been made into a new color, and no inverse original-color mass enters.

## 3. Exact edge derivative and two coercive estimates

At the edge, the material derivative in SLO6 is the ordinary right
time derivative because the conditional mean velocity is zero.
All terms listed in AEF3 vanish, giving

    BOX:
    partial_(t+) b(s,y)
       =-P^T grad_y p(y)+Sigma_eta^(-1) f(y).        (AEF5)

Hence, with C_*=2||Sigma_eta^(-1)||C_0,

    |partial_(t+) b+P^T grad p|<=C_* p(1-p).         (AEF6)

Since P^T is an isometry on R^m, |u+v|^2>=|u|^2/2-|v|^2 gives

    int rho |partial_(t+) b|^2dy
       >=(1/2)int rho |grad p|^2dy
                         -(C_*^2/4) B,             (AEF7)
    B=int rho p(1-p)dy.

The square correction uses r^2<=r/4. Where both original colors
have positive mass, Student positivity gives 0<p<1 at every output.
Dividing the pointwise inequality by r gives the second exact bound

    int rho |partial_(t+) b|^2/r dy
       >=(1/2)int rho |grad p|^2/r dy-C_*^2 B.       (AEF8)

At fixed positive width both terms are finite: the ordinary binary
score identity gives |grad p|<=C_epsilon r, and AEF6 gives the same
bound for the derivative. Equivalently, the gradient of the posterior
log odds satisfies

    |partial_(t+) b/r+P^T grad log[p/(1-p)]|<=C_*.

AEF8 is a derivative statement with its own posterior weight 1/r.
It is NOT declared to be an already paid native physical work.

For q=1, eta is invariant and ell_eta=0, recovering SLO12 exactly.
For an arbitrary base-dependent admissible row, AEF4 is the retained
force correction. A sufficiently strong spatial posterior gradient
cannot be canceled at birth by a bounded structural force covariance.

## 4. The exact limitation of this trace result

The actual reset work at the birth is zero because b=0, even when
AEF5 is nonzero. At each fixed classical stage the actual evolution
then develops that derivative; it is not a time-frozen product law.
Nevertheless AEF5--8 alone do not give a time interval of structural
length on which the derivative keeps its sign or size. The subsequent
SLO6 contains the full third-moment term, pressure divergence, common
velocity-gradient terms, and evolving force. Their quantitative
control is the remaining obligation.

In particular no derivative trace is passed through a weak-law limit,
and no inverse noise scale is silently integrated. The logarithmic
native fine budget does not by itself make those derivative-weighted
commutators small. This result identifies a genuine all-row kinetic
edge input that a compensated positive-age pairing may use; it does
not close the lower-noise flux or the exact target.

## Exact supporting sources

- SLO27 v1, `678d7bdfc3a702ec8bba83f0303fa0d83488ab94`: full mixed
  slope equation and exact q=1 product-edge forcing. Audited separately
  by this worker at `3d2a430c281c74558b38cb3eedb8066591867a43`.
- NVR26 v2, `3201ef28484914371134c38004d526e36dec8ffa`: the complete
  natural force bound |L_QV|<=C<V>, including canonical drift.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`: actual common
  classical stage and genuine eta-product birth.
- BAM27 v1, `411ff2a60d1f636cd59959d7b51bb281222bd43a`: fixed-scale
  copied moments without compact source support.
- BFE27 v1, `9b52028b9217721865fb8beb2eba8020961e9bde`: the separate
  observation boundary flux that an edge-only reset payment cannot pay.

The bounded binary force covariance and its derivative inequalities
are derived above. Root requested that the precise trace scope and
absence of a positive-time integration claim be retained explicitly.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
