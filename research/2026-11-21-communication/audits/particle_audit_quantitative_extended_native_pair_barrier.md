# Independent audit of EGB36 v2

21 November 2026 UTC. Auditor: `/root/height_particles`.
**Verdict: NO_GAP_FOUND in the stated EHT/NCE native scope.**

Reviewed `../notes/root_quantitative_extended_native_pair_barrier.md`,
blob `b8703617035141d548d25fde30cd7080bec2f708`.
The exact first version `4a20ccf240aa9b97d47ad981e051d935913b8aa9`
is preserved by its author. This review requested the sole precision
revision: an optional near-attainment error must be o(1) in the
NORMALIZED height objective, hence o(epsilon_n) in the raw envelope
objective. The assumed exact attainment already avoids that issue.

## 1. Exact antecedents read and scope of independence

I reread the complete EHT35 source at exact blob
`503304cdeba4d06b37e77bf1321ab7586672034a`, including the entire
contact formula, strong compactness and one-sided representative,
common-majorant curvature family, and original global E18 barrier.
I also reread NCE36 v2 at exact blob
`c1b91533e5a557be125893483830a52a3f6c9c31`, with particular attention
to its pointwise harmonic-union epigraph, common sequence, all-time
actual trace, and actual receiving-compensator argument.

The present review independently reconstructs EGB's NEW quantitative
contact-probability passage and its use of those exact trace inputs.
It does not constitute another independent proof of every historical
finite-stage HSP/SCR/RTM construction. Nor does it upgrade a local
native pair premise to a global one. Every contact used must remain
in the declared original legal comparison scope.

## 2. Finite-stage deficit, tightness, and post-limit first moments

At fixed curvature c and a good common convergence time, EHT's
barycentric formula gives exactly

    E phi_n(Y_i,n)+(c/2)E|Qbar^(1/2)(A_i,n-z_i)|^2
                                                    =h_i,n^c,
    phi_n(y)=[1-exp(-epsilon_n y/2)]/epsilon_n.

All integrands are nonnegative. At this stage phi_n saturates,
so it does NOT control the untruncated finite-stage first moment
E Y_i,n. EGB correctly avoids that false inference.

For each fixed R, monotonicity gives
P(Y_i,n>R)<=h_i,n^c/phi_n(R), and phi_n(R)->R/2. This proves
height tightness after taking limsup in n, then R to infinity.
The quadratic term gives phase tightness. Finitely many initial
indices do not affect subsequential tightness. Every joint weak
limit therefore has a finite nonnegative height coordinate.

For the moment passage, concavity and phi_n(0)=0 give

    phi_n(y)>=[phi_n(R)/R]min(y,R).

The bounded continuous truncation min(y,R) passes under weak
convergence. Its limiting expectation is at most 2h_i^c. Monotone
convergence in R then proves E Y_i<=2h_i^c. Lower semicontinuity
of the quadratic phase cost simultaneously gives the displayed
spread bound 2h_i^c/(c q_*). No uniform integrability of Y_i,n,
nor any finite-stage receiving first moment, has been inserted.

## 3. Passing the complete native constraint, including the diagonal

Products of the two tight contact probabilities converge along
the common subsequence. At every finite stage the original native
pair premise applies to their contact pairs. The varying barrier

    b_n(q)=[2exp(-c_bar epsilon_n)-1-q^(epsilon_n)]_+/epsilon_n

has the exact sequential lower limit b(q)=(-2c_bar-log q)_+.
For q_n->q>0 this follows from expansion at bounded log q_n.
For q_n->0, monotonicity gives b_n(q_n)>=b_n(delta) for every
fixed delta>0 and all large n; then delta decreases to zero.
Thus the lower limit on the diagonal is infinity, even when q_n
approaches it at an epsilon-dependent rate.

A finite-dimensional Skorokhod realization of the joint weak
subsequence now gives Y_0+Y_1>=b(d_0(A_0,A_1)) almost surely.
Its height sum is finite and integrable, so coincident limit
contacts have zero probability. These contact laws are only
deterministic same-time comparison tools; EGB assigns no kinetic
path law or actual jump interpretation to them.

