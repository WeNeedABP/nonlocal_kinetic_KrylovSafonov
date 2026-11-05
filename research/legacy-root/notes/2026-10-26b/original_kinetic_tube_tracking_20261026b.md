# Original-law kinetic tube tracking at the stable space-time scale

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: written auxiliary proof, author reconstruction; separate audit requested.
The full Holder target is not resolved. This supplies a quantitative original-law
geometry event, retaining all microscopic jumps. It improves a fixed-window
proximity probability; the same-record receiving spatial comparison is still open.

Write sigma=2s in (0,2). Work in d spatial and d velocity dimensions with
backward drift X'=-V and an increment-even jump compensator between
lambda|w|^(-d-sigma) and Lambda|w|^(-d-sigma). The actual laws are the
full additive lambda-stable baseline plus a finite measurable residual above
an individual consistency cutoff zeta, as constructed in SCI1--SCI4 of
`steering_classical_interface_20261026.md`, blob
764547c3adad09528467d3acd4cd30ac93844a29. No raw rough-process limit is used.
All geometric bounds below are uniform in zeta and in the measurable coefficient.

## KTT1. A block which restores both phase errors

Fix 0<r<=r_0. Let a reference skeleton have the same backward transport and
the same specified macroscopic velocity jumps as the actual path. Conditional
on that macroscopic PROPOSAL record, all those jumps are guaranteed accepted;
the remaining independent proposal driver has upper stable intensity and a
full lower stable channel on |w|<=b_0, for one fixed b_0>0. The reference
uses the actual times and marks of that record. Consequently the errors

    Y=X-X_ref,       W=V-V_ref

satisfy Y'=-W and have NO jumps at the macroscopic times. Their velocity
jumps are precisely the remaining microscopic proposals and accepted marks.
The coefficient of those jumps may depend arbitrarily on the current state
and on the known macroscopic schedule; it remains predictable and even.

Take a block duration h satisfying

    r^sigma/2 <= h <= r^sigma,

and suppose its initial errors satisfy

    |Y_0|<=r^(1+sigma),        |W_0|<=r.                  (KTT1.1)

There exist structural A<infinity and p>0, independent of r and the initial
errors, such that with conditional probability at least p,

    sup_(0<=u<=h)|Y_u|<=A r^(1+sigma),
    sup_(0<=u<=h)|W_u|<=A r,
    |Y_h|<=r^(1+sigma)/4,       |W_h|<=r/4.               (KTT1.2)

The event uses only the original law. It is not an inserted reset process.
The word "reset" below describes required accepted jumps on an event of
positive probability, not a change of the marginal compensator.

### Exact deterministic controls

Use nominal times h/4,h/2,3h/4. Fix a unit vector e_1 and L=100, and set

    w_1=L r e_1,
    w_2=4Y_0/h-3W_0-2w_1,
    w_3=2W_0+w_1-4Y_0/h.                                (KTT1.3)

These three vector controls give exactly zero terminal error. Indeed,

    W_h=W_0+w_1+w_2+w_3=0,
    Y_h=Y_0-hW_0-(3h/4)w_1-(h/2)w_2-(h/4)w_3=0.

Since |Y_0|/h<=2r and |W_0|<=r, every |w_j| lies between fixed positive
multiples of r and at most 3Lr. The reference error skeleton stays in
|W|<=C Lr, |Y|<=C Lr^(1+sigma) throughout the block. In particular the
controls do not require an unbounded jump in normalized phase coordinates.

Allow each time an interval of radius theta h and each jump mark a ball
of radius theta r, with theta>0 structural and small. The jump times remain
ordered. Terminal velocity error from mark variation is at most 3theta r.
Terminal position error is at most C L theta h r, because shifting a jump
time by theta h changes its integrated position response by at most
C Lr theta h. Choose theta so small that these errors are respectively
at most r/16 and r^(1+sigma)/16. During an unmatched jump-time window the
velocity discrepancy from the nominal skeleton can be O(r), not O(theta r);
this is harmless for the A r tube bound. Position remains O(r^(1+sigma)).

### Original event probability and the actual small jumps

Choose alpha>0 so small that alpha r is below every prescribed mark ball,
and choose r_0 so small that all those mark balls lie inside |w|<b_0.
For the remaining upper proposal process on alpha r<|w|<=b_0, require
exactly the three prescribed proposals, their times and marks in the windows
above, their acceptance marks in the guaranteed lambda channel, and no others
in the block. Its total intensity times h is bounded by C alpha^-sigma.
Each prescribed time-mark factor has lower bound

    c (theta h)(theta r)^d r^(-d-sigma) >= c_theta>0.

