# Independent audit of the subcritical balanced-subclass theorem

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Versions, provenance, scope, and verdict

CANDIDATE_VERSION: initial `balanced_subcritical_holder_20261025c.md`
Git blob `1bbade8ddc371405a2489e2db54665eb8faffc08`; revised source after
the localization clarification has Git blob
`0a90a58b48a5a18552d5bd61d55cacc78e66f2a9` and SHA-256
`d3fcfb87cc8efc34d71847453e23adc36a06bd200280783d7622f5eacb788ca0`.
Both local source versions were inspected and independently hashed.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent LLM worker from the author,
assigned by `/root` to check the exact primary-source application. Read the
complete candidate, the relevant BSC identities, and the primary source
locally downloaded as `imbert_silvestre_1608.07571.pdf` with its extracted
text `imbert_silvestre_1608.07571.txt`. The extraction identifies
arXiv:1608.07571v3, 21 February 2019. Inspected the complete statement of
Theorem 1.5, assumptions (1.3)--(1.7), Definition 5.7 and its surrounding
form-domain discussion, and the Section 11.2 oscillation/Hölder conclusion.
Also inspected ARI2's balanced-shell construction to check the examples.
No additional agent or numerical/formal certificate was used. No source or
checkpoint file was edited by this reviewer.

SCOPE_CHECKED_AND_NOT_CHECKED: the theorem for 0<sigma=2s<1 with all three
explicit extra global-extension/balance hypotheses in BSH1. The estimate
has the original target's domain and norm form, but applies only to that
proper subclass. This audit does not establish the unrestricted target,
the all-order extension, or a derivation of pointwise transpose PV balance
from distributional balance.

VERDICT: **NO_GAP_FOUND in the revised subclass proof.**

GAP CLASSIFICATION AND REPAIR: the initial BSH4 inferred the source's full
weak-solution domain from merely local classical regularity without
addressing outer-boundary energy integrability. That was an incomplete
domain-interface justification, not a false kernel estimate or a
counterexample to the subclass conclusion. The revised BSH4 uses fixed
small kinetic/Galilean cylinders compactly contained in Q, verifies the
transformed hypotheses, and compares nearby interior pairs there. This
explicit localization closes the issue. The reconstruction below checks
the repaired argument.

## 1. Exact primary theorem interface

Primary source: C. Imbert and L. Silvestre, *The weak Harnack inequality
for the Boltzmann equation without cut-off*, arXiv:1608.07571v3,
https://arxiv.org/pdf/1608.07571, Theorem 1.5 on printed page 4.

The theorem assumes a nonnegative kernel satisfying coercivity (1.3),
both tail bounds (1.5), and local zeroth transpose cancellation (1.6),
with Rbar=2. When s<1/2, it additionally requires directional
nondegeneracy (1.4); the first antisymmetric moment condition (1.7) is
required only in the other range s>=1/2. Its equation is imposed on
(-1,0] times B1 times B1, while f is essentially bounded on the same
time-space strip with all velocities. Its estimate is on
(-1/2,0] times B_(1/2) times B_(1/2), with bounded source h, and has
the stated Hölder-norm form. Thus no missing first-moment hypothesis
is being assumed in the subcritical application.

All source constants after the kernel comparisons below depend only on
d,s,lambda,Lambda. The source's Hölder exponent may be reduced if needed;
the requested conclusion is existence of an exponent in (0,1), not
preservation of a particular numerical exponent. In particular, even if
one reconstructs the Section 11 proof through kinetic cylinder oscillation,
on bounded velocity sets its kinetic modulus yields an ordinary Euclidean
Hölder exponent, for example after dividing the cylinder exponent by
1+sigma. This is consistent with the theorem's ordinary C^gamma statement.

## 2. Kernel assumptions reconstructed

For compact smooth phi, the pointwise jump product rule is

    L(phi^2)=2 phi Lphi+integral (phi(v+w)-phi(v))^2 K(v,w)dw.

Its cross integral is absolutely integrable. Distributional balance
applied to phi^2 therefore yields

    -integral phi Lphi
       =(1/2) integral integral (phi(v+w)-phi(v))^2 K(v,w)dw dv.

The lower stable bound proves source (1.3) with a structural multiple
of lambda, without its allowed lower-order L2 loss. The standard form
extension, or the explicit BSC sector argument, extends this statement
to its energy domain. Pair symmetry is not used.

For any unit vector e,

    integral_(|w|<r) ((w dot e)_+)^2 K(v,w)dw
       >=lambda r^(2-sigma)/(2-sigma)
                   integral_(S^(d-1))((theta dot e)_+)^2 dtheta.

The sphere integral is positive and independent of e, proving (1.4)
uniformly at every required velocity. The stable upper bound also gives
both outgoing and incoming tail estimates with constant
C(d,sigma)Lambda r^(-sigma); the incoming estimate follows from the
same pointwise comparison after holding its receiver fixed. Restrictions
to the source's base ball can only reduce that integral.