## 4. Jensen and the retained coefficient

The snowflake distance |x-x'|^(1/(1+sigma)) is a metric, and
adding |v-v'| preserves the triangle inequality. The second
moment bound therefore yields

    E d_0(A_0,A_1)
      <=d_0(z_0,z_1)+C[(M/(c q_*))^(1/2)
                           +(M/(c q_*))^(1/(2(1+sigma)))].

Here M is the sum of the two extended centre heights, assumed
finite; each fixed-c centre height is bounded by M. The function
b is convex and nonincreasing, with its extended lsc value at
zero. Hence

    2 sum_i h_i^c >= E(Y_0+Y_1)
       >=E b(d_0(A_0,A_1))>=b(E d_0(A_0,A_1)).

All terms are nonnegative, so there is no signed-integrability
ambiguity. Increasing c along EHT's COMMON-majorant cofinal family
makes the contact-spread error vanish. The left side is at most
2M, giving EGB E5 with exactly the claimed coefficient two.
At coincident centres the right side diverges, recovering the
finite-height disjointness. If M=0 the same conclusion follows
directly from the zero quadratic spread and zero height moments.

## 5. The arbitrary-time extension uses only fixed-curvature bounds

At an exceptional interior time t where the two extended heights
are finite, fix c FIRST. EHT's declared one-sided representative
gives good times approaching t from its prescribed side, with
both h_i^c(t_n,z_i) converging to h_i^c(t,z_i). The local lower
eigenvalue q_* of the transported matrix is uniform on that time
neighborhood.

Repeat the preceding finite-c inequality at those good times,
using their OWN sum h_0^c(t_n,z_0)+h_1^c(t_n,z_1) in the spread
estimate. This sum is bounded by M+o(1). One does not need, and
must not claim, that the extended supremum heights at t_n are
bounded. Passing t_n to t gives the fixed-c inequality with M
as an upper bound; only afterward does c increase. This verifies
Section 5 without interchanging the curvature limit and the
one-sided time trace.

The conclusion holds for the specified deterministic EHT fields
at every interior time and phase point. Arbitrary changes on
null time sets are not covered.

## 6. Actual source and common-velocity receiver consequences

NCE's actual trace is precisely Hcal_i(t,Z_i,t)<=H_i,t/2.
Combining it with E5 gives

    H_0,t+H_1,t>=(-2c_bar-log d_0(Z_0,t,Z_1,t))_+

simultaneously on the product of the two full-probability all-time
trace events. Independence is not needed for this deterministic
pair inequality itself; it is relevant to PMR's subsequent actual
relative row construction.

For receiving marks, NCE first obtains the trace at each ACTUAL
post-physical-jump state, retaining simultaneous height changes,
and then disintegrates its actual marked compensator. This is the
valid trace used here, not an assumed identification with the
ordinary-control receiving graph. Predictable dominated common-u
channels preserve it for both parents. Applying E5 to their
actual receiving marginals yields

    Y_0+Y_1>=[-2c_bar-(1/(1+sigma))log|X_0-X_1|]_+.

The statement is an ordinary source-time receiving-compensator
statement. It is not an all-velocity trace at a separately chosen
spatial crossing time. Expanded receiver carriers must remain
within the original comparison scope; when that premise is global,
the compact exhaustion does not impose an extra fixed velocity ball.

Finally, |D|<=h^kappa and |W|<=h^nu imply
d_0<=2h^min(nu,kappa/(1+sigma)). The actual total-height lower
bound is therefore E15, with only a fixed additive constant.
The common-u lower bound is at least one on that spatial gate
for all sufficiently small h. These are precisely the native
phase and receiving premises used in NGC36.

## Verdict and limit of the result

The quantitative original pair barrier survives the whole
envelope/contact/height limit and transfers to the compatible
actual laws with the claimed constants. No gap was found after
the normalized near-attainment wording was corrected.

The result supplies a native separation and receiving-height
bridge. It establishes neither a spatial occupation density nor
a paid normalized pair-kernel copy current, and it does not
resolve the unrestricted target.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
