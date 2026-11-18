# A concave signed binary power with a small density correction

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **CSP28**, version 2.
Version 2 adds the exact Euler defect and a fixed-floor monotone repair
in Section 5.1. Version 1 is preserved without changing its bytes.
Status: exact algebra, finite Gaussian-channel statement and endpoint/source
bounds. A complete variable-row physical current is NOT proved.

The normalized polarization of a superlinear density power has a small
but genuine convex radial direction. This note removes it by an explicit
unpolarized density correction. Its integrated size tends to zero on a
declared observation interval when delta times the log density bound tends
to zero. Concavity alone does not pay a nondivergence coefficient current.

## 1. Definition and exact global concavity

Let 0<delta<=1/2, r=1+delta, and define

    c_delta=(1-2^(-delta))/delta,

    H_delta(p0,p1)
       =[2^(-delta)(p0+p1)^r-p0^r-p1^r]/delta
                                      +c_delta(p0+p1).             (CSP1)

The function is continuous on the closed nonnegative quadrant and C1
there. On the open quadrant it is concave. Hence its continuous extension
is concave on the whole quadrant.

Proof. Write p=p0+p1 and let xi0,xi1 be arbitrary real variations. The
linear term has zero Hessian. The Hessian quadratic form of the remaining
term is

    r [2^(-delta) p^(r-2)(xi0+xi1)^2
                       -p0^(r-2)xi0^2-p1^(r-2)xi1^2].             (CSP2)

Weighted Cauchy--Schwarz gives

    p0^(r-2)xi0^2+p1^(r-2)xi1^2
       >=(xi0+xi1)^2/[p0^(2-r)+p1^(2-r)].

Since 2-r=1-delta is concave,

    p0^(1-delta)+p1^(1-delta)<=2^delta p^(1-delta).

Substitution proves CSP2<=0. No posterior ratio restriction is needed.
The coefficient 2^(-delta) is sharp: at p0=p1 and xi0=xi1, equality
holds in both preceding inequalities. Any larger coefficient in front
of p^r gives a positive Hessian direction there.

The same proof works for any finite number N of colors, replacing
2^(-delta) by N^(-delta) and c_delta by (1-N^(-delta))/delta.
This observation does not assert a dimension-free N-color current.

## 2. Exact relation to binary entropy and the signed axes

Let

    F_r=p^r-p0^r-p1^r.

Then

    H_delta=F_r/delta-c_delta(p^r-p).                              (CSP3)

Thus no binary inequality has been obtained by subtracting three
one-sided power estimates: CSP1--3 are identities and direct Hessian
calculations.

For p>0 put u=p1/p and let

    h(u)=-u log u-(1-u)log(1-u).

The elementary inequality 1-t^delta<=-delta log t, 0<t<=1, gives

    0<=F_r/delta<=p^r h(u).                                      (CSP4)

Also c_delta<=log2 and Jensen's scalar power inequality gives

    H_delta<=c_delta p<=p log2,
    H_delta>=-c_delta(p^r-p).                                   (CSP5)

At a pure axis H_delta(p,0)=c_delta(p-p^r). It is not identically
zero there and may be negative. This signed axis value is part of
the construction. Taking its positive part would be a different,
generally nonconcave functional, and is not done here.

At each fixed positive pair, H_delta tends to p h(u) as delta tends
to zero. The cancellation of the linear p log2 term in CSP1 is exact.

## 3. The integrated density correction is small at a declared floor

Let p>=0 have mass m<=M0, an upper bound p<=M with M>=1, and a uniform
bound

    int_{p<=1} p log(1/p) <= C_minus.                            (CSP6)

Then

    int |p^(1+delta)-p|
       <=delta [M0 M^delta log M+C_minus].                      (CSP7)

For p>=1, use p^delta-1<=delta M^delta log M. For p<=1, use
1-p^delta<=delta log(1/p). This proves CSP7 without a positive lower
density floor.

A uniform positive moment is one sufficient input for CSP6. Choose a
fixed positive probability density rho(z)=c exp[-(1+|z|^2)^(beta/2)].
Apply nonnegativity of relative entropy to the subdensity
p 1_{p<=1}, with its actual mass. The term -m_small log m_small is
uniformly bounded for bounded m_small, and int p log(1/rho) is
bounded by the beta moment. Thus CSP6 follows.

For the two-oblique stable smoother of FRA/PEA, the unchanged second
family supplies M<=C h0^(-Q), Q=d(1+2/sigma), uniformly in the small
leg. For an actual finite-mass law with a uniform beta moment, the
smoothing preserves the needed moment for h0<=h<=1. Hence, with
Z=1+log(1/h0), CSP7 is

    int |p^r-p| <= C delta (1+Z) exp(C delta Z).                  (CSP8)

In particular the correction in CSP3 tends to zero uniformly on the
declared interval if delta Z tends to zero. This statement concerns
the same actual population and the same selected exponent; it does
not take a fixed positive exponent to the zero observation scale.

## 4. Fine and coarse faces retain their actual binary information

Let the actual Brier overlap at the observation be

    B=int p u(1-u).

