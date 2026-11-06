# A ballistic-clock reset coupling, and its exact cutoff loss

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete finite-cutoff auxiliary coupling, author checked.
This tests the positive-overlap premise in SAC/CSO with actual processes
and full initial velocity averaging. It does not prove a cutoff-uniform
overlap bound or resolve the target.

Relevant inputs read in full: SAC and WCR (20261027a), AVF's independent
audit, and `overlap_probe.md` (OP), fetched at blob
`01e627265ec10e6ad28f8f0e2e5ba04a55eebaea`. Unlike OP's scalar reset,
the event below erases both kinetic coordinates. Its quantitative loss
comes from suppressing the finite adaptive remainder before that event.

## BCR1. Setting and initial density overlap

Use backward elapsed time, so `dX=-V dt`. The same kernel acts on both
populations, is even in its increment, and has stable bounds
`lambda_0 |h|^{-d-sigma} <= K <= Lambda_0 |h|^{-d-sigma}`.
Assume that for one `0<epsilon<=1` it is exactly
`a_0 |h|^{-d-sigma}` whenever `|h|<epsilon`, for a constant
`a_0 in [lambda_0,Lambda_0]`, as for the particular
classical TVA realizing kernels after a finite channel is split off.
An independent annular channel removed for SAC does not change this
property at sufficiently small increments. In CSO, `a_0` is the original
lambda whereas `lambda_0=lambda/2` is a convenient residual lower bound;
the reset domination below uses the latter.

Start at deterministic spatial points `x_0,x_1`, with the same initial
velocity probability density rho, compactly supported in `B_A`. Fix
`0<s_0<s_1` and assume

\[
 \inf_{s\in[s_0,s_1]}
 \int \min\{\rho(v),\rho(v-(x_0-x_1)/s)\}\,dv\ge m_0>0.       \tag{BCR1.1}
\]

A common uniform density on a sufficiently thick fixed annulus satisfies
this for bounded `x_0-x_1`: take the annulus radius and width large enough
relative to `|x_0-x_1|/s_0`. In the near-extremal application that annulus
is fixed before alpha tends to zero, so its larger fibre-purity constant
is allowed. The process is stopped only on a larger fixed phase domain
containing the construction below.

## BCR2. Couple the initial velocities conditional on a future clock

Choose `R>A+1` large enough that the common additive small-jump process

\[
 L^\epsilon:\quad
 a_0\mathbf1_{|h|<\epsilon}|h|^{-d-\sigma}\,dh
\]

obeys

\[
 \mathbb P\{\sup_{r\le s_1}|L_r^\epsilon|\le R-A\}\ge 3/4.  \tag{BCR2.1}
\]

This choice is uniform for `epsilon<=1`: its second-moment maximal
bound is `C a_0 s_1 epsilon^{2-sigma}`. Let H be uniform on one
fixed destination ball lying outside `B_{2R}` and inside `B_{4R}`.
At every state `|v|<=R`, the original jump measure dominates the
finite destination reset channel