Increment evenness identifies

    K(v+w,v)=k(v+w,w)|w|^(-d-sigma).

Thus BSH1.1 is exactly the full incoming-minus-outgoing transpose PV
being zero. For the source's local radius Rbar/8=1/4, its outgoing-minus-
incoming PV is minus the complementary full tail. The tail is absolutely
integrable and has absolute value at most

    2 Lambda integral_(|w|>=1/4)|w|^(-d-sigma)dw,

a structural constant. This is (1.6), with the correct radius and sign
irrelevant after the absolute value. The pointwise/PV assumption is kept
distinct from the distributional balance used in coercivity. For weak
solutions the hypotheses and kernel integrals have their almost-everywhere
meaning; exceptional parameter null sets do not contribute to the form.

The globally defined extension is an actual additional assumption. It
supplies incoming values and the coercive form beyond the original
outgoing-base region. Agreement with the target kernel at base v in B1
for every receiver ensures that it does not change the operator in Q.

## 3. Localized weak-solution membership and scaling

Definition 5.7 imposes an energy-space weak formulation, not merely
pointwise existence of Lv f. Local C1/C2 smoothness need not control
derivatives up to the original cylinder's outer boundary. The repair
correctly avoids making that inference.

Choose a fixed r depending only on sigma such that r<=1/8 and
r^sigma<=1/16. At a target interior point (t0,x0,v0), use

    t=t0+r^sigma tau,
    x=x0+r^(1+sigma)y+r^sigma tau v0,
    v=v0+r w.

The transformed unit cylinder lies a positive structural distance from
t=0, |x|=1, and |v|=1; its top time t0 is strictly below 1. For example
t>=1/2-1/16>0, |v|<=1/2+1/8, and
|x|<=1/2+r^(1+sigma)+r^sigma/2<1. A slightly enlarged compact cylinder
also remains inside Q. All exterior transformed velocities are available
from D, since the time-space map does not depend on w.

Under this transformation,

    (partial_tau+w dot grad_y)f_transformed
       =r^sigma (partial_t+v dot grad_x)f.

The transformed kernel is r^(d+sigma) times the original kernel under
the inverse velocity coordinate map. Its stable amplitudes remain
between lambda and Lambda. Increment evenness, full transpose PV
balance, and distributional balance are preserved by changes of
variables; the transformed source is r^sigma h. Therefore the same
primary theorem parameters apply on every such cylinder.

On the compact enlarged physical cylinder the stated classical
regularity supplies finite local derivative bounds. In the subcritical
range, first velocity differences are absolutely integrable near zero;
bounded exterior data and stable tails handle the complement. Local
fractional energy is finite, and a compact velocity extension supplies
the H^s component required by Definition 5.7, with the remaining
exterior part bounded. Time continuity and the transport term's local
H^(-s) membership follow from classical regularity and the equation.
Multiplying by test functions and then extending by energy density
therefore gives the required weak formulation on the transformed
cylinder. No quantitative derivative bound enters the resulting theorem
constant, and no exterior velocity derivative is required.

## 4. Entire requested interior and norm constants

For two sufficiently close target points, use the later point as the
top center of a small cylinder. Their time separation, velocity
separation, and sheared spatial separation are then smaller than the
fixed output half-cylinder radii. The bound on |v0| makes a fixed
structural Euclidean closeness threshold sufficient. Equal-time pairs
can be handled directly by the source's included top face, or by
taking a top time slightly later and using continuity. Thus the
localized estimates compare all sufficiently close interior pairs,
even when their times approach 1 from below. Pairs farther apart are
controlled by twice the L-infinity norm divided by the fixed separation
threshold to the resulting exponent. This proves the global Hölder
seminorm on exactly the requested open interior.

The coordinate changes and their inverse Lipschitz constants depend
only on the fixed structural r and the bound on v0. The transformed
essential norms are bounded by the original strip norm and r^sigma
times the original source norm. Classical interior values agree with
the continuous representative of the weak solution. Null changes of
exterior velocity values do not affect the kernel integral. Therefore
the conclusion uses exactly the stated essential norms, with no
replacement by an uncontrolled pointwise exterior norm.

## 5. Examples and final scope

ARI2's even shell profile q satisfies
integral q(r)(cos r-1)|r|^(-1-sigma)dr=0. For the amplitude/phase family
in BSH5, the incoming cosine shift expands into this balanced cosine
term and an odd sine term, whose integral vanishes. This proves both
balance interpretations for every fixed finite shell collection.
Disjoint shell supports keep the pointwise amplitude bound independent
of the number of shells. Measurable time/space amplitudes and phases
do not change the frozen-parameter calculation.

The revised proof therefore establishes its stated proper subclass
result for 0<2s<1. It adds real extension and balance hypotheses to
the original target; no audit label here removes those hypotheses.
For sigma>=1, the first-moment source condition requires a different
argument or full proof substitution, and that ambitious extension is
outside this audit.
