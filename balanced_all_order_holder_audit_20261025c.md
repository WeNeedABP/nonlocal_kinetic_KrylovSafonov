# Whole-proof audit of the all-order balanced-subclass estimate

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen candidates, actual provenance, and verdict

CANDIDATE_VERSION:

- `balanced_all_order_holder_20261025c.md` (BAH), first read at Git blob
  `e0fb4484bc36f148b10af7072113ddbb0b5bbfef`; the repaired complete source
  audited here is blob `f52659d22d110db5703c3ca297da2c3fe99158f6`, SHA-256
  `8ca1f26f0d2456be60f53d21e716f380a381a9ee72f6c35b31042e92f7d606e9`.
- `balanced_sector_and_cutoff_20261025c.md` (BSC), clarified blob
  `368074aafba130290435b04216d8bf0380c440c8`; its complete auxiliary
  reconstruction is in the separate BSC audit written by this reviewer.
- `barrier_parameter_repair_20261025c.md`, blob
  `8e1c2ab75ecadcaae56ef4d977433d38855a4c95`, read completely and
  reconstructed independently, including all geometric parameter choices.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate LLM reviewer from the BAH/BSC
author and from the author of the independent barrier repair. Assigned by
`/root` to review the full analytic substitution after reviewing BSH's
direct subcritical theorem application. Read the complete exact target,
the complete BAH source before and after the barrier repair, complete BSC,
and the independent repair note. Read the primary source locally as PDF
text: Imbert--Silvestre, arXiv:1608.07571v3, 21 February 2019, including
Proposition 2.2, the complete barrier construction in Section 7, the
propagation statements and barrier branch in Section 9, the geometric
covering statement and its kernel-independent context in Section 10,
and both main-proof subsections in Section 11. Also checked the weak
formulation and analytic lemmas being replaced. The local PDF SHA-256 is
`563fb5d132e44bcefef8576b5b90d9e199b1433c3fad4899f2fc15fb6f3ef74a`.
The reviewer found the missing barrier parameter factor independently;
root then communicated the same finding and a proposed repair. The
revised repair was checked by calculation, not accepted on that report.
No new subagent, numerical certificate, or formal verification was used.
Source and checkpoint files were not edited by this reviewer.

SCOPE_CHECKED_AND_NOT_CHECKED: the complete proper-subclass conclusion
BAH1.2 for all 0<sigma=2s<2 under the stated global increment-even stable
extension with exact distributional transpose balance. This is a proof
substitution into selected primary-source geometric arguments, not a
direct application of Theorem 1.5 with its original hypotheses. No
pointwise transpose PV or antisymmetric first-moment bound is added.
The original unrestricted target, which lacks this balance hypothesis,
is not resolved. This audit does not certify an extension theorem for
arbitrary target kernels or formalize the primary paper in a proof system.

VERDICT: **NO_GAP_FOUND in the repaired complete subclass proof.**

GAP CLASSIFICATION AND REPAIRS: the initially cited barrier construction
could not be imported unchanged. Its fixed A=5+1/sigma loses a required
factor t0 in the spatial boundary drift and fails for sufficiently small
t0. This was a load-bearing gap in the original BAH5 citation, not merely
notation. Revised BAH5 now supplies a complete direct proof with
A=(5+1/sigma)/t0, permits the necessary p(t0) dependence, and verifies
initial/later/support geometry. In addition, the primary propagation
paragraph's printed barrier horizon 3/2 need not cover its stated time
2^sigma after shifting by 1/2; revised BAH6 uses 2^sigma+1/2. Both repairs
are checked below. The compact-domain weak formulation clarification
from the BSH review is retained in BAH7. No remaining material gap was
identified in the stated subclass scope.

## 1. Analytic input: balance replaces the source's cancellation assumptions

The BSC proof establishes, uniformly at almost every (t,x),

    |E(f,g)|<=C ||f||_(dot H^s)||g||_(dot H^s),
    E(f,f)=(1/2) integral integral |delta_w f|^2 K
                       >=c ||f||_(dot H^s)^2.

