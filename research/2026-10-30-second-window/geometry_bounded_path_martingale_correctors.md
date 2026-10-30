# Bounded path-martingale correctors with no derivative-norm cost

Date: 2026-10-30. Author: `/root/matrix_source_trace`, reconstructing the
finite-cutoff proposal from `/root`.
Status: corrected finite-activity construction and uniform original-field
receiver/compactness interface; renewed independent audit of the classical-
cylinder repair is requested. The corrector
may depend on alpha and on the entire canonical terminal path. Its bounded
norm is the only corrector cost. No limiting corrector or exact limiting
selector formula is asserted, and no scalar-forward constraint is obtained.

## PMC1. Continuous profile, classical approximation, then finite cutoff

The original ancient U_alpha is only CONTINUOUS. MRP5 explicitly does
not assert C2 velocity derivatives and permits a continuous martingale
part of U_alpha along its realized law. The previous version of PMC1
incorrectly promoted this profile to a classical field. It is superseded
by the complete approximation argument in
[root_classical_cylinder_corrector_repair.md](root_classical_cylinder_corrector_repair.md)
(PCR), whose exact MRP/ROR sources and all error choices are recorded there.

At each alpha, PCR constructs a SEPARATE globally bounded classical field
W_alpha, a pointwise Borel even reference row k_j in [lambda,Lambda],
a localization radius R_alpha, and a lower mark cutoff delta_alpha.
The choices are fixed before the bounded payoff. On the approximation
region |x|,|v|<=2R_alpha, |W_alpha-U_alpha|<=alpha^2. The reference
finite-activity row is k_j 1_(|w|>delta_alpha), with its actual law
P_alpha^0 constructed by finite-rate thinning along kinetic flow.
Before tau_alpha, the first exit from |x|,|v|<R_alpha including initial
exit, the exact classical W_alpha drift has magnitude at most 2alpha^2.
This includes BOTH its pointwise approximation forcing and the omitted
small-mark generator, whose Taylor estimate uses W_alpha alone.

Uniformly under every row later selected, PCR proves

    P(tau_alpha<=T)<=alpha^2,
    E|W_alpha(0,Z0)-I|<=C_T alpha,
    E sup_(t<=T)dist(W_alpha(t wedge tau_alpha,
                            Z_(t wedge tau_alpha)),[0,1])^2<=C_T alpha^2,
    delta_alpha^d<=alpha^2,
    integral_(|w|>R_alpha)J(w)dw<=alpha^2.               (PMC1--2)

The exit estimate uses the stable upper bound and the same initial
moment. The stopped W_alpha overshoot uses the ancient envelope INSIDE
the approximation region and its global bound times the exit probability
outside. PCR supplies all these choices without a derivative of U_alpha,
a likelihood norm, or a sharp modulus for W_alpha.

## PMC2. An arbitrary bounded canonical terminal payoff

Let F_alpha be ANY [-1,1]-valued measurable payoff of the canonical
initial tagged state and the physical path through T. It may depend on
alpha and may have arbitrarily fine spatial/path dependence. Use the
natural filtration of this finite-activity canonical marked process,
with the initial tagged state known at time zero. Do not add unrelated
noise revealed later. Define its bounded Doob martingale

    g_t=E_(P_alpha^0)[F_alpha | F_t],       |g_t|<=1.

There is a predictable mark function xi_t(w), |xi_t(w)|<=2, such that

    dg_t=integral xi_t(w)[N(dt,dw)-k_j(t,Z_(t-),w)
                       1_(|w|>delta_alpha)nu(dw)dt].     (PMC3)

Here xi is the change of the conditional future expectation upon an
actual possible jump with mark w. The natural finite marked-point-process
filtration has no additional martingale noise: its past is the initial
state and the finite list of arrival times and marks. Conditional
expectations on that canonical history space give a measurable
post-arrival version; subtracting the pre-arrival value gives xi, and
compensation gives PMC3. Equivalently this is the usual martingale
representation in that natural finite point-process filtration.

All assertions may initially be made outside P_alpha^0 dt nu-null sets.
The lower bound k_j>=lambda on retained marks and the finite positive
likelihood below ensure that the same versions are valid under the new
law. In particular every actual receiving value g_(t-)+xi_t(w) is still
in [-1,1].