For every fixed 0<tau<1 there is C_tau such that h(u)<=C_tau
[u(1-u)]^tau. Holder and CSP4 therefore give

    int F_r/delta <= C_tau M^delta m^(1-tau) B^tau.               (CSP9)

Combining with CSP3 and CSP7,

    |int H_delta-int F_r/delta|
       <=C delta [M0 M^delta log M+C_minus].                    (CSP10)

Thus a genuine fine Brier face tending to zero, together with
delta log M tending to zero and CSP6, gives a vanishing signed
H_delta face. The assertion is about the integral, not a pointwise
zero pure-color value.

At any fixed coarse observation for which ordinary binary Shannon
overlap has a positive lower bound, dominated convergence with
CSP4 and CSP7 gives the same positive lower bound up to o(1) for
int H_delta. One may, for example, use a fixed compact initial
population with two positive original color masses and a positive
Gaussian or stable convolution. Its exact lower bound and any
dependence on those masses remain structural data.

No future color normalization or surviving-mass renormalization
occurs in these statements.

## 5. Literal sources have bounded first variations

The exact color derivatives are

    partial_i H_delta
      =c_delta+(r/delta)[2^(-delta)p^delta-pi^delta].              (CSP11)

On 0<=p<=M they obey

    |partial_i H_delta|<=log2+(r/delta)M^delta.                  (CSP12)

They are not asserted to be nonnegative. For literal signed color
sources e_i, their full contribution is bounded by

    C [1+M^delta/delta] (||e0||_1+||e1||_1).                    (CSP13)

This requires no lower density floor. It has exactly the normalized
1/delta cost already retained in RQP28. The density correction
does not invent an additional small factor in a source pairing.

### 5.1 Exact Euler defect and a declared-floor monotone repair

The functional is NOT homogeneous of degree one. Its exact Euler identity is

    sum_i pi partial_i H_delta
       =r H_delta-(1-2^(-delta))p
       =H_delta-[p0^r+p1^r-2^(-delta)p^r].              (CSP15)

The last bracket is nonnegative. This identity, rather than degree-one
homogeneity, must be used in a kernel-clock argument. In particular the
balanced-color ray has H_delta=c_delta p and exact degree-one Euler
behavior; there is no small-delta clock claimed here.

Fix M>=1 before the physical and auxiliary differentiation, and define

    a_(delta,M)=c_delta(r M^delta-1),
    H_tilde=H_delta+a_(delta,M)p.                       (CSP16)

On the declared cone p<=M, CSP11 gives partial_i H_tilde>=0, because
pi<=p implies 2^(-delta)p^delta-pi^delta>=-(1-2^(-delta))p^delta.
Thus H_tilde is both concave and coordinatewise nondecreasing there,
and H_tilde>=0 since it vanishes at the origin. Moreover

    0<=a_(delta,M)<=C delta(1+log M) exp(delta log M).   (CSP17)

The linear shift therefore adds a vanishing integrated face under
delta log M->0 and bounded mass. Its Euler DEFECT is unchanged:

    H_tilde-sum_i pi partial_i H_tilde
                      =p0^r+p1^r-2^(-delta)p^r>=0.    (CSP18)

The number M is the one declared maximum over the entire finite-floor
family. It is not silently reselected as time or covariance varies.
Under a nonconservative law its linear mass current is retained.
This repair supplies monotonicity at the declared floor, not an exact
zero-axis functional or a small-delta physical clock.

## 6. Finite common smoothing and the remaining coefficient current

Let K be a probability convolution kernel, acting on both colors.
Concavity gives the pointwise Jensen inequality

    H_delta(K*p0,K*p1)>=K*H_delta(p0,p1).

All terms are integrable under the preceding bounds, and therefore

    int H_delta(K*p0,K*p1)>=int H_delta(p0,p1).                   (CSP14)

This is a complete finite-channel statement, including the signed
axis term. Equivalently, every constant-coefficient symmetric
auxiliary convolution has a nonnegative H_delta current.

A nondivergence physical row depending on the latent sender is not
such a common translation convolution. Its observed colored fluxes
contain the actual coefficient labels. CSP14 does NOT assign a sign
to that physical current or replace its signed coefficient/density
terms by a sum of unpolarized PEA inequalities. The needed
factor-dependent binary physical estimate remains open.

The exact concavity correction may be used in that calculation,
but its benefit must be checked against the resulting coefficient
potentials, every auxiliary boundary, and the actual normalized
source certificate. In particular CSP8 does not permit omitting
the derivative of p^r when constructing the current.

## 7. Provenance and precise use-point

The original PEA power theorem is
research/2026-10-29-window/root_factorized_power_occupation.md,
blob 6b070a27abe74cc07f319026ce1036ddfd7f0b54.

RQP28 v1, blob 62246ec1d8e1772094cf98426f5eef508fa34f3b, supplies
the current same-law stable-smoothing residual and the explicit
factor/precision feedback. Its matching audit is
audits/product_audit_bounded_power_factor_precision_feedback.md,
blob 36472133b960cb999f138e2fee188e9d654da2a8.

CSP1--14 are derived directly here. They give a concave signed test
with the desired coarse/fine limits and bounded finite-scale
gradients. They do not resolve the authoritative Holder target.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
