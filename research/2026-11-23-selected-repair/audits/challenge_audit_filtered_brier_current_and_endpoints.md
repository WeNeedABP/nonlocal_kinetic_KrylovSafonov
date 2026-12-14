# Independent audit of FBO37: filtered Brier current and native endpoints

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_filtered_brier_overlap_complete_current_and_endpoints.md`,
exact Git blob `166b2fe9a732d3364fcf53deaa3ccc0375588b5e`.
Verdict: **NO_GAP_FOUND in the stated finite-stage identities, endpoint
estimates and explicitly conditional closing calculation**. The new
selector construction and complete receiving/current estimate remain
unproved in the source, and this audit does not supply them.

I read the complete candidate, LPC37
`68a39aa6dc9f1b8708ee3823716861ecd25128eb`, and LCF37
`b9aa6e0f0c52ce09ce37b638e8cd2526ecbe0df2` in full. I re-read the
complete NCF source and matched audit earlier in this window, and the
complete PGC source immediately before this audit. I previously read
and audited the relevant USP, PMI and full covariance-copy inputs.
The full-row source feasibility and literal independent RTO observer
are kept throughout.

## Positive arrays, Euler equation and actual copy

For b_0,b_1>0 the derivatives of b_0b_1/(b_0+b_1) are r^2 and
(1-r)^2, respectively, where r=b_1/(b_0+b_1). This proves F3--F4.
The two arrays are positive at every output whenever their original
feature masses are positive. At the native entrance this follows
from u_0<L and the later small classical birth. F9 and actual Dynkin
make each feature mass nondecreasing on a feasible history. This
is a statement about the actual history, not all trial priors.

At the receiving kernel, the excess loss from retaining the OLD
decision is exactly p_b(r_b-r)^2. Subtracting the original minimum
gives F5 with its stated sign. USP's current boundary variance mark
does not change P_N(t,e), so the receiving kernel is w_N(K*G_b).
Thus F6 contains the genuine favorable adaptation square and the
literal Gaussian-factor copy. It is not a convolution of Kw.

Since 0<=ell<=G<=1, comparing trial decisions bounds the difference
of risk values by ||k_b-k||_1. F5 then bounds its adaptation square
by twice that norm. The scalar-block Gaussian covariance addition
has L1 increment at most C min(b kappa^2,1), and multiplication by
0<w<=1 preserves that bound. Its capped stable-variance integral is
finite for 0<sigma<2. All parameters are fixed before that integral.

## Complete physical product and the retained square

After freezing the old output decision by its Euler equation, the
source generator acts on k g_i. Its exact product formula is
k A g_i+g_i L k+Gamma(k,g_i), together with the explicit kernel-time
term. The common free chart used by USP/LPC absorbs transport in
the phase law; the native endpoint covariance is returned to physical
same-time coordinates separately. With that convention F7--F8
count Gaussian covariance evolution once, through the actual copy.

The scalar cutoff-square Bregman remainder is at least (Delta a_i)^2,
including either crossing of the cutoff. The height derivative is
-2a_i/L, so A h_i+delta_src J_i<=-eta gives F9 with the correct
positive source sign. The algebra

    k(Delta a)^2+Delta k Delta(a^2)
       =k'(Delta a)^2+2a Delta k Delta a

then proves F10 exactly. No small/large physical mark is removed.
At a source with a_i=0 the mixed term is zero and the incoming
square remains. The ledger F11 follows from G<=1 and the sum of
the nonnegative generators, using the true future-buffer entrance
deficit. It has scale 1/L, not 1/H.

The local Bregman countercheck F12 is arithmetically correct:
the product a'd' is 1/4-epsilon^2, and the two first variations
cancel. Its two symmetric receivers also have zero paired affine
height change. The source properly limits this to algebra; it has
not realized those decisions as an actual posterior or supplied
all other receiving/source constraints. The warning about the
Gaussian ratio (Delta k)^2/k' is also necessary for full stable tails.

## Coarse and fine interfaces

At each phase only one filtered feature can be positive. The
filtered decision objective therefore differs from the active-label
binary objective by removing a weight 1-G with loss in [0,1].
Taking the two separate infima gives F13; no common minimizer is
assumed. Its coarse cost is 2m(E D+u)/L. The fixed native coarse
Gaussian overlap and the positive corrected-kernel comparison give
the claimed structural entrance after choosing L sufficiently large.

The filtered posterior pair has total mass m E G<=1 and ordered
opposite mass EXACTLY F_N. Each positive slot has h_i<L, so the
sum of original own heights is below 2L. Applying the literal NCF
inequality, with its already cancelled classical approximation errors,
gives separation exp(-(2L+C_*)/b_*). The one-slot marginal is
g_i mu k, which is bounded by mu K; thus its Gaussian-noise
exponential bound is valid even though the carrier is a subprobability.

In the current physical chart, CFC's positive covariance amplitude
Q_N and the two squared posterior noises have a joint exponential
moment. The full kinetic distance is at most
C h^(1/sigma)(1+Q_N+|N_0|^2+|N_1|^2). Markov's inequality therefore
proves F15 with C_2=2/b_*. This is a genuine superalgebraic endpoint
for fixed L, with no O(1/H) phase-label replacement. All constants
apart from the displayed separation factor are uniform in L,H and
the later native stage.

## Conditional closure and selector scope

For the additional current premise, the integrating factor is
h^(-gamma). At h=H^(-a), the error is at most
C H^(-delta+a(gamma+m))(log H)^b by the total mass bound on nu_H.
The fine factor is H^(a gamma) times
exp(-c H^(a/sigma-C_2 ell)). Both tend to zero under the stated
strict inequalities. There is no O(1/H) face term here, so the older
restriction a gamma<1 is unnecessary. At fixed L, an exact relative
current with finite gamma would likewise contradict the terminal
face. None of these implications proves that current.

The trial-prior problem in section 7 is real and correctly retained:
if both feature masses vanish, a positive convolution kernel does
not make p positive, and the marginal Euler decision is not uniquely
specified by the zero risk. Positive actual feature masses do not
automatically repair every lagged trial objective. A new regularized
selector and positive-mass limit argument are needed; the source
does not assert that they have already been completed.

Finally the Hellinger comparison follows directly from Cauchy--Schwarz,
2 int sqrt(b_0b_1)<=2 sqrt((int p)F_N)<=2 sqrt(F_N).
The unbounded Hellinger decision ratios are not assigned the Brier
receiving estimates. No correction to the frozen candidate is requested.