Its dyadic proof uses increment-even second differences for the low-input
frequency estimate and distributional balance to exchange the two input
frequencies. The mixed-increment off-diagonal decays are summable for
every 0<sigma<2. Thus no coefficient derivative or unproved first-moment
bound is hidden in the H^s-to-H^(-s) operator assertion.

For smooth convex gamma, the tangent inequality gives
L gamma(u)>=gamma'(u)Lu at every base point where the classical
expression is evaluated. Compact truncations converge locally in H^s
under smooth positive-part approximation; the sector bound passes
the operator term to the limit. Bounded exterior values are handled
by the stable tail, not exterior derivatives. This verifies the
truncations used later without a pointwise adjoint operator.

Testing a nonnegative compactly supported subsolution
(T-L)G<=H against G gives

    (1/2)d_t||G||_2^2+c||G||_(L_x^2 dot H_v^s)^2
       <=||H||_2||G||_2.

Young and Gronwall provide both the time supremum of L2 and the
inhomogeneous L2_t H^s_v bound in BAH3.3. Rewriting against the constant
fractional Kolmogorov operator gives the source
H+LG+(-Delta_v)^sG in L2_(t,x) H^(-s)_v. Proposition 2.2 of the primary
source supplies an exponent p>2: its upper admissible exponent exceeds
2 for every s>0. Comparison with its exact solution is justified by
the positive Kolmogorov kernel, equivalently by the symmetric energy
maximum principle for the difference. Since that exact solution is
above G>=0, its Lp bound also bounds G. This proves BAH3.4 with precisely
the source space required by Proposition 2.2 and no variable-kernel
assumption imported from its other sections.

## 2. Direct cutoff truncation and the first De Giorgi implication

For 0<=u<=1 globally in velocity, set w=u+phi-1 and G=w_+. Its support
has a collar inside the compact x,v support of phi. At a base point
where w>0,

    G(v')-G(v)>=w(v')-w(v),

so LG>=Lu+Lphi. At a point where G=0, LG>=0, while its transport
derivative is zero almost everywhere. Consequently

    (T-L)G<=(Tphi-Lphi)1_{G>0}.

The outgoing even C2 estimate bounds Lphi by C delta^(-2). The
transport term is also bounded by this quantity on the fixed bounded
velocity support of the cutoff. Smooth convex approximations preserve
compact support and converge in the necessary local energy space; outside
the spatial collar there is no boundary transport distribution. Thus the
global subsolution BAH4.1, including its positive-set-supported L2 source,
is legitimate for every sigma<2.

Applying the preceding gain estimate gives BAH4.2. For the iteration,
let d_k=(ell_k-F)_+, ell_k=1+2^(-k). On {F<ell_(k+1)},
d_k>=2^(-k-1), hence that set has measure at most C4^k A_k.
The selected initial time has squared L2 norm at most C2^k A_k.
BAH4.2 with cutoff gap of order 2^(-k) therefore yields an Lp norm
squared bounded by C B^k A_k. Hölder on its positivity set gives

    A_(k+1)<=C B^k A_k^(2-2/p)
               =C B^k A_k^(1+epsilon), epsilon=1-2/p>0.

The induction threshold displayed in BAH4 is correct: substituting
A_k<=C0^(-1/epsilon)B^(-k/epsilon-1/epsilon^2) into the recurrence
reproduces the same expression at k+1. Since A_0 is bounded by a
constant times the measure of the initial low set, this is the required
measure-to-pointwise conclusion for a nonnegative supersolution. No
commutator from primary Lemma 4.11 is required in this chosen route.

## 3. Fragile barrier step: direct reconstruction of the repair

Choose a radial nonincreasing C^(1,1) cutoff psi, equal to one on B_(1/2),
positive in B1, zero outside B1, and quadratically vanishing at its
boundary. Its outgoing operator is uniformly bounded for all even stable
kernels by the symmetric second-difference estimate. The lower extremal
operator M^- is continuous on its translates: increments below r cost
C r^(2-sigma), while the complementary integral has an integrable tail
and follows uniform convergence of the translated function. At |e|=1,
psi(e)=0, so the lower stable bound on receiving points in B_(1/2)
gives M^-psi(e)>=c lambda>0. Continuity therefore gives positive lower
extremal values on a fixed inner boundary collar.