\[
 \kappa H(dv'),\qquad \kappa>0
\]

with structural kappa depending on the chosen R and the ellipticity.
All reset increments are bounded away from zero. Split this channel
from the kernel and use a common rate-kappa Poisson clock, applying a
reset in a coordinate exactly when its velocity lies in `B_R`. The
remaining finite part need not be even; the complete marginal kernel
is unchanged and remains even.

Let S be the first common reset-clock time. Conditional on S=s, couple
the two initial velocities with their prescribed marginal density rho
so that

\[
 V_0^0-V_0^1=(x_0-x_1)/s                                      \tag{BCR2.2}
\]

with probability equal to the overlap in (BCR1.1). Explicitly the
matched component has density
`min(rho(v),rho(v-(x_0-x_1)/s))` for `V_0^0=v`; its second coordinate
is `v-(x_0-x_1)/s`. Couple the two leftover nonnegative densities by
their product after normalization. This also gives a measurable joint
coupling in s. For s outside the indicated interval any coupling may
be used.

Each marginal initial velocity has law rho for EVERY s. Consequently
S is independent of each individual initial velocity, as required by
the marginal process construction. The joint coupling is anticipative;
no coadaptedness claim is made. All other noise is independent of S and
of the conditional initial pair. The marginal laws are exactly the
original laws, not laws conditioned on a successful meeting.

## BCR3. A genuine full-phase coalescence event

The residual finite jump densities can be constructed with common
dominating proposals of density
`Lambda_0 1_{|h|>=epsilon}|h|^{-d-sigma} dh`, using the appropriate
state-dependent acceptance probabilities in each coordinate. Removing
the reset channel only decreases those densities. The proposal rate is

\[
 Q_\epsilon=C_{d,\sigma}\Lambda_0\epsilon^{-\sigma}.          \tag{BCR3.1}
\]

Synchronize the additive `L^epsilon` noise. On the event of no residual
proposal before S, the two velocities differ constantly, so

\[
 X_s^0-X_s^1=x_0-x_1-s(V_0^0-V_0^1).
\]

Thus on the matched component (BCR2.2), their positions agree exactly
at S. Use the event `sup_{r<=S}|L_r^epsilon|<=R-A`; conditional on
`S=s in [s_0,s_1]`, its probability is at least the bound in (BCR2.1).
This event only observes noise up to S, which matters for the subsequent
conditional survival estimate. Both pre-reset velocities are in `B_R`,
so the common reset sends both velocities to one independent H destination.
The entire phase state then agrees. Synchronize all future proposals,
marks, acceptance uniforms and additive noise. Since the kernels are
the SAME at the common phase state, the two paths remain equal.

The success probability is at least

\[
 p_\epsilon\ge \frac34 m_0
 (e^{-\kappa s_0}-e^{-\kappa s_1})
                         e^{-Q_\epsilon s_1}>0.              \tag{BCR3.2}
\]

The small-noise event, the no-proposal event, and the reset mark require
no favorable acceptance assumption. At the reset the position is in a
fixed bounded region, since all pre-reset velocities were bounded by R.
Choose the stopping domain with a fixed spatial and velocity margin
around these states. The original even-kernel maximal estimate then
gives a fixed `delta>0` and probability at least `1/2` of remaining
inside that domain for delta after coalescence. This estimate uses the
complete original marginal kernel after the meeting, not the non-even
remainder obtained by removing the reset channel.

The shared post-meeting occupation is a common submeasure of the two
actual projected `(physical time, X)` occupation measures. Hence their
common-part mass is at least

\[
             (\delta/2)p_\epsilon.                           \tag{BCR3.3}
\]

Discounting by the SAC first-channel factor only multiplies this by a
fixed positive constant on the chosen finite horizon. In particular
this argument respects the physical clock; it does not erase time as
in TER, and it does not merely put the paths into the same small ball.

## BCR4. Why this does not close CSO

The bound degenerates like `exp(-C epsilon^{-sigma})`. TVA provides
individual kernels with a positive additive-noise cutoff, but no
uniform positive cutoff while its approximation error tends to zero.
CSO's overlap upper bound is `C alpha`; an arbitrarily small
`p_epsilon` cannot contradict it when epsilon depends on alpha without
quantitative control.

The exact missing replacement is to retain the state-dependent jumps
below a fixed macroscopic cutoff while still achieving a full-phase
meeting with a structural probability. Merely keeping their position
error small gives a transport-distance comparison, not a common
submeasure; OP4 and AEG explain that distinction. A common reset of the
ballistic shear alone also leaves different hidden velocities, so the
same-kernel synchronization after the reset is then unjustified.

This finite event construction resolves the clock/initial-density
compatibility of a ballistic meeting. It does not resolve the
all-scale state-dependent noise between launch and meeting.
