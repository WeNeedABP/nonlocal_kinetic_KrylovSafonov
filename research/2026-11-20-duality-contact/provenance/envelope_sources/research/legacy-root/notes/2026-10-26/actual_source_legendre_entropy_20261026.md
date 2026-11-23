# A velocity-centered Legendre entropy along an actual source path

Date: 2026-10-26. Author: `/root/flatness_all_dimensions`.
Status: exact smooth auxiliary identity and conditional stopped estimate;
author checked, independent review requested. No contact-transport trace
bound or target Holder conclusion is proved.

This probe follows LFD's full actual weighted receiving-fiber estimates.
It keeps the spatial base of the actual path when taking its stopped
entropy balance. It does not replace that occupation by a contact-image
measure or a spatially shifted measure. Its remaining limitation is
that the resulting production integral is spatial BULK, rather than
the negative contact transport evaluated at the source path.

## ASL1. Smooth dual hypotheses

Work in d=1 and write T_V=partial_t+V partial_x in physical variables.
ASL3 first states a forward-path conditional calculation. ASL3b below
gives the separate BACKWARD-path version used for the actual PDE;
reflecting time would change the sign of the contact inequality and
is not used to import that inequality silently.
On a compact time/spatial rectangle and a fixed dual interval [p_-,p_+],
let F(t,x,p) be smooth enough for the identities below. Put

    q=F_p,       rho=F_pp>=0,
    S=F_t-q F_x.

For an actual strict velocity Legendre contact
F=sup_v[g(t,x,v)-p v], one has q=-v_* and S=Tg(t,x,v_*).
That interpretation is used only where the contact is genuine and
the envelope derivatives exist. The algebra below is an identity
for F, with no automatic PDE assertion at a filled-in dual face.

Assume |q|<=R and actual source velocities satisfy |V|<=R_0<R.
To remove dual boundary flux in the conditional estimate, impose

    q(t,x,p_-)<=-R_0,
    F_t(t,x,p_+)=F_x(t,x,p_+)=0.                  (ASL1.1)

The displayed boundary conditions are additional hypotheses, not
consequences of a finite velocity-domain Legendre transform. The
identity with boundary flux is also recorded below. For a classical
calculation one may assume rho>0 in the interior so level sets q=-V
give smooth roots; the positive-part notation avoids selecting a root.

## ASL2. Exact centered entropy identity

For a fixed velocity parameter V define

    E(t,x,V)=1/2 integral_(p_-)^(p_+) (q+V)_+^2 dp,
    C(t,x,V)=1/6 integral_(p_-)^(p_+) (q+V)_+^3 dp.

Then E,C are bounded on the admitted velocity range by constants
depending only on R,R_0 and the dual interval length. Moreover

    E_V=integral (q+V)_+ dp,
    0<=E_VV=integral 1_{q+V>0} dp<=p_+-p_-.      (ASL2.1)

Thus E is convex in the actual velocity parameter. Write
T_V=partial_t+V partial_x, with V held fixed when these derivatives
are taken. Direct differentiation gives

    integral 1_{q+V>0} S rho dp
       = B_dual - T_V E + partial_x C,          (ASL2.2)

where the exact dual endpoint term is

    B_dual=[(q+V)_+ T_VF
                      -1/2 (q+V)_+^2 F_x]_(p_-)^(p_+).

Under ASL1.1 this endpoint term is zero. It is not zero merely because
F has bounded slopes or bounded height.

For verification, on q+V>0 use S=T_VF-(q+V)F_x. Then

    S rho = partial_p[(q+V)T_VF-(q+V)^2 F_x/2]
                -(q+V)T_V q+(q+V)^2 q_x/2.

The last two terms are -T_V[(q+V)^2/2] and
partial_x[(q+V)^3/6]. At a smooth root q+V=0 the entropy and center
flux factors vanish, so no moving-root term is lost. This proves
ASL2.2 with the positive-part formulation.

## ASL3. A stopped actual-path estimate with a favorable collision term

Assume, in addition to ASL1.1, a smooth genuine-contact inequality

    S+N<=Q,        N>=0,       0<=Q<=Q_0.         (ASL3.1)

Set

    P(t,x,V)=integral 1_{q+V>0} N rho dp>=0.

Since integral rho dp<=2R, ASL2.2 gives

    P<=2R Q_0+T_V E-partial_x C.                (ASL3.2)

Let (X,V) be an actual stopped kinetic path with X'=V, velocity
martingale generator L_K, and stopping time tau<=T. Suppose a<X<b
and |V|<=R_0 before the stop. For the primitive

    I(t,X,V)=integral_a^X E(t,y,V)dy

one has I>=0, I_VV>=0, and

    C(t,X,V)+integral_a^X P(t,y,V)dy
       <= T_V I+2R Q_0(b-a)+C(t,a,V)-V E(t,a,V).
                                                               (ASL3.3)

Indeed integral_a^X T_V E=T_V I-V E(t,a,V); this is the exact
moving-boundary term. The chosen LEFT interval is essential to the
sign of its boundary flux and to I_VV>=0.

For a velocity martingale with bounded retained jumps, or on any
scope where the convex I is an admitted integrable test, the stopped
jump formula gives

    E integral_0^tau T_V I dr
       =E I_tau-I_0-E integral_0^tau L_K I dr.

Convexity gives L_K I>=0 for an increment-even kernel. Hence ASL3.3
yields the genuine positive estimate

    E integral_0^tau [C(r,X_r,V_r)
                       +integral_a^(X_r) P(r,y,V_r)dy]dr
       <= C_struct (1+Q_0 T).                   (ASL3.4)