Thus this event has conditional probability at least a fixed p_0>0.
The mark centers in KTT1.3 depend only on the errors AT THE BLOCK START.
No future accepted mark or noise realization enters their definition.

Condition on the complete medium-proposal configuration within this block.
The smaller driver remains independent. Its accepted compensated sum M is
a martingale for the conditional filtration, because increment evenness
gives zero predictable drift at every state. Uniformly in the conditioned
configuration and the microscopic consistency cutoff,

    E sup_(u<=h)|M_u|^2 <= C h(alpha r)^(2-sigma)
                          <= C alpha^(2-sigma)r^2.       (KTT1.4)

Choose alpha further so small that with conditional probability at least
one half, sup|M|<=r/32. The error from the realized prescribed-jump
skeleton then has velocity norm at most r/32 and position norm at most
hr/32<=r^(1+sigma)/32. Together with the terminal window errors, this
proves KTT1.2 with probability p=p_0/2. The full stable baseline below
zeta is retained, so all mark balls remain admitted even if zeta is larger
than one of their radii; only the value of the even coefficient changes.

Conditioning on macroscopic proposals is legitimate: it reveals a driver
independent of the medium and small drivers. Guaranteed macro acceptance
does not depend on the small-driver history. Conditioning on future
ACCEPTED proposals would not provide this independence and is not used.

## KTT2. Conditional kinetic tube probability for a bounded horizon

For fixed 0<T<=T_max and r^sigma<=T, put m=ceil(T/r^sigma) and h=T/m.
Then h lies in [r^sigma/2,r^sigma]. Start with errors satisfying KTT1.1
and apply KTT1 conditionally at each of the m deterministic block starts.
The endpoint errors in KTT1.2 fit the next initial set. Blocks may cross
arbitrarily many prescribed macro times, because the errors have no jumps
there. Conditional on the entire independent macro record, the repeated
success event has probability at least p^m, hence

    P{ |Y_u|<=A r^(1+sigma), |W_u|<=Ar for all u<=T
          | macro proposal record }
       >= exp[-C(1+T r^-sigma)].                        (KTT2.1)

The probability is conditional only on a driver record; the law between
and within blocks remains the actual original approximating law. At each
block the required mark rectangles may depend measurably on its initial
errors. The conditional lower bound p is uniform in those errors, which
is all the multiplication argument uses.

The case T<r^sigma, when needed separately, follows from a single no-medium-
jump/small-martingale event with a slightly enlarged tube and no endpoint
reset requirement. In the fixed positive-horizon application below,
r^sigma<=T is arranged from the outset.

## KTT3. A fixed-window original proximity event in every dimension

There exist structural rho,T_0,T_1,c,C>0 and ell_0>0 with the following
property. Let two independent original approximating paths start from any
states in

    |x_i|<=rho^(1+sigma),       |v_i|<=rho,     i=0,1.

For every 0<ell<=ell_0 there is an event E_ell such that

    P(E_ell) >= c exp[-C ell^(-sigma/(1+sigma))],          (KTT3.1)

both paths stay in B_(1/4) times B_(1/4) until T_*=T_0+T_1, and on the
whole deterministic window [T_0,T_*],

    |X_u^0-X_u^1|<=ell,
    |V_u^i|<=C ell^(1/(1+sigma)).                        (KTT3.2)

These constants are independent of the coefficient, ell and zeta. A
kinetic translation and fixed rescaling give the corresponding statement
inside any admitted comparison cylinder. Physical start times are chosen
so the backward duration T_* stays inside the equation region.

### A small fixed steering skeleton

Fix, for example, T_0=T_1=1/32. Choose a small structural u>0, and choose
rho so small that |v_i| and |x_i|/T_0 are at most u/100. From each initial
state prescribe three jumps at T_0/4,T_0/2,3T_0/4, with

    w_1=u e_1,
    w_2=4x_i/T_0-3v_i-2w_1,
    w_3=2v_i+w_1-4x_i/T_0.

Exactly as in KTT1.3, their nominal skeleton reaches (0,0) at T_0 and
stays there afterwards. All three marks have size between u/2 and 3u.
Choose u small so that every such skeleton remains in a fixed strict
subregion of B_(1/4) times B_(1/4).

Let b_0=u/4. Split the independent proposal driver at |w|=b_0. For
each path require exactly the three macroscopic proposals above before
T_*, with times and marks within radius eta of their nominal values,
guaranteed lambda-channel acceptance, and no other macro proposals. For
small eta these windows are disjoint and all mark balls lie in a fixed
annulus. The probability is at least

    c eta^(3(d+1)).                                     (KTT3.3)

