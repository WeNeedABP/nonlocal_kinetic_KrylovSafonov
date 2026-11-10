# Independent audit of the bounded one-sided reference potential

Date: 2026-11-10 UTC. Reviewer: /root/transport_alternative.
Verdict: **NO_GAP_FOUND in the stated auxiliary and source/BV scope.**

Reviewed exact source:
notes/bounded_one_sided_reference_power_potential_and_source_payment.md,
Git blob eac97c5503aef4ae3a4c8e34e9c179c865c9896e (BRP).

Sources read for this audit include BSC v2
88882729ae4723847f06e644d59d3a4c33dbae9e; NMS
dd50b8948b8b2512961c1e24f83f2c74c042882b and its written root
audit 7046edaa8e95cac95fa1aa56986cde156482ef55; LFC v2
df1a5eba2e069c9084e513f7fdac5e80701ea37e; and ODP v2
2429ceb94d046220dae172e51c0ea92b53479684. CMN
7f96b16c3936fb297c9f8263bb946223730e0f36, MET
80f3cf15137f7752bf8904da876eb90bc2a4e544 and FJL
7b4cfd3d0219ede91650e08e6b8a9e1a28367142 were checked for the
specific prior potential scope.

## 1. Hessian, determinant and positivity

For a linear raw-density direction, b=delta u and
d=delta P/P-delta Q/Q. The ratio r=Q/P has first derivative
-rd. The terms involving delta P/P cancel in the second
derivative of the homogeneous perspective, giving exactly

\[
D^2\Psi/P=H''f b^2-2H'rf'bd+Hr^2f''d^2.
\]

For f=1+gamma-gamma r^(-a), f'>0 and f''<0. Negative
semidefiniteness follows if
H(-H'') f(-f'') >= (H'f')^2. The binary power ratio is at least
(1-p)/p, so it suffices that

\[
(a+1)(1-p)(1+\gamma)
\ge\gamma r^{-a}[(a+1)(1-p)+pa].
\]

The worst ratio is r=c. Solving the strict inequality gives
exactly BRP3. The same condition implies
(1+gamma)c^a-gamma>0, and hence f(c)>0. The determinant and
the positivity condition have not been checked independently
with incompatible constants.

The cone Q>=cP is convex, and the function is degree one.
Its bounded f factor makes the stated extension to zero colors
and zero total P continuous. The result is not a claim about
physical ellipticity or a signed heterogeneous generator.

## 2. Regularization, size and derivatives

The map (P_0,P_1)->(P_(0,eta),P_(1,eta)) is positive and
linear, leaves P unchanged, and therefore preserves concavity
on the same cone. The first- and second-derivative factors
(1-eta) cancel from the binary power ratio, so no new gamma
constraint is needed.

The identity
U_eta=(1-eta)^2U+eta(2-eta)/4 gives the upper bound
H_eta<=U^p+(eta/2)^p by subadditivity for p<1.
Together with int P U^p<=M^(1-p)R^p and
U^p>=4^(1-p)U, it gives BRP12 with the written lower factor.
This is sufficient for the native fine and coarse faces.

The raw derivatives are precisely
h_i f-H_eta r f' and H_eta f', where
h_i=H_eta+(i-u)H_eta'. Both f and r f', and also f',
are bounded on r>=c. Since |H_eta'|<=C eta^(p-1),
the global derivative bounds BRP14 follow, including as
Q/P tends to infinity. Integrating along the convex cone
gives the L1 variation bound; no lower bound on P is needed.
For Q=Kcal P the adjoint term in BRP17 is correct and stays
bounded because Kcal is a positive mass-preserving kernel.
The explicit moving-K term BRP18 has the correct coefficient
and is deliberately retained.

## 3. Actual BSC source and changing age

BSC's mixture is Xi_h=(1-h)mu+hnu_h, whose physical source is
B-nu_h, WITHOUT an extra 1/h. BSC17 gives the colored variation
norm C h/tau AFTER the exact common ballistic observation.
Thus multiplying by the bounded composite gradient really gives
C eta^(p-1)h/tau as in BRP20. The reference source is the same
linear map applied to that signed population source. No product
source is identified with an ordinary ballistic prior.

BSC24 gives E|partial_h W_h|<=2 for the actual count weight.
The observation/reference are held fixed in h, so their
population variation norms and BRP17 give BRP21. With
h=epsilon_* tau^M, M>=1 and epsilon_* small enough for h<=tau,
the integrals of h/tau and |h'| are O_M(epsilon_*), uniformly
in the positive fine floor. This reconstructs BRP22.

Taking eta=alpha^k CONSTANT on the characteristic avoids a
regularizer derivative. The condition a_*>k(1-p) is exactly
what makes epsilon_* eta^(p-1) vanish. The regularized native
fine bound tends to zero at a polynomial observation floor.
All parameters are fixed before the classical/true-exit limit,
as required by the source.

## 4. Field-only variation

In LFC's actual stopped-field record, a field-only change
increases the success density and decreases the failure density
by the opposite amount, while leaving total P fixed. Since the
reference depends only on total P, its variation is zero for
this operation. The difference of the two raw derivatives is

\[
\partial_{P_1}\Psi_\eta-\partial_{P_0}\Psi_\eta
=H_\eta'(u)f(Q/P),
\]

bounded by C eta^(p-1). NMS's actual natural-law BV estimate
therefore proves BRP23. This uses the actual changed field drift,
not the original drift under a new label. Its uniform count bound
permits the prescribed positive source-age schedule.

BRP23 is explicitly only this BV term. A simultaneous physical
field/output jump has its own cross term, and the extended reset
birth uses the actual receiving field value. The source does not
claim those terms were removed by this calculation.

## 5. Scope and prior work

CMN's comparable-reference tensor potentials, MET's sublinear
overlap correction and FJL's aligned mark identity do not state
this specific bounded one-sided degree-one family or the present
absolute BSC source transfer. Their existence also does not imply
the missing physical coefficient estimate here.

The positive common-flow defect follows from joint concavity and
homogeneity, but the actual observed conditional incoming rates
can differ between colors and the reference. The heterogeneous
sender remainder remains ODP15 with this new potential. Static
reference domination does not pay BRP18 or the reference's
physical/copy evolution.

The source's final limitations are correct: this is a useful
potential and source/BV interface, not a target theorem or a
complete live-field current estimate. All identities were checked
from immutable connector reads after the local runtime outage;
no local execution or numerical validation is claimed.
