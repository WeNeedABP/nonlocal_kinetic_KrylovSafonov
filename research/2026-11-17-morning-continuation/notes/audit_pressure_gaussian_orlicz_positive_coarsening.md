# Gaussian velocity tails give an Orlicz version of positive coarsening

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **GIC27**, version 1.
Status: complete auxiliary actual-law corollary; independent audit requested.

This note combines the localized Gaussian law theorem GLG27 with IPC27.
It assumes the actual Gaussian-ground ordinary cohort described below.
Application to a newly rebuilt native failing sequence requires its own
Gaussian source/reward argument. No Student source is silently relabeled.

## 1. Exact Gaussian law and the tests that are paid

Fix g(v)=exp(-a|v|^2), a>0, and retain the full natural generator with
Q=q g(v+w)/g(v), the canonical drift, and original even bounds
lambda<=q<=Lambda. At each declared original birth, the fresh receiver
is eta=g^2/Z2, independent of the retained birth location/color/history.
The original receiver in GLG's reciprocal identity is r=g/Z1.

Use an existing conservative actual law, or the law actually constructed
from an existing original law by GLG. Mix only the original birth records,
then normalize once. On an interval J after all births there is no source
entering the ordinary cohort. The bit I is immutable and S=2I-1.

GLG's one-sided stopped identity supplies, uniformly up to the fixed
physical horizon,

    E exp(a|V_t|^2)<=M<infinity.                         (GIC1)

It is the critical ENDPOINT estimate; no critical maximal exponential
moment is needed here. For the fixed rational tests

    f_c(v)=(e.v-c)/(1+(e.v-c)^2),       c=+1,-1,

GLG's full algebra gives

    |g(v)L_Q f_c(v)|<=C,
    sup_t E|L_Q f_c(V_t)|<=C M.                         (GIC2)

These are expectation bounds. The natural drift and large receiving
rates are unbounded pointwise, and no old pointwise affine sector bound
is asserted. IPC's primitive test uses only the expected quantity in
GIC2, multiplied by ||G||_infinity<=C delta, so that bound is sufficient.

## 2. A sharp-order residual payment from exponential integrability

Let A0 be ANY random variable in [0,2] with E A0=d<=1, and let W>=0
satisfy E exp(a W^2)<=M. Then

    E[A0 W]<=C_(a,M) d sqrt(log(C_(a,M)/d)),             (GIC3)

with value zero at d=0. No independence is assumed.

To prove it, choose R=sqrt(a^(-1)log(C M/d)), with the fixed C large
enough that R is bounded below. Split at W=R. The low part is at most
dR. The exponential tail gives

    E[W 1_(W>R)]
      =R P(W>R)+int_R^infinity P(W>s)ds
      <=M exp(-aR^2)[R+1/(2aR)].

Multiplication by the bound A0<=2 proves GIC3. This estimate can also
be obtained by optimizing Holder over Gaussian moment orders. The
logarithmic square root is material and is not replaced by a constant.

In the actual noisy posterior, A0=|S-r_epsilon(Y)| and
E A0=4B_epsilon. Therefore

    E[|S-r_epsilon(Y)| |e.V|]
       <=C Psi(B_epsilon),
    Psi(b)=b sqrt(log(C/b)),       Psi(0)=0.             (GIC4)

Choose C>=e. Psi is increasing and concave on 0<=b<=1/4, so the same
function applies after a normalized positive physical-time average.

## 3. Entire positive coarsening bound

Keep IPC's Student observation exponent beta>1, nu=beta-1, and its
independent compact positive even coarsening density p0. Thus

    Y_epsilon=x+epsilon Z,
    Y_(epsilon,delta)=x+epsilon Z+delta G0,
    L=delta/epsilon>=1,

with x=e.X, the SAME physical cohort and SAME original bit. Let
b_epsilon=int zeta B_epsilon and
b_(epsilon,delta)=int zeta B_(epsilon,delta), where zeta>=0 is compactly
supported in J and int zeta=1.