Let its realized macro skeleton use the actual times and marks. The
position discrepancy from the nominal skeleton is at most C eta globally.
After all three windows have passed, the velocity discrepancy is at most
C eta too; during the windows it is merely bounded. Thus throughout
[T_0,T_*] the realized skeleton satisfies |X_ref|+|V_ref|<=C eta.

Apply KTT2 conditionally to the driver below b_0, with zero initial error.
Take eta=c_0 r^(1+sigma), with c_0 fixed small. On the resulting event,

    |X_u|<=C_0 r^(1+sigma),   |V_u|<=C_0 r
       on [T_0,T_*],

and the entire path remains in the admitted compact for r small. Its
unconditional probability is at least

    c r^(3(d+1)(1+sigma)) exp(-C r^-sigma)
       >= c' exp(-C' r^-sigma).                         (KTT3.4)

The last inequality uses only log(1/r)<=C_sigma r^-sigma on a fixed
small interval. Do this independently for both paths. Set
r=(ell/(2C_0))^(1/(1+sigma)). Multiplying the two lower probabilities
and enlarging constants gives KTT3.1--KTT3.2.

## KTT4. Consequence for original near-extremal observation budgets

The following states only a paid input to the unresolved receiving comparison.
Let 0<=f<=1 on the full velocity strip, suppose both original paths have
stopped drift at most delta in absolute value in the comparison region, and
suppose they start at the SAME physical time t and their two initial values
satisfy f(z_0)>=1-delta, f(z_1)<=delta.
The source and consistency errors can be included in delta as in SCI4.
The original stopped Dynkin and square identities give

    E int_0^(T_* wedge tau_i) Gamma_i(f) du <= C delta,
    E |f(t-u wedge tau_i,Z_(u wedge tau_i)^i)-c_i|^2
         <= C delta,           c_0=1, c_1=0,             (KTT4.1)

with exterior exit values retained. Here tau_i is the exit from the
comparison region. These are ORIGINAL law estimates.

Fix a smooth bounded probability density H(U) supported in a fixed
receiving velocity ball B_(1/2). On E_ell, all source velocities lie in
B_(1/4), so lower ellipticity implies

    int H(U)|f(t-u,X_u^i,U)-f(t-u,X_u^i,V_u^i)|^2 dU
        <= C Gamma_i(f)(t-u,X_u^i,V_u^i).

Restrict KTT4.1 to the successful event and integrate over the deterministic
window. For the UNNORMALIZED common observation measure

    dM_ell = 1_(E_ell) 1_[T_0,T_*](u) du dP H(U)dU,

its total mass is at least

    m_ell=T_1 P(E_ell)
       >= c exp[-C ell^(-sigma/(1+sigma))],              (KTT4.2)

and its two complete receiving deficits satisfy

    int [(1-f(t-u,X_u^0,U))^2+f(t-u,X_u^1,U)^2] dM_ell
       <= C delta.                                     (KTT4.3)

The measure retains the SAME time u, the SAME fresh U and the SAME successful
path record; its spatial positions are ell-close. No change of source law,
likelihood factor, conditioned compensator, or deletion of microscopic
jumps is used. Event restriction is made only AFTER applying the original
unconditional budgets. After division by m_ell, the error is C delta/m_ell.

For ell=(log(1/delta))^-a and any fixed

    0<a<(1+sigma)/sigma,

KTT4.2 gives log(1/m_ell)=o(log(1/delta)), hence

    delta/m_ell <= exp[-log(1/delta)+o(log(1/delta))].     (KTT4.4)

Every fixed polynomial cost in 1/ell is affordable with this error.
This improves the logarithmic width range supplied by the earlier FWP/SLR
likelihood route. It does not improve the already available polynomial-width
scalar original near-meeting theorem, whose mass is of order ell.

## Exact remaining obligations

The observation in KTT4 is a geometric and energy statement only. It does
not bound its signed spatial action on the original solution at the two
nearby positions. The unpaid receiving collision flux, or an equivalent
same-record spatial comparison, remains. Neither closeness nor rare-event
conditioning alone supplies that estimate. No unrestricted Holder theorem
or target counterexample follows.

The fragile steps requiring separate review are the block-start choice of
all three micro marks, the two levels of conditioning on independent
PROPOSAL drivers, the exact position reset, and preservation of the original
source budget in KTT4. The three-jump algebra and the r^sigma block scaling
are explicit so that these checks can be reproduced without the research
conversation.