The constant also includes fixed spatial width, dual length, and
velocity margins. Every time/spatial boundary term is included in
the bound. It is not a claim that those terms vanish.

For the original full stable tails, the quadratic growth of E in V
is not an admissible bounded test when sigma<2. One may instead extend
I smoothly, nonnegatively and boundedly outside a larger fixed velocity interval,
leaving it unchanged on a fixed neighborhood of every alive velocity.
Its local second differences remain nonnegative there; any negative
collision contribution then comes only from a uniformly separated
tail and is bounded below by a structural negative constant. Retain
the actual bounded extended value at an exit jump. This adds only
C_struct T to ASL3.4. It does not replace an infinite second-moment
tail by zero. All ordinary source/exit admissibility requirements
for applying the actual stopped formula remain in force.

For an actual RCA/FWP controlled coordinate, keep its original even
kernel K and treat the genuinely added events separately. If their
pathwise count is at most N_add and the extended I is bounded, their
total contribution to the stopped I formula has absolute expectation
at most 2||I||_infinity N_add. Thus the same argument gives

    right side of ASL3.4 <=C_struct(1+Q_0T+N_add). (ASL3.5)

No zero drift of the controlled velocity is asserted. The original
portion of reserved events belongs to K; only genuinely added events
are charged to N_add. For FWP, N_add=O(1/l), so this particular entropy
cost is polynomial in 1/l. The trace limitation below is unchanged.

### ASL3b. The actual backward PDE convention

For the actual backward comparison, physical time decreases at rate
one and X'=-V; the original generator of a physical test is L_K-T.
Keep the ORIGINAL physical contact inequality S+N<=Q as written.
The stopped identity is now

    E integral T_V I dr
       =I_0-E I_tau+E integral L_K I dr

before the separately counted added jumps. The collision term has
the OPPOSITE sign from the forward calculation. It is nevertheless
paid: ASL2.1 gives a uniform upper as well as lower velocity curvature,
and a fixed smooth nonnegative bounded extension of E has uniformly bounded
velocity second derivatives and height. Consequently

    |L_K I(t,X,V)|<=C_struct |X-a|<=C_struct(b-a).

Such an extension is obtained by multiplying the globally nonnegative
formula for E by a fixed nonnegative smooth velocity cutoff equal to
one near every alive velocity; in particular I_tau remains nonnegative.
The generator bound follows by the centered second-difference bound at small increments
and the bounded separated tail, with only the stable upper bound.
Thus ASL3.4--5 hold for actual backward paths as well, with a structural
O(T) collision cost. This version uses a curvature UPPER bound, not a
favorable collision sign. Finite added jumps again cost at most
2||I||_infinity N_add. The distinction is essential: a forward
subsolution inequality cannot be asserted for the time-reflected
original observable without changing its sign.

## ASL4. What this does not yet give for LFD/WFC

The LFD measure controls a receiving deficit at the ACTUAL source
position X. WFC requires a negative contact transport budget evaluated
at that same position. ASL3.4 instead controls

    integral_a^X P(t,y,V)dy,

which is a spatial bulk integral, plus the bounded entropy flux C at
the source boundary. Differentiating this estimate in its moving
boundary, or replacing that bulk term by P(t,X,V), is not justified.
No density bound or translation estimate for the actual occupation
has been obtained from ASL3.4. In particular it is not the missing
WFC negative-transport estimate B.

The positive convex-velocity collision sign is a concrete difference
from an unweighted integration of the original nondivergence L_Kg:
the actual generator acts on the explicitly convex primitive I, with
the actual source kernel. No coefficient is pulled through a spatial
or dual-variable integration by parts.

## ASL5. Dual faces and endpoint localization remain essential

If F has a dual corner, F_pp has an atomic part. Its intermediate
slopes usually correspond to an affine velocity-envelope face, not
to genuine maximizing contacts of g. ASL2's conservative identity
does not assign the original PDE to those intermediate velocities.
A separate face law is needed before ASL3.1 can be multiplied by
that atomic part. Likewise the fixed-endpoint condition ASL1.1 may
require an artificial outer branch, creating precisely such faces.
Neither issue is removed by choosing the actual velocity parameter V.

Thus ASL is presently an exact smooth actual-path entropy identity
and a conditional bulk-production estimate. A successful continuation
must either derive a boundary TRACE estimate from this balance using
the LFD source-specific information, or construct another entropy
whose paid production is the needed actual-position contact quantity,
while also treating dual faces and dual boundary flux correctly.

## Sources inspected completely

The prior identities and limitations were read before this calculation:
KME `da13a5ee9f4bd7cc2cab16952c9ecfd2f5903129`; KCS
`a08f5252686bfbaab58c3ea6a53fb3ca23aa8cf8`; their complete audit
`79432cd7ef4061d57014eb9ec3314714af8e5643`; KJS
`c138d366c25797fb5c68015a3078ba1e7ede0c2b`; JPF
`e4702895d9025952dde867f98f5cd5ec82574feb`; spatial Legendre receiver
gap `0bddb9445689d0e905ad653a3fd5798300a6ca6a`; SEB
`df807fc3550f1fe471bfbae48bd6997704fdee10`; and CEB
`6339e575d5943823e5b79247ecc5cf1e5691b5c3`.
ASL2 is a velocity-centered positive-part variant of the CEB3/Legendre
cofactor calculation. ASL3 applies its convex primitive to the actual
path with all moving-boundary and large-tail terms retained. This
provenance is not a claim of novelty beyond the recorded identities.