Put

    H_t=W_alpha(t,Z_t)-alpha g_t,
    D_t^H(w)=D_w W_alpha(t,Z_(t-))
                              -alpha[xi_t(w)+xi_t(-w)]. (PMC4)

The paired quantity D^H is even. It is the sum of the two hypothetical
jump increments of the PROCESS H; it is not being called the centered
difference of a deterministic state function.

## PMC3. Select an even row against the corrected process

Set kappa=1/2-alpha,

    gamma_t=1-2 clip_[0,1](H_(t-)),
    m=(lambda+Lambda)/2, a=Lambda/2,
    d_alpha(t,w)=alpha^2(1+t)^(-1)min(1,|w|^2).

On retained marks and before the localization exit, choose

    q_t(w)=m-a H_clip(gamma_t D_t^H(w)/d_alpha(t,w)),
    H_clip(r)=max(-1,min(1,r)).                          (PMC5)

After the exit use the reference multiplier k_j. The pre-exit
indicator can be taken as 1_(t<=tau_alpha), which is predictable and
includes the exiting jump. The selected row is predictable, even, and
lies in [lambda/2,Lambda+lambda/2] on |w|>delta_alpha. It need not be a
state row and may depend on the initial tag through F_alpha.

At this finite cutoff the ratio q/k_j is bounded above and below by
positive structural constants and the total mark rate is finite. Its
point-process stochastic exponential has expectation one, conditionally
on the initial sigma field, and is strictly positive. It defines an
EQUIVALENT actual law P_alpha^F with row q and unchanged initial law.
The usual bounded-intensity exponential proof suffices; all likelihood
moments may depend on delta_alpha and are NOT used in the estimates.

Because g and xi are fixed predictable functionals on the reference
canonical space, this change is not a self-referential construction.
Under P_alpha^F, the drift change of H is exactly

    r_alpha+(1/2)integral_(|w|>delta_alpha)
                             (q-k_j)D_t^H(w)nu(dw). (PMC6)

The original drift of g was zero, so no spatial or temporal derivative
of the payoff or corrector appears. This is the essential distinction
from an arbitrary smooth corrector with an unpaid original-row forcing.

## PMC4. The two caps have uniform paid drift

Apply NCF's scalar cap algebra to H, stopping at tau_alpha:

    C_i(t)=min(i+(1-2i)H_(t wedge tau_alpha),kappa), i=0,1.

On an active cap the same inequality e_i gamma>=2alpha holds. NCF3.2
therefore applies with D_t^H in place of D_w U_alpha. The paired actual
jump concavity gaps are nonnegative and enter the increasing cap
compensator. The small reference remainder is bounded by 2alpha^2.
Consequently both caps have decompositions

    C_i=C_i(0)+N_i+s_alpha-A_i,
    s_alpha(t)=2alpha^2(t wedge tau_alpha)
                         +c_* alpha log(1+t wedge tau_alpha),

where A_i are continuous predictable increasing. The displayed s_alpha
is the common stopped source; it is predictable finite variation and
has total variation bounded by 2alpha^2 T+c_*alpha log(1+T).
The finite-activity filtration introduces no unaccounted continuous
martingale or fixed-time jump of g. Its between-arrival compensating
variation has already been included in PMC6.

If J_i(w) is the paired cap concavity gap and s_i is the left slope,
then before stopping

    dA_i>=(lambda/4)integral_(|w|>delta_alpha)
                       [s_i|D_t^H(w)|+J_i(w)]nu(dw)dt.  (PMC7)

The stopped cap-sum endpoint identity and ancient overshoot estimate give

    E(A_0(T)+A_1(T))<=C_T alpha,
    E(A_0(T)+A_1(T))^2<=C_T(alpha+alpha^2).              (PMC8)

Indeed |g|<=1 implies that H's maximal range overshoot is bounded by
the stopped W_alpha maximal overshoot plus alpha; PCR supplies its
O(alpha) initial tagged deficit. These constants depend only on the old structural data and
T, not on F_alpha, its frequency, delta_alpha, or a likelihood norm.

