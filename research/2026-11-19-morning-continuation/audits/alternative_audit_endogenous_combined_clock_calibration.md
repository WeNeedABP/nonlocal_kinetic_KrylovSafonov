# Independent audit of EJC32

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: `notes/receiving_endogenous_joint_current_fixed_clock_calibration.md`,
frozen blob `42d141f9289e5ee63cecdf15dc866ca875d9f8b9`.
Verdict: **NO_GAP_FOUND in the stated static full-tail scope.**

Read the candidate completely. Reconstructed its STC/SBC input and the
same-prior amplitude step of OAC32, which I independently audited at
`59b177240a99ab66b44aa179abd97c577d1784e0`. The new argument really
uses one smooth bounded original field, one common population, the
actual optimized Brier posterior, and the full best row gain. It does
not supply the native original equation or its time history.

## Fixed observer and shifted actual priors

Moving the rare and far-main atoms to spatial coordinates one and two
does not change the full vertical marginal upper bounds. Near output
(0,R), the rare contribution is epsilon_R times K near (-1,0), which
is uniformly positive over the compact amplitude interval by the
relative kernel bounds and positivity at the origin. The color-zero
tail is comparable to epsilon_R there. The far main contribution is
negligible since C_*>2 and its tail exponent retains the SAME
coefficient of |v|^a. Near output zero the color-one posterior tends
to zero. Thus the vertical endpoint lower bound and the risk comparison
from SBC survive with fixed constants.

The ideal input priors are independent of the amplitude tau. The exact
nonnegative Brier amplitude derivative therefore gives the same
integrated dissipation bound. The summable R_n^(-1/2) exceptional
sets select ONE fixed amplitude for the entire subsequence; no
observer parameter is optimized anew for each prior. The small fixed
t0 respects the endpoint bound b<=1/2. STC's soft-tail construction
has no hard-cap large-amplitude threshold to violate here.

## The opposite endogenous feature is retained exactly

At the source atoms the prescribed own feature is one and the opposite
feature is delta=exp(-kappa). This gives exactly
P0_delta=P0+delta P1 and P1_delta=P1+delta P0. Direct multiplication
and division by their total gives

    E_delta=((1-delta)^2/(1+delta)) E_ideal
                                      +delta/(1+delta),

because the ideal total input mass is one. For every fixed symmetric
translation-invariant Levy generator, the total output density gains
the factor 1+delta and each posterior difference gains
(1-delta)/(1+delta). Thus EVERY Brier dissipation gains exactly
(1-delta)^2/(1+delta), including both endpoint and own amplitude.

The chosen delta may depend on R after the fixed observer has been
selected. No varying delta is differentiated in the amplitude identity;
the latter was applied to the ideal priors first, and then the exact
square scaling transfers its bound. This avoids a possible circularity.

## One globally bounded original receiving field

The actual backprojections A_j are strictly positive and at most one.
Every fixed relative derivative is bounded by the corresponding
kernel constant. The same holds for S_j(w)=A_j(v_j+w)+A_j(v_j-w)
and hence for the derivatives of log S_j. Its evenness gives a
uniform quadratic change from S_j(0)=2a_j.

The smooth clipped positive logarithm Y_j is nonnegative, even,
zero at the source, and bounded by log(1/a_j). Its small-mark
quadratic bound and large-mark O(1+|w|^a) bound have constants
independent of a_j. The latter is a consequence of the GLOBAL
translation comparison of the full STC density, integrated against
the same positive posterior weight. It is not inferred from unrelated
upper and lower tail exponents.

For each fixed R the a_j converge to positive limits as delta decreases
to zero. Therefore kappa can simultaneously satisfy the bounded-field
condition and all contamination bounds. Defining the entire own fiber
by Y_j/kappa or 1-Y_j/kappa preserves the source values and stays in
[0,1]. Disjoint spatial cutoffs then extend all three fibers to one
globally smooth [0,1]-valued W. All velocity receivers of each atom
stay on its specified full fiber. The opposite feature there is
EXACTLY delta exp(Y_j), rather than an omitted correction.

## Full reserve and complete optimized gain

For the own feature the paired backprojected curvature is
C_own=exp(-Y)S-2a. It is zero above the logarithmic cutoff, bounded
by C a on the remaining range, and bounded by C a |w|^2 near zero.
Expanding the two exact Phi terms gives precisely

    (p/2) int [C_own+2aY-L_log] nu.

The full paired log-kernel clock bounds the last integral by C a;
the uniform full integral of Y gives the same bound. Thus the
nonnegative reserve is at most C p a. All factors of one half agree
with the paired stable generator and with the candidate's definition
of the reserve as an unpaired full integral of Phi.

For the opposite feature, exp(Y)<=1/a and its fixed derivatives have
the same bound up to constants. The paired curvature is therefore
bounded by C(delta/a) min(|w|^2,1). Its exact reserve has the
additional feature-log term -2 A_opp Y; dropping this nonpositive
term gives a valid upper bound while the paired small-mark
cancellation is retained in the remaining difference. This proves
the stated C p delta/a bound with the full stable tails present.

The homogeneous Brier identity is exactly
sum_j p_j sum_i g_i(z_j)A_i(z_j)=E_delta, so the sum of the own
p_j a_j is at most the actual risk. Choosing
delta sum_j p_j/a_j<=epsilon_R and delta<=epsilon_R^2 controls
all opposite components. Consequently Res+Gain<=C E_delta with
one constant independent of R and kappa.

Since the original row is 1 and the feedback interval is [1/2,3/2],
the exact measurable pointwise optimum is q=1+(1/2)sign(c), giving
Gain=(1/4)int|c|. The c is the symmetric second difference of the
ONE common backprojected field H, so the maximizing row is even
and state based. The estimate controls this full optimum, not just
a smaller lower-bound gain available from an annular selector.

## Combined deficit, scaling, and native exclusion

The actual endpoint remains at least c R epsilon_R, while the
actual own-amplitude term is at most C_m sqrt(R) epsilon_R along
the fixed-observer subsequence. The positive reserve and full gain
are O(epsilon_R). Dividing the resulting negative bound by
E_delta<=C epsilon_R gives divergence to minus infinity.

Under the stated kinetic scaling the source atoms remain distinct
and lie in a fixed compact phase box. The risk has no determinant
factor; every physical stable mark integral and the endpoint gain
the factor 1/h, while the dimensionless own-amplitude dissipation
is multiplied by m/h in the current. Thus the scaled fixed-clock
failure has exactly the claimed normalization.

The candidate correctly withholds the native sharp modulus, original
backward equation, actual population history, and zero-birth
source/capacity ledger. In particular the static choice 0<=W<=1
and own source values 0 or 1 does not authorize a future original
PDE continuation preserving those inequalities. Adding the original
barrier and its source reserve changes that problem. EJC32 excludes
a generic combined clock from static optimizer/feature algebra; it
does not exclude the remaining ZDH/ODP history-sensitive estimate
or the authoritative target.
