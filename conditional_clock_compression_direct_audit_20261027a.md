# Independent reconstruction of the conditional-clock compression obstruction

Date: 2026-10-27. Reviewer: `/root/direct_hitting`.
Candidate: `conditional_clock_overlap_compression_obstruction_20261027a.md`,
frozen blob `7df432fee84c5ee7717e317d4a834e7066a5ae35`, read in full.
The reviewer authored CJO/RSF; this report independently reconstructs
the NEW CCO counterexample and its use of those geometric identities.

**Verdict: NO_GAP_FOUND in CCO1--CCO7**, conditional on the saved IM2
finite-shell invariant-concentration construction. The full IM source
at `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676` and FIC at
`250b9711a583fab99f4065d3afe7f30d28383f69` were fetched/read. Their
reset interface was reconstructed below; their earlier independent
invariant-measure audit remains the proof audit of IM2's internal
two-scale construction.

## CCD1. The microscopic input and the order of choices

FIC's reset is a genuine common Haar destination on the circle, of
rate independent of the shell list. Thus its mixing error bound holds
for every initial circle probability. CCO may choose T_N with error
at most 1/N, then use the projection of its fixed interval-uniform
initial law. No initially concentrated data are inserted.

The IM2 almost-full invariant mass can be restricted to a compact
subset by inner regularity, losing another 1/N. Closed neighborhoods
of that compact set decrease to the set itself, so Haar continuity
from above supplies the stated eta_N with small thickened Haar mass.
All microscopic constants and eta_N are fixed before delta_N is
chosen. Hence the four smallness requirements in CCO3.6 are compatible
for every positive sigma, even when D_N grows very rapidly.

## CCD2. Full-class actual noise and proposal variation

On selected shells the baseline multiplier is a_0-epsilon=lambda and
the adaptive addition is epsilon(1+cos); their sum is a_0+epsilon cos.
Off the shells it is a_0. Thus the full original lambda/Lambda bounds
and increment evenness hold exactly, before and after the write stage.
Below the smallest shell the baseline is constant stable. The adaptive
proposal measure is finite for every fixed N and delta_N and has the
stated acceptance probability. It is one x-independent Markov kernel.

The scaling of the ALL-proposal first moment is

\[
 \tau_N\,2\epsilon\int_{\delta_N S_N}
                         |w|^{-\sigma}\,dw
   =\delta_N T_ND_N.
\]

Consequently G_N has probability at least 1-1/N, and on it both the
accepted mark sum and every branch's time-weighted mark sum satisfy
the asserted simultaneous bounds. Rejected proposals are counted,
so there is no branch-dependent exception hidden in that event.
No part of the additive baseline is suppressed. For sigma>=1 the
argument uses its cadlag path and time integral, never its variation.

The scaled circle clock during the write stage is exactly T_N.
FIC's uniform initial-law estimate therefore proves CCO3.8. Fubini
with the independent common initial density gives E beta_N<=C/N.

## CCD3. Conditional shooting and the unknown clock

After all adaptive proposals, direct integration of backward transport
gives `x_i-s(v+A(v))+B(v)+C_s`. At a fixed noise realization there are
finitely many accepted/rejected branches, each affine in initial v,
so the conditional image density used in CJO exists. The same functions
A,B apply at both spatial starts because the kernel is independent of x.

Good terminal velocities give membership in the random fan E_i:
the term B changes its phase by at most eta_N/2, precisely the amount
covered by the Haar-small thickening. The common baseline translation
and L_tau contribution are retained in both fans.

Membership in the OTHER fan has phase

\[
 (v+A(v)+L_{\tau_N})/\delta_N
                    +(x_1-x_0-B(v))/(s\delta_N).
\]

The second coefficient has magnitude at least 1 for large N. For each
fixed v and already determined branch, `u=y+a/s` is monotone with
inverse Jacobian at most 4/|a|. Counting complete and partial periods
gives exactly the uniform `C H(E)` bound even for arbitrary Borel E.
This proves the averaged cross-fan bound without allowing the
acceptance decisions to know s. The elementary wedge upper bound and
the bad initial mass then give conditional overlap O(1/N).

## CCD4. Product mass stays finite and nonzero while UI fails

For every branch pair the matching shift has derivative denominator
`Delta+B_0-B_1`, between Delta/2 and 3Delta/2 on G_N. The inverse
Jacobian upper bound is `2s_1^2/Delta`. Enlarging each shift interval
to the line and summing the exact branch partitions leaves L squared;
this verifies CCO6.1 independently of the number of branches.
Restricting the second initial law to mass beta gives CCO6.2 with
constant `2 c_0 s_1^2 L/Delta`.

For c_0=1/8, L=8, Delta=s_0=1 and s_1=2, the common shift interval
has length at least 1/4 for large N. CJO's lower bound is 1/96 and
the preceding upper bound is 8, exactly as recorded. The bad-branch
product contribution is at most 8 beta_N.

On G_N both conditional receiving supports lie in the displayed
fixed-width interval around C_s. Intersecting that interval with the
thin periodic fan has clock-space area O(1/N), uniformly in the
random phase translation. Therefore a positive expected weighted
product mass lies on a set of vanishing expected area. On the part
where p_0+p_1<=K, the product is at most K squared/4 and s<=2.
This proves the claimed positive tail lower limit for every fixed K.
There is no rare-event/infinite-product sleight of hand: the total
weighted product is bounded by 8 on G_N, whose probability tends to one.

## CCD5. Why actual overlap survives

After the write stage the adaptive channels are switched off. The
baseline contains an independent constant stable component of strength
lambda. Its POST-write increments are independent of all write-stage
information and of the remaining future baseline. Integrating them
through position gives the precise stable scale proportional to
`(s-tau_N)^(1+sigma)/(1+sigma)`.

Removing only this fresh component leaves a uniformly tight center:
before the write cutoff use the original even upper bound, and
afterwards use the nonnegative even remaining baseline. The same
maximal velocity estimate applies uniformly, and integration bounds
position. The stable density has a strictly positive continuous floor
on the necessary compact set, uniformly for 1<=s<=2. The candidate's
finite positive jump-subdensity argument proves positivity; Fourier
integrability proves continuity. Mixing over the tight center gives
the stated common interval density floor for both unconditioned laws.

Thus CCO really separates `E min(p_0,p_1)` from
`min(E p_0,E p_1)` on the SAME observation interval. It refutes a
uniform conditional-initial-velocity shooting bridge and the proposed
conditional weighted-product UI premise. It neither refutes CSO nor
constructs an irregular bounded solution. Any future coupling through
initial-velocity shooting must retain some baseline randomness or
change the noise coupling; conditioning on the complete common noise
has now been explicitly ruled out as a uniform route.