Put a=1+1/sigma, b=1/sigma, B=5+1/sigma=a+4, and A=B/t0 with
0<t0<=1. For Phi2=psi(X)psi(Y), Y=V-A X, direct differentiation gives

    [-a X.grad_X-b V.grad_V+t0 V.grad_X-t0 M^-_V]Phi2=T1+T2,
    T1=psi(X){[A(1-B)X-(B+b)Y].grad psi(Y)-t0 M^-psi(Y)},
    T2=psi(Y)grad psi(X).[4X+t0Y].

The coefficient of X in T1 follows from
A[a-(t0A+b)]=A(1-B), so the displayed algebra has been checked,
including all t0 factors. Where grad psi(X) is nonzero and the other
cutoff is positive, |X|>=1/2 and |Y|<1. Since psi'<=0,

    grad psi(X).[4X+t0Y]
       <=psi'(|X|)(4|X|-t0)<=0.

Thus T2 is nonpositive globally. The vector in T1 is bounded for a
fixed t0. Near |Y|=1, grad psi(Y) tends to zero while M^-psi(Y) stays
positive, so a sufficiently thin collar gives T1<=0 there. On the
remaining region psi(Y)>=delta0>0, T1 is at most C(t0)psi(X), which is
absorbed by p Phi2 once p>=C(t0)/delta0. Where a cutoff vanishes, its
gradient vanishes and the remaining nonlocal term is nonpositive.
This proves `-p Phi2+T1+T2<=0` everywhere. The dependence of p on t0
is necessary and is retained.

Define

    Phi3(t,x,v)=[t0/(t+t0)]^p
       Phi2([t0/(t+t0)]^a x,[t0/(t+t0)]^b v).

Order-sigma homogeneity of the extremal class gives exactly

    (T-M^-)Phi3=[t0/(t+t0)]^p/(t+t0)
                                     [-p Phi2+T1+T2](X,V)<=0.

This calculation is valid for the entire outgoing increment-even stable
class, independently of transpose balance. Each actual kernel belongs
to the extremal class at its frozen base point, hence L Phi>=M^-Phi.

For the final kinetic scaling take rho=min(r,1)/[2(A+1)] and
eta=rho^sigma t0. Initially |x|<rho^(1+sigma)<=r^(1+sigma) and
|v|<rho(A+1)<=r. At physical time t the exact cutoff arguments are

    X=[t0/(t+eta)]^a x,
    Y=[t0/(t+eta)]^b [v-Bx/(t+eta)].

For t>=tau and the desired target ball, both arguments are uniformly
small as t0 decreases to zero, independently of rho. Choose t0 first
so they lie in B_(1/2); only then choose rho. This yields the positive
lower value [eta/(T+eta)]^p on the requested later set. For all t<=T,
the support lies in

    |x|<[(T+eta)/t0]^a,
    |v|<(A+1)[(T+eta)/t0]^b.

These are finite structural geometric radii. The support choice needs
no ellipticity-dependent t0; ellipticity enters p and the positive
lower value. This verifies both the BAH repair and root's separate
repair note. The latter's stated initial B_r spatial containment can
in fact be strengthened to B_(r^(1+sigma)) by the same rho<=r inequality.

The original printed fixed-A choice fails because T2 is positive of
first order in the distance to the spatial support boundary when
t0A<a, whereas the amplitude and T1 factors there are only quadratic.
The repaired calculation resolves that specific failure rather than
assuming the printed source sign.

## 4. Comparison and the selected primary-source dependencies

The positive part of barrier minus a nonnegative supersolution is
compactly supported in x,v and is itself a zero-source subsolution.
Its initial energy vanishes. The coercive energy estimate forces it to
remain zero, giving the needed comparison. Thus the barrier's comparison
interface is also supplied within the balanced setting.

