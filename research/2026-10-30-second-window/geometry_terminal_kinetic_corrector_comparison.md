# Terminal kinetic correctors with uniform budgets and matching-law comparison

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved fixed-window corrector and actual-law comparison lemmas,
using SCF/NCF's established construction through the original MRP
martingale realization. The ancient U_alpha is only continuous; no
classical Ito formula for it is used. These repair the self-indexed
approximation problem for this particular short terminal class. They do
not impose a scalar forward equation over a nonvanishing time interval.

## KTC1. Transport the terminal test before cutting it off in time

Fix a finite T and a smooth cutoff eta in C_c^infinity((-1,1)) with
0<=eta<=1 and eta(0)=1. Let phi be smooth on R^d, 0<=phi<=1, with
finite Hessian norm H and Lipschitz norm L. Put

    g_(phi,h)(t,x,v)=eta((t-T)/h) phi(x+(T-t)v),
    0<h<=1.

Choose the time window away from both original anchor times, so that
g vanishes at the two anchors and SCF's affine normalization is exactly
one. The correction is bounded by one and vanishes before T-h. Its
transport derivative has the exact cancellation

    (partial_t+v.grad_x)g
                         =h^(-1)eta'((t-T)/h)phi(x+(T-t)v).

For every frozen stable-comparable original row, the centered difference
bound min(H |T-t|^2|w|^2,4) gives

    |L_k g|<=C_(d,sigma,Lambda) |T-t|^sigma H^(sigma/2).

Indeed split the stable integral at |w|=(|T-t|sqrt(H))^(-1); zero H
is interpreted by continuity. Consequently

    integral sup_(z,k)|A^k g(t,z)|dt
                   <=C[1+h^(1+sigma)H^(sigma/2)].        (KTC1)

The integral includes both sides of the cutoff window. No bound on the
individual unbounded term v.grad_x g is used; it cancels its opposite
term in partial_t g before the supremum is taken.

Given 0<epsilon<=1, choose

    h<=epsilon (1+H)^[-sigma/(2(1+sigma))],             (KTC2)

also respecting the fixed anchor/time separation. Then g has uniformly
bounded sup norm and uniformly bounded integrated generator norm,
independently of the spatial frequency of phi.

## KTC2. Uniform original-field receiver budgets

The forced-cap proof of SCF uses the corrector's sup norm and the
integral in KTC1 for its cap/source/energy/stopping estimates. Its
possibly large spatial Holder norm is needed only if one insists on
using the CORRECTED field's modulus. For the present family, use instead
CCL2's common ORIGINAL clipped field b_alpha=clip U_alpha.

Because g vanishes at both anchors, U_alpha^g=U_alpha-alpha g. NCF's
scalar repair and clipping give the global pointwise estimate

    |clip G_alpha^g-b_alpha|<=2alpha.

Thus SCF's two paid cap decompositions, the finite-channel capped receiver
argument, and this comparison give O(alpha) stopping and receiver budgets
for b_alpha, with constants UNIFORM over all phi,h satisfying KTC2.
The original b_alpha retains its own sharp modulus, also uniform over
this family. No uniform modulus of g or G_alpha^g is needed for that
classifier argument.

This conclusion also permits a sequence phi=phi_alpha,h=h_alpha,
provided KTC1 and the sup norm remain uniformly bounded. At each fixed
alpha only the corrector g is required to be classical; the continuous
U_alpha is handled by SCF's original-law martingale and finite-annulus
row changes. The limiting law is identified through actual-row compactness,
not by claiming that the oscillating corrected row has a pointwise limit.

## KTC3. Keep the actual baseline past unchanged

Choose P_(0,alpha) to be an NCF baseline law obtained from its
finite-annulus changes of ONE fixed MRP original law, retaining a
sequence of those approximants that converges to it. Its selected
state row is q_alpha^0. This specifies the baseline realization; it
does not assert that every possible solution of that row has the
additional field semimartingale properties.

The corrected selected row q_alpha^g equals q_alpha^0 before T-h,
because g is identically zero there and its anchor normalization is
one. On the SAME MRP reference law and the SAME finite annulus E_n,
form two positive likelihoods: one changes the original predictable
row to q_alpha^0 on E_n, and the other changes it to q_alpha^g on E_n.
Their likelihood processes agree identically through T-h. Conditional
expectation of their terminal likelihoods therefore shows that their
complete tagged physical past distributions through T-h are exactly
the same.

