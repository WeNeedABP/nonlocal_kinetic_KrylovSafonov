# Audit of compact shears on the original natural law

Date: 2026-11-16 UTC. Reviewer: `/root/fourier_extension`.

CANDIDATE_VERSION: CSL v1,
`../notes/native_compact_shear_same_law_and_anchor_information_reduction.md`,
Git blob `11ad258fdecac3be69c822fb36ec92fced6251de`.

VERDICT: **CHECKED / NO_GAP_FOUND in the stated same-law auxiliary
reduction.** The actual collision current and conditional-shear flux can
be made small while a common source entropy floor survives. The upper-
anchor score remains a real positive debit and is not paid by the
native own-bit terminal estimate.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker mathematical
reconstruction, not external certification or formal verification.
I previously audited OAH, LBE, CAP, OPD, LBV and CBV and authored EOF.
Before CSL was supplied I independently discussed with its author a
large-center shear probe and the surviving upper-anchor hazard. I did
not author CSL's same-law construction, tail estimate or compact-profile
collision calculation. I read the complete frozen note and reread the
exact GSL source/fine-face and NLA prefix statements on which it relies.

## 1. Literal source and physical law

The source measure is precisely GSL6: genuine later product resets
with receiver eta=r g_*/a_* and original spatial marginal mu_i^X(s).
Its physical descendants remain on the same q^g law. Sampling e and
the true future anchor T afterward does not modify those descendants.
Thus the source count, immutable colors and GSL3 conditional future
work are retained. The natural receiving rate

    a_v(w)=q(r,x,v,w)g_*(v+w)/g_*(v)

is generally non-even, as the candidate explicitly states. In the
parameter adjoint, the original state v and row q are frozen while
e is translated. This makes a_v independent of e and justifies
CSL11. No original receiving state or q-value is replaced by an
auxiliary one.

NLA7, with the source receiver exactly eta, is

    dQ^g/dP^q =g_*(V_r)/a_* exp[-int_s^r V_(q,delta)],

relative to the original cutoff law started with receiver r. Its
potential is uniformly bounded at every cutoff by paired small
marks and the full large tail. For each normalized source the
original law is a probability, so restricting |V_r|>V immediately
gives CSL7. The estimate is uniform in the original spatial source
point. It is a retained ground bound, not a first-moment estimate
for the untransformed stable velocity.

## 2. Source floor and the compact profile

Since E>=4R, pi_(E,R) is supported strictly inside positive e. Its
division by e^2 and zero extension give a smooth compact chi; no
positive pointwise relative-derivative bound is claimed. The live
kernel is chi(e)(Le-xi)_+ on xi>0, obtained from dT=dxi/e and
B-T=(Le-xi)/e. This checks CSL5 exactly.

At birth, e=z-v and T-s=(x-y)/e. The Jacobian in the anchor variable
is 1/e, which yields CSL8. Choose the retained source positions and
velocities in fixed compacts. For z in the stated interval near E
and R large enough, e lies in the central half of pi's support, so
pi(e)>=c/R. For y in [-Eb',-Ea'], E/R and E/X0 sufficiently large
place every retained age in [a,b]. The anchor factor is bounded below
by c_B and 1/e>=c/E. GSL8 then gives b_i>=c/(ER) for both colors
on one receiving set of measure at least c ER, at each source time.

The clipped perspective entropy is nondecreasing in each coordinate
because its supergradient components are nonnegative. Two lower
density bounds therefore imply a fixed positive integral of Phi_eta,
independent of E,R in the stated range. This verifies CSL9 without
assuming an upper density bound for the original source measures.

## 3. Integrated full-mark collision estimate

Integration in xi gives ||m||_1=L^2/2. Its first parameter derivative
has the amplitude derivative and the ordinary hinge derivative. The
second has the two ordinary terms and the positive joint hinge measure
L^2 chi(e)delta_(Le)(d xi). Integrating in xi reduces their variation
bounds to the stated integrals of e^2|chi''|, e|chi'| and chi.

For chi=pi/e^2 these are bounded using

    int |pi'|<=C/R,  int |pi''|<=C/R^2,
    e comparable to E on its support, E>=4R.

Thus ||D_e m||<=C L^2/R and ||D_e^2m||<=C L^2/R^2, including
the hinge term. All these are global integrated bounds; a pinched
slice need not obey a pointwise adjoint inequality.

For small marks, the even q pair separates into a symmetric
ground-ratio coefficient times a centered second difference and
an antisymmetric coefficient times a first difference. The first
coefficient is uniformly bounded and the second is O(|w|), by the
ground's relative derivatives. Hence their integrated bounds are
C|w|^2 L^2/R^2 and C|w|^2 L^2/R. This is integrable against the
full stable small-mark measure for sigma<2. The second term is
exactly where the natural drift is retained; ignoring it would
give a false faster rate in some cases.