The retained primary-source route has the following verified interfaces:

| Primary step | Input used in the repaired proof |
| --- | --- |
| Proposition 2.2 | Constant fractional Kolmogorov source in L2 H^(-s), supplied by sector plus energy |
| First De Giorgi input of Lemma 6.6 | Direct compact truncation and superlinear recurrence in BAH4 |
| Section 7 barrier | Direct corrected construction above; no unchanged appeal to Lemma 7.8 |
| Lemma 9.1 barrier branch | Earlier pointwise lower bound plus the corrected later-positive barrier |
| Corollaries 9.2--9.3 | Iteration and invariant kinetic translation/scaling of the propagation statement |
| Section 10 covering result | Measurable sets and slanted-cylinder geometry; no kernel condition |
| Section 11.1 | Propagation plus covering, affine time removal of the bounded source |
| Section 11.2 | Weak Harnack, outgoing exterior-tail estimate, and scale-invariant oscillation iteration |

For the propagation call, choose r=1/2 to fit the earlier lower-bound
region, target radius R=2, delay tau=1/2, and horizon
T_bar=2^sigma+1/2 after shifting the earlier time -1/2 to zero. This
covers every required later time in [0,2^sigma]. The printed 3/2
horizon is not silently reused. All support radii remain structural.

The transformations in BAH6 preserve the balanced class: velocity
translation and dilation preserve increment evenness and stable
amplitudes, and a change of test variables preserves the zero
distributional integral of Lphi. The source scales by r^sigma. The
source-free weak-Harnack reduction adds an affine time function and
uses only L1=0. The later superlevel covering iteration has no remaining
bilinear-form or adjoint-cancellation input.

For the negative exterior correction, the outgoing upper bound gives,
uniformly for base velocities in the relevant inner ball, an integral
bounded by a structural multiple of

    integral_2^infinity [(r/2)^alpha0-1]r^(-1-sigma)dr.

It is finite for alpha0<sigma and tends to zero as alpha0 decreases
to zero. Thus the source's exterior truncation step applies without
an incoming or adjoint estimate. The oscillation exponent may be
chosen below sigma, so rescaling the amplitude never enlarges the
small source beyond its allowed normalization. Section 8, the source's
kernel extension, its first-moment cancellation lemma, and its
commutator estimates are not used on this selected path.

## 5. Exact target-shaped domain and norm conclusion

As in the repaired BSH interface, work on fixed small kinetic cylinders
compactly inside the target's original equation domain. Local classical
C2 velocity regularity and even symmetric differences justify the
operator and weak form also for sigma>=1; bounded tails handle all
exterior receiving velocities. This avoids assuming energy integrability
up to the original outer boundary. The extended kernel agrees at every
original base velocity where the PDE is used, so the equation itself
is not changed.

Uniform cylinder oscillation bounds compare nearby target points in
a common backward cylinder. On |v|<=1/2, an ordinary separation delta
has sheared spatial separation at most C delta, and is covered by a
kinetic radius at most C delta^(1/(1+sigma)). Thus a cylinder exponent
beta gives an ordinary Euclidean exponent beta/(1+sigma), reduced if
necessary. Equal-time pairs may be placed below an arbitrarily slightly
later top time still below 1; distant pairs use the supremum bound.
The compact-cylinder constants and all coordinate transformations are
structural. Consequently the estimate holds on the entire stated
(1/2,1) times B_(1/2) times B_(1/2), with exactly the essential norms
of f on D and h on Q. Classical continuity identifies the a.e. weak
representative with the displayed interior function.

## Permitted conclusion

The repaired argument establishes the claimed Hölder estimate for the
globally extendible, increment-even, distributionally transpose-balanced
subclass for every 0<s<1, with constants depending only on the stated
structural parameters. It does not assume pointwise transpose PV balance
or a uniform antisymmetric first moment. This is a substantive subclass
result and remains strictly narrower than the original target. Its
sector/coercivity step depends on the additional balance, so this audit
does not remove the unresolved interface for general target kernels.