Take the annular sequence already converging to P_(0,alpha). The
corrected laws are tight by the shared stable bounds; a further
subsequence gives a corrected law P_(phi,h,alpha). On EACH corrected
annular law, SCF's exact MRP-semimartingale plus smooth-g forcing
identity supplies the two paid cap estimates. Their own range and
moment bounds make those estimates uniform in the annulus. SCF/NCF's
cap and actual-row passage therefore identifies q_alpha^g and the
KTC2 budgets on the corrected limit simultaneously.

The generator omitted-annulus error here is for compact SMOOTH TESTS,
whose centered differences are bounded by C min(1,|w|²); it tends to
zero uniformly in state by the structural row bounds. It is not an
estimate of an unproved second derivative of U_alpha, and no raw
full-generator equation for U_alpha under an arbitrary baseline law
is invoked. Its possible continuous field-martingale part is handled
by the original finite-annulus semimartingale construction.

Equality of the complete past distributions passes to these limits;
the structural jump estimate excludes a jump at the deterministic
joining time. Countably many fixed correctors can be treated along a
common further diagonal while keeping the selected baseline limit.
This proves the required past-preserving actual-law construction with
its cap budgets, without a uniqueness assertion or an assumed common
Markov transition semigroup.

## KTC4. A row-independent ballistic comparison

Fix 0<beta<min(1,sigma). For any of these actual laws, the stable upper
bound and zero symmetric drift give the usual uniform maximal increment
estimate

    E sup_(T-h<=t<=T)|V_t-V_(T-h)|^beta<=C h^(beta/sigma).

The constant is independent of the incoming state, row and corrector.
Using the actual identity X'=V gives

    E|X_T-X_(T-h)-h V_(T-h)|^beta
                                 <=C h^[beta(1+1/sigma)]. (KTC3)

Since phi is bounded by one and is L-Lipschitz, its terminal difference
from the common ballistic benchmark is at most

    C L^beta h^[beta(1+1/sigma)].                       (KTC4)

The same bound holds with either retained tag indicator multiplying the
test. The baseline and corrected laws have exactly the same joint
(I,X_(T-h),V_(T-h)) distribution, so their terminal tagged phi expectations
differ by at most twice KTC4. In particular

    |E_(phi,h,alpha)|phi(X_T)-I|
                     -E_(0,alpha)|phi(X_T)-I||
                        <=C L^beta h^[beta(1+1/sigma)]. (KTC5)

Here |phi-I|=I+(1-2I)phi is linear in the tagged phi expectations.
No common driving-noise coupling after T-h is needed.

For bounded C2 functions the elementary one-dimensional difference
quotient estimate gives L^2<=C_d H. Combine it with KTC2 to obtain

    right side of KTC5<=C epsilon^[beta(1+1/sigma)].     (KTC6)

All inequalities pass to simultaneous actual-law limits at each fixed
phi,h. Position evaluation is continuous, and the deterministic velocity
evaluation at T-h is legitimate because there are no fixed-time jumps.

## KTC5. Matching-law approximation at a good baseline time

Take a baseline limiting law P_0 and choose a time T at which its
spatial-label statement holds:

    I=chi(T,X_T), P_0-almost surely.

Such times have full Lebesgue measure. This is an explicit baseline
trace premise; it is not asserted for every deterministic time. There
is no need to choose T from a predetermined countable set.

Choose smooth 0<=phi_n<=1 approximating chi(T,.) in L1 of the baseline
terminal spatial law. Finite Radon regularity supplies such functions
with finite L_n,H_n. Choose epsilon_n decreasing to zero and h_n satisfying
KTC2, with all windows away from the anchors. Starting from a subsequence
already giving P_0, construct the countably many past-preserving corrected
families and extract further simultaneous limits. The baseline limit
stays P_0. Then KTC5--6 give

    E_(P_(phi_n,h_n))|phi_n(X_T)-I| ->0.                (KTC7)

Thus in THIS special class the approximating function also approximates
the tag under its matching corrected law. CSI's abstract matching-law
obstruction is avoided by the actual unchanged past and quantitative
kinetic displacement estimate.

KTC7 does not require the modified law's chi-readability to hold at the
single time T, which could be exceptional for that law. It transfers
the terminal tag error directly from the good baseline time. If desired,
CCL and the uniform KTC2 budgets also give a common occupation-a.e. label
for the resulting family. Those two statements are kept distinct.

## KTC6. Limit of the gain

These correctors concentrate in windows of length h_n tending to zero
as their terminal spatial tests become finer. Their integrated original
forcing remains bounded, but their time derivatives are not uniformly
bounded pointwise. The comparison lemma controls terminal tests and
retains the actual path law; it does not establish a scalar-forward
identity over a fixed positive time interval. Dividing a shrinking-window
residual by h_n, or replacing it by an entire-time dual constraint, needs
an additional estimate. No unrestricted regularity conclusion follows
from KTC alone.