Form G_t=[C_0(t)-C_1(t)+kappa]/(2kappa). Subtracting the cap identities
cancels their common source. NCF's source, clipping and energy arguments
apply to this PROCESS G. In particular its stopped clipped tag deficits
at all stopping times and its expected BV source are O(C_T alpha).

## PMC5. Recover the common original field at all receivers

The common state field used for classification remains

    b_alpha(t,z)=clip_[0,1] U_alpha(t,z).

Before stopping, the scalar NCF repair and |alpha g|<=alpha give

    |clip G_t-b_alpha(t,Z_t)|<=2alpha+alpha^2.                  (PMC9)

The same estimate holds at hypothetical receivers inside the approximation
region: g_(t-)+xi_t(w) remains in [-1,1] there, and W_alpha approximates
U_alpha. Receivers outside |x|,|v+w|<=2R_alpha while the departure is
before tau_alpha require |w|>R_alpha. PCR pays their entire finite-J
channel rate by alpha^2. Thus this comparison needs no pointwise
approximation outside the prescribed classical cylinder.

Use the fixed globally positive finite channel J from OLU, reduced if
necessary to fit the shared lower bound, and retain

    J_alpha(w)=J(w)1_(|w|>delta_alpha).

Its total rate is at most the same fixed q_J. Record only the first L
selected arrivals before the localization exit, without changing the
physical future. The stopped BV-source version of OLU's capped receiver
argument, PMC8--9, and compensation give

    E integral_0^T 1_(K_(t-)<L,t<=tau_alpha) integral J_alpha(w)
       |b_alpha(t,X_t,V_t+w)-I|dw dt
                                 <=C_T(L+1)alpha.       (PMC10)

Receivers after the localization exit cost at most q_J T times its
probability, which is O(alpha^2) by PMC1. The analogous unrestricted
stopping deficit costs at most that same exit probability.

For |V|<=R, changing receiver variable a=V+w and averaging over a in B1
misses only the ball |a-V|<=delta_alpha. Its volume is O(delta_alpha^d),
so PMC2 makes its error O(alpha^2). On the remaining receiving set,
J(a-V) has the same lower bound used by OLU2. Thus the original spatial
classifier has OLU's fixed-s risk estimate with constants uniform over
ALL bounded F_alpha:

    R_alpha(exp(-s))<=C_T[ell(s)/s]^theta,
    s>=S_T, alpha*s<=1+sigma.                           (PMC11)

The cutoff causes no hidden loss of a globally positive finite receiving
channel; its missing small receiving ball, classical approximation error,
exit event and far-receiver tail have all been paid. Only the ORIGINAL
U_alpha supplies the sharp spatial modulus.

## PMC6. Diagonal cutoff passage and exact scope of the limiting law

Carry the unchanged initial tag and the actual row control. Extend the
retained-mark q by any fixed admissible even multiplier on
|w|<=delta_alpha solely to embed it in OLU's compact control space.
For a compact smooth test the difference between the actual cutoff
generator and this extended full generator is at most
C_phi delta_alpha^(2-sigma), uniformly in the actual phase and control.
Consequently OLU's path/control passage yields a full stable-comparable
actual kinetic law in the structural interval, with the original tag,
X'=V, zero symmetric drift, no continuous velocity covariance, and no
fixed-time jumps. The small-jump quadratic rate C r^(2-sigma) pays the
last two assertions in the usual way.

The uniform original-field noisy risk PMC11 passes at every fixed
positive observation radius. The limiting tag is therefore a Borel
function of physical (t,X_t) on occupation measure. If countably many
payoff constructions are mixed, the same common-field proof and CCL's
retained-index compactness give one common label for every fixed
component. Since the constants here depend only on ||F_alpha||_infinity,
this interface also permits alpha-dependent bounded payoffs directly;
there is no derivative-norm growth analogous to FCD's smooth-forcing cost.

What is NOT being claimed: the original reference physical path law is
preserved after changing q; g_t or xi_t converges; the nonlinear selector
formula survives the alpha/cutoff limit; all payoff-generated laws share
a common Markov semigroup; or any scalar-forward probe residual vanishes.
The preserved items are the prescribed initial tagged law, one actual
full-stable limiting control law, and uniform readability via the ORIGINAL
sharp field. Turning this richer bounded-corrector family into a scalar
identification or communication theorem is an additional mathematical task.
