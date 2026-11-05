# Whole-file review of actual contact paths and ordered fans

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: Final reviewed `contact_path_ordering_20261025.md`, blob
`d21e6ed1dc5d6e6d5963d19228c1ba56e8c2eec1`. Initial inspected version was
`16cf1691a6baad329c637d3e8b5e2eb4bb61002a`; during review the author clarified
positive length of I for normalized center measure and the density bound
1/(|I|L_q). Both precisions were checked in the final source. No proof step
was otherwise changed.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned reviewer, continuing
in an established auxiliary-review context. Procedure, exact target and
summary-first retrieval requirements were completed earlier in the session;
the candidate and its complete SEB dependency were read here. I independently
reconstructed the contact inequality, Euler limit, nearby-point comparison
and noncrossing argument. I requested the two measure-normalization precisions
and queried the final diagnostic paragraph's source. The author confirmed
that it is non-load-bearing and has no separately saved full theorem yet.
No previous CPO verdict was supplied. This is written LLM scrutiny, not
formal or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: All CPO1--CPO5, in d=1 under the explicit
classical domain, normalization and compact-cone geometry inherited from
SEB. The derivative-dependent quantitative estimates retain their stated
K_f, omega_x and, where applicable, L_f dependencies. The final slope-image
paragraph is an informal diagnostic with incomplete standalone hypotheses,
not an additional checked theorem or input to CPO1--CPO5. No uniform density,
spacetime occupation estimate or full-target Holder theorem is proved.

VERDICT: **NO_GAP_FOUND for CPO1--CPO5 in the final reviewed version.**

ISSUES: The initial normalized-center statements needed |I|>0 and an
unambiguous factor 1/(|I|L_q); these were repaired before the final verdict.
The final finite-scale diagnostic is explicitly outside that theorem verdict,
as detailed below. No other material issue was found.

## Load-bearing contact calculation and actual-path construction

`stopped_envelope_budget_20261025.md` was read completely and its current
hash matches the cited `df807fc3550f1fe471bfbae48bd6997704fdee10`. Only its
SEB1--SEB2 definitions and pointwise coefficient-free inequality are needed
by CPO; the cone-relaxed path construction in SEB3 is not used here.

The normalization gives 0<=f<=1 pointwise inside the classical velocity
region. At a high global quadratic contact, the penalty is less than eta,
so |v-c|<r/2 and f(v)>1-eta. As |c|<=1/2 and r<=1/8, this velocity is
strictly inside |v|<5/8 and inside J. Hence the global and restricted
envelopes agree at every high point. Global maximization over the common
compact interval is genuinely needed for the later cross-center competitors.