For |v|<=V the ground ratio is bounded by C_V for all marks, and
the first-variation translation bound gives
||m(e-w)-m(e)||_1<=C L^2 min(1,|w|/R). Its large-mark integral
is O(R^-sigma), O(log(2R)/R), or O(R^-1), according as sigma is
below, equal to, or above one. This proves CSL12.

For arbitrary v, use the uniform natural large-mark total rate
instead, giving the rough C L^2 bound. Split the actual original
path mixture at |v|=V, apply CSL7 to the remaining mass, and then
integrate time. This proves CSL13 with no dependence on E or the
microscopic cutoff. Bounded clipped scores give CSL14. The order
V first, then R, is explicit and necessary; C_V is not declared
uniform as V increases.

## 4. The shear-prior flux, including the true boundary

At fixed original path, differentiation of its offset observation
in the remaining age gives partial_tau n^tau=partial_y n^(tau,1).
Integrating the weight L-tau retains the lower endpoint l=L n^0
and the zero upper endpoint. Therefore

    partial_y g_i^(1)=K_i-l_i.

Both K_i and l_i have mass L times the original live source-path
mass. Their difference has variation at most twice that quantity,
independently of E. This checks the important distinction between
the O(E) mass of g_i^(1) and the O(1) derivative bound.

At a positive physical cutoff the finite-history/source-velocity
Jacobian argument gives the densities required for the L1 derivative
and entropy chain. This does not assume a uniform physical density.
Consequently g_i^(1) belongs to W_y^(1,1), and the integrated
perspective chain rule with its own posterior ptilde vanishes.

The actual compact support gives
(E-R)g_i<=g_i^(1)<=(E+R)g_i. For every nonzero component, the
posterior ratio is between kappa_E^-1 and kappa_E. Adding the
same eta floor preserves this inequality: each endpoint is obtained
by adding a nonnegative quantity whose ratio is one. Both score
logarithms therefore change by at most log kappa_E; their absolute
coefficients sum to one. This proves CSL16 uniformly in eta,
including zero components by the common convention.

Subtract the zero Sobolev chain for ptilde and use the derivative
variation bound. The result is CSL17, with total flux bounded by
C S R/E. No estimate against a poorly controlled exit density is
being inferred from a small tail probability: the multiplicative
posterior comparison holds on the entire actual support.

## 5. Native terminal payment at fixed parameters

For bounded e, the Student ratio g_*(v+e)/g_*(v) has a positive
lower bound uniform in v. The stable averaging density p_a is
positive on that compact set. Thus CSL18 holds with finite C_(E,R).
At the TRUE face T=r the spatial offset is zero. The integrand in
GSL19 is precisely p_a(e)g_*(v+e)/g_*(v) times the harmonic own-bit
error at (T,x,v+e). CSL18 therefore dominates the compact-shear
terminal error by this original-law quantity.

GSL19's instantaneous curvature is paid only after integrating the
true anchors. Conditional supermartingality and the complete GSL3
future work after each literal source give CSL19. The bounded factor
B-T causes no difficulty. At fixed E,R and fixed native stage the
FCL cutoff passage is the same bounded-shear passage already checked
for GSL/OAH. A growing E,R must not be chosen against an unknown
native convergence rate; the candidate preserves that order.

## 6. Exact balance and the surviving critical anchor term

Substitution of the exact flux identity in the live entropy chain
gives

    R'=BirthScore+Collision+F-KScore.

Both live endpoints are empty. The common source entropy injection
is bounded below uniformly, while CSL14 and CSL17 can be made small
by fixed choices V,R,E in that order. Their integrated balance
therefore forces a positive KScore debit, as in CSL21. This is an
identity-based lower bound, not a contradiction with native fidelity.
The latter bounds only the exit vector's own entropy; the live-prior
cross-entropy may retain its Bregman defect.

One way to see the precise endpoint issue is to set L=B-r and
H=2R/L^2 on r<B. Algebraically the same equation reads

    H'=(2/L^2)[BirthScore+Collision+F
                         -(KScore-2R/L)].

The coefficient 2/L is the critical loss of the triangular anchor
mass. A bound small in the unweighted time integral does not by
itself control this normalized boundary layer. This observation is
consistent with, and does not strengthen, the candidate's explicit
remaining anchor-information gate.

Exact source versions reread: GSL v1
`03a0b2b480ae49193e12665f8cb1baeb61fc7044`, especially GSL3--8 and
GSL19--20; NLA v2 `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`,
especially NLA7 and its exact source receiver. Earlier audited
finite-cutoff and entropy interfaces remain the precise FCL and LBE
versions cited in the candidate.