IPC's convolved-kernel estimate and GIC4 give

    E|G_t(t,x_t)|<=C L^beta Psi(B_epsilon(t)),
    E|G_x(t,x_t)|<=C L^nu B_epsilon(t).                  (GIC5)

The complete signed test at the two centers retains the SAME coarse
candidate until the sum h_++h_->=1/2 has been used. The collision term
is paid by GIC2, not by a false uniform pointwise rate. Exactly as in
IPC13, that one bounded candidate upper-bounds the actual coarsened
Brier risk. Consequently

    BOX:
    b_(epsilon,delta)
       <=C {delta[||zeta'||_1+M]
                   +L^beta Psi(b_epsilon)
                   +L^nu b_epsilon}.                  (GIC6)

The constants depend on the fixed Gaussian ground, the original row
bounds, the fixed physical horizon and the observation kernels. There
is no dimension/moment-order restriction beta+p<D+2sigma. The full-D
physical law is never replaced by its projected coordinates.

For the extension from compact velocity tests, GLG19 gives a common
dominator C/g(V) for the cutoff generators and Gamma terms. GIC1 pays
that dominator. The position cutoff is removed with the first moment,
and the fixed-width copied equations are justified as in IPC. Thus
the unbounded Gaussian natural row has been explicitly accounted for.

For example, choosing L=b_epsilon^(-1/(2beta)), when delta<=1, gives

    b_(epsilon,delta)
       <=C {epsilon b_epsilon^(-1/(2beta))
                    +sqrt(b_epsilon log(C/b_epsilon))}. (GIC7)

This improves the finite-p ambiguity power, while keeping a genuinely
coarser independent-noise observation.

## 4. A precise scale limitation remains even with Gaussian moments

Suppose both original colors have positive mass and their spatial laws
are uniformly tight on the physical support of zeta. The elementary
Student compact-core argument in IPC gives

    b_epsilon>=c epsilon^nu.                            (GIC8)

Thus GIC7 still coarsens only to a scale tending to zero. More sharply,
for any FIXED delta>0, the explicit temporal payment in GIC6 cannot be
made small simply by taking epsilon to zero. Since Psi is increasing,

    L^beta Psi(b_epsilon)
       >=c delta^beta epsilon^(-1)
                              sqrt(log(C'/epsilon))    (GIC9)

for all sufficiently small epsilon, after adjusting fixed constants.
This is a statement about the displayed UPPER-BOUND PAYMENT, not a
claim that the actual signed temporal current diverges. It identifies
where a further cancellation or a different estimate would be needed.

The exponent beta=nu+1 leaves one inverse spatial scale after the
unavoidable Student observation tail has been inserted. Gaussian
velocity moments remove the finite-p loss, but do not remove this
remaining scale. In particular even a hypothetical stronger
same-Student-family inequality

    b(epsilon L)<=C L^beta Psi(b(epsilon))+C epsilon L

is compatible with b(epsilon)=A epsilon^nu and with the finite PFF
logarithmic-width integral. The actual Student-plus-compact observation
in GIC6 must still be distinguished from a Student width delta; IPC's
additional L^nu comparison cost is unchanged.

The note therefore supplies an actual-law Orlicz coarsening estimate,
not a complete native current clock, spatial absolute continuity, or
two-color communication. Any Gaussian rebuild must separately retain
the original source weights, reward, true exits and full affine drift.

Sources: GLG27 v1, 6b1c9bd46e05b4bc651b473158e90b86c73b57b8,
independently audited in
`../audits/audit_pressure_localized_reciprocal_gaussian_ground.md`;
IPC27 v1, 5f2eb46d920a092f5d9260846bff22c8633a1249, independently
audited by `/root/joint_current` at
`../audits/joint_current_audit_integrated_positive_coarsening.md`.
The Gaussian native-source investigation is separate from these two
actual-law inputs.