The coefficient-free SEB inequality can be reconstructed without kernel
continuity. The positive centered differences for |w|<1/8 are retained;
for larger |w| they are bounded by 2(1-f(v)). For v' in J and |v|<5/8,
|v'-v|<=11/8, and the mirror value is at most one almost everywhere.
Thus the negative centered difference is at least
(2f(v)-1-f(v'))_+. The factor lambda/2 from the symmetric collision
operator and the weight lower bound (11/8)^(-1-sigma) produce exactly
b_(sigma,lambda). Essential exterior/source bounds are used first almost
everywhere. The resulting right side is continuous on compact interior
bases: small increments are dominated by the compact Hessian bound, while
the deficit term only integrates classical receiving values in J. This
extends the coefficient-free inequality to every contact base.

At a quadratic velocity maximum, for |w|<r/2 the positive centered
difference is at most 8eta |w|^2/r^2; for the remaining increments below
1/8 it is at most 2eta. Integrating gives C_sigma Lambda eta r^(-sigma).
The separated tail also has this upper bound after enlarging C_sigma.
The negative receiving term dominates D_eta^+. Therefore CPO2.1 holds
at every maximizing velocity without a spacetime upper test for the
envelope. This is the exact stronger input needed by CPO's Euler step.

For h=T/N, choose any current maximizer and keep it fixed during the
backward step. A first-order t,x Taylor expansion of f gives CPO2.3;
the quadratic velocity penalty is unchanged. Compact continuity of f_t
and f_x, uniformly in the allowed velocities, makes the error h omega_f(h)
with omega_f(h)->0 for this individual solution. Since D_eta^+>=0,
the cumulative possible height loss is at most T(B+omega_f(h)). The
strict BT<(eta-delta)/2 leaves a fixed positive height margin for all
sufficiently fine meshes. Every required step is therefore justified
before using it. All slopes lie within the permitted compact cone.

Uniform Lipschitz bounds give a uniformly converging polygonal subsequence.
Continuity of D_eta^+ and of the envelopes passes the mesh inequalities
to every prefix time, yielding CPO2.4. The limit remains strictly high
because its height is at least 1-delta-BT>1-eta. Neither a quantitative
modulus for f nor any derivative bound enters B.

For the contact inclusion, let a limit state be fixed and let epsilon>0.
Compact maximization makes A_c upper semicontinuous: all maximizing
velocities at sufficiently nearby states lie within epsilon of the compact
maximizing set at that limit state. On a sufficiently short time interval,
and then sufficiently fine meshes, every Euler velocity lies in this
neighborhood. Its average belongs within epsilon of conv A_c. Uniform
path convergence passes the corresponding difference quotients to the
limiting path. Shrinking the time interval at a differentiability point
and then epsilon to zero proves CPO2.5. This uses averaged slopes, not an
unjustified pointwise limit of chosen velocities. Convexification is fully
retained in all later arguments.

## Cross-center order, nearby points and noncrossing

At a common base, add the two global maximizing inequalities with the
other contact as competitor. The f-values cancel and leave
(c_2-c_1)(v_2-v_1)>=0. Interior stationarity gives
c_i=v_i-kappa f_v(v_i). Equality v_1=v_2 would force c_1=c_2.
With |f_vv|<=K_f, subtraction gives

    0<c_2-c_1<=(1+kappa K_f)(v_2-v_1).

This establishes order for every pair of contacts, hence for their convex
hulls, without selecting favorable endpoints.

For two spatial points put d_v=v_2-v_1. The two maximizing inequalities
instead give exactly

    integral_(v_1)^(v_2)[f_v(t,x_2,w)-f_v(t,x_1,w)]dw
       >= -d_v(c_2-c_1)/kappa.

If d_v<0, division by that negative number forces the average bracket
to be <=-(c_2-c_1)/kappa, contradicting its absolute bound omega_x
under CPO4.1. If d_v=0, stationarity directly contradicts the same modulus
bound. For d_v>0, subtract stationarity and use K_f in v and omega_x
in x to obtain CPO4.2. Only compact continuity of f_v in x is needed;
no mixed derivative is silently assumed.

For any two high inclusion paths, set R(q)=gamma_(c_1)(q)-gamma_(c_2)(q).
Whenever |R|<=zeta_f, every pair of permitted contact velocities is
separated by at least m_f. The convex hulls preserve that separation,
so R'(q)>=m_f almost everywhere on that set. Starting at zero, R cannot
become negative. Before it first reaches zeta_f it is at least m_f q;
after reaching zeta_f it cannot re-enter the lower region, because an
absolutely continuous downward crossing would contradict the positive
derivative there. This proves R(q)>=min(m_f q,zeta_f), including all
positive prefix times. Arbitrary selections of the constructed paths
therefore satisfy the same strict ordering.

Every rational-time endpoint evaluation is monotone in the center c,
and hence Borel measurable. Rational evaluations generate the Borel
sigma-algebra on the continuous path space. Thus any one-path-per-center
choice is indeed a measurable path-valued map. For |I|>0, a singleton
endpoint has at most one center preimage, which has zero normalized
Lebesgue measure. This proves non-atomicity, with no density conclusion.

Under the extra bound |f_vx|<=L_f one may choose
zeta_f=(c_2-c_1)/(2kappa L_f), with the stated infinite interpretation
when L_f=0. Thus endpoint separation is at least L_q|c_2-c_1| with the
L_q in CPO5.3. The preimage of a spatial interval of length h has center
length at most h/L_q. Dividing by |I| proves the corrected density bound
1/(|I|L_q). This proof also permits jumps of the monotone endpoint map;
continuity in the center is unnecessary. The constants still depend on
the solution derivatives, so no target-uniform estimate is obtained.

## The final diagnostic and exact remaining gap

The last paragraph refers to a separate slope-image lemma whose complete
standalone hypotheses and proof were not yet saved; the author confirmed
that it is not an input to CPO1--CPO5. A precise elementary version would
require a convex Legendre transform on a slope-parameter interval of length
L, all its subgradient values there lying in an interval of diameter ell,
a parameter in the middle half, and receiving displacements of both signs
inside a valid contact-comparison radius r. Then the centered convex
increment A(q) is at most ell|q| for |q|<=L/4. Testing the conjugate at
q=+/-L/4 gives A^*(w)>=(L/4)(|w|-ell)>=(L/8)|w| when |w|>=2ell.
The interior receiving-velocity dual inequality then gives the announced
singular collision lower bound, provided 2ell<=r. These are the missing
geometric qualifications to any standalone use of that diagnostic.

None of these convex-dual facts identifies a spatial fan's distortion
with a single velocity contact map. That implication remains unproved.
The reviewed output is actual ordered contact paths with qualitative
non-atomicity and solution-dependent density estimates only. Uniform
compression control, projected occupation and the full target remain open.
