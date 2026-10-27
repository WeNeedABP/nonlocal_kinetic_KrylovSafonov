# The actual stopped solution value supplies the zero-source predictor

Date: 2026-10-26. Author: `/root`.
Status: clarified auxiliary application; independent review requested.
The same-time spatial-overlap lower bound remains unproved.

Provenance: SCI supplies the actual approximating process, essential source
bound and exact exit values. PFG supplies the Borel Markov-potential jump
representative; its argument works for any bounded terminal observable.
PEM supplies original-energy moments and finite-channel likelihood transfer.
The harmonic replacement below is a direct application of those inputs,
not a new finite-control principle. Unlike the canonical-posterior theorem
SPE, this application does not need positive receiving fibers or density
ratios. It makes no claim about the energy of the canonical posterior.

## SHR1. One terminal observable on the actual absorbing state

Use PHYSICAL position X and backward transport X'=-V throughout this note.
Let the common absolute process clock r range up to T, with physical time
t_*-r. Choose T so t_*-T>0 and choose spatial and velocity stopping
boundaries strictly inside the original classical equation region.
Use the SCI full stable baseline plus its finite residual, at one fixed
consistency parameter. Stop on the first geometric exit rho; at that time
retain the actual pre/post phase, exit time and mark in an absorbing
record. The deterministic cap T is not a geometric exit. All initial
phases and the source states used below have the prescribed spatial margin;
velocity overshoots keep the same spatial coordinate inside B_1.

Normalize the original solution so 0<=f<=1 on the whole required strip,
including exterior velocity values. SCI's source/consistency bound is

    eta=||h_f||_infinity+e_f(epsilon_cut).

The phase extension and absorbing rule are COMMON to every population.
For the full absorbing Markov state W, define a SINGLE Borel terminal
observable Phi as follows:

    Phi(W_T)=f(t_*-T,X_T,V_T)                    if live at T;
    Phi(W_T)=f(t_*-rho,X_rho,V_rho)              if absorbed.

At a nonjump exit use the actual boundary value. This is a deterministic
function of the retained record, independent of any initial binary label.
SCI's exterior clipping and Borel repair are understood. Define

    h_r(w)=E_(r,w) Phi(W_T),   0<=h_r<=1.             (SHR1.1)

Here the future law is always the ORIGINAL SCI continuation, not a later
controlled law. After absorption h is the constant recorded solution value.
Its jointly Borel version comes from the explicit finite-proposal Markov
construction. No classical regularity of h is assumed.

## SHR2. Exact source removal and near-extremal error

The SCI stopped formula, including its exact terminal correction, gives
from every live starting phase in the comparison region

    |h_r(x,v)-f(t_*-r,x,v)|<=eta(T-r).               (SHR2.1)

Indeed the backward drift of f is -h_f+(L_epsilon-L_K)f; integrate it to
the geometric exit or the common cap. This uses the essential source norm
because original occupation-null sets remain invisible. It does not add
a fixed velocity-tail error. On absorbed states the difference is zero.

For a binary label I initially known to the causal filtration, assume that
future original dynamics given the current phase/record are independent
of I. Then

    M_r=h_r(W_r),
    F_r=I+(1-2I)M_r=|I-M_r|                         (SHR2.2)

are bounded martingales on the population's lifetime. If it is launched at
clock a with original solution deficit d=E|I-f(t_*-a,Z_a)|, then

    E F_a=E F_T<=d+eta(T-a)=:epsilon.                (SHR2.3)

The displayed scalar formula uses deterministic a. At a bounded
stopping-time birth, the conditional bound has eta(T-a); after averaging,
use epsilon=d+eta E(T-a), or the larger deterministic bound d+eta T.

Thus the zero-source comparison can use epsilon equal to the ORIGINAL
near-extremal deficit, rather than going through a terminal posterior and
the bound E|I-E(I|W_T)|<=2delta. Choosing the posterior can have separate
optimality advantages; no comparison between the two predictors is asserted.

## SHR3. All original interior jumps and admitted finite controls

PFG2's representative proof applies verbatim to the fixed bounded Phi.
At deterministic times the Borel potential equals its cadlag conditional-
expectation martingale. Time-probability equality with left limits and
compensation give the pre-jump equality on each finite physical annulus;
the strong Markov property gives the post-jump equality. Exhausting annuli
therefore gives the actual interior jump square without a continuity
assumption at the absorbing seam.

Consequently the original interior energy A along each population obeys

    E A_T<=E F_a,
    E A_T^n<=n!4^(1-n) E F_a,       n>=1.            (SHR3.1)

The first estimate is bounded-martingale variation; the second is PEM's
conditional future-variance bound. All original microscopic activity is
retained. The potential h is defined at every prospective receiving phase
by the same original continuation, so there is no posterior-version choice.

PFG/FVG's original reset genealogy can now be applied to F with zero
source and initial error epsilon. PEM also applies to any admitted finite
predictable added-reset law, with the same ORIGINAL function h and energy.
Its likelihood moments pay both controlled error and original energy,
including the growing-rate regime in PEM4. No martingale assertion for h
under the changed law is used in this likelihood transfer.

## SHR4. Different launch clocks use the same predictor

Two low/high populations may start at different deterministic clocks
a_0,a_1<T, or at bounded admissible stopping-time births, provided they
use the same future original phase kernel, absorbing rule and cap T.
Their individual martingale and energy estimates start at their own birth
times. For deterministic births use a deterministic common observation
window J subset [max(a_0,a_1),T]. For stopping-time births use a deterministic
window J with each occupation restricted by its born-before-r indicator
(or start J after deterministic upper bounds for both births). Both
populations use the IDENTICAL live function h_r(x,v), and the corresponding
actual record value after death. No lifetime is restarted at a reset or birth.

For example, let mu_i be the live time-position occupation measure of
population i on J, with I=i, and let c_i bound its prediction error at
every deterministic observation time, including its birth indicator;
let e_i bound its original interior energy. A terminal bound alone under
a changed law is not sufficient. PEM supplies the required uniform-time
bound. A common probability velocity observation H supported strictly
inside the chosen live velocity core B_R, with subordinate original rate q,
has squared prediction error at most

    2 |J| c_i + (2/q)e_i.

The square triangle inequality proves this directly from |I-h|<=1 and
the original energy. After the common H observation, the optimal binary
posterior depends only on (r,x). For equally weighted populations its
Bayes variance is at least one quarter of ||mu_0 wedge mu_1||. Therefore

    ||mu_0 wedge mu_1||
           <=4[|J|(c_0+c_1)+q^(-1)(e_0+e_1)].      (SHR4.1)

This normalization uses mu_i conditional on its initial label, without
survival normalization. If its mass is already multiplied by one half,
the overlap and the displayed bound are both divided by two.
For the original laws c_i,e_i<=epsilon_i by SHR2--3; for admitted changed
laws use their PEM bounds. The two controllers may depend on their initial
label if their individual likelihoods are admitted: the observable h and
the subordinate ORIGINAL kernel used for the energy remain common.

This is the familiar common-observation/overlap algebra, now stated with
one absolute-clock harmonic replacement. A positive LOWER bound for these
same time-position measures is still required. Time-erased overlap,
terminal focusing, weak proximity and separate survival probabilities do
not establish that missing comparison. No Holder conclusion is asserted.
