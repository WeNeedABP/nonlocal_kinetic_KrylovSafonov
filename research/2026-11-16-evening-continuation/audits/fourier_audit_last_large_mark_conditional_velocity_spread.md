# Audit of the last-large-mark conditional velocity spread

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Verdict: **NO_GAP_FOUND at the stated constructed-smooth-stage scope.**

Target: KCS26 v1,
`notes/native_last_large_mark_conditional_velocity_spread.md`,
exact GitHub blob `a4341c08368736863914673768b56cbe1d6b408a`.

I read the complete frozen note and reconstructed its actual generator
decomposition, full receiving-weight argument, killed suffix estimates,
no-large-mark coverage, and determinant consequences. Before the freeze
I was asked to challenge the proposed mechanism and supplied a closely
related exterior-ball proof and the detailed small-process checks.
That discussion is disclosed in KCS itself. This is a separate audit
of the complete frozen statement, not a claim of independent discovery.

## 1. Exact scope and governing law

The proof concerns an already constructed smooth ordinary conservative
natural Markov stage. The original multiplier is increment even and
bounded between lambda and Lambda; the actual receiving measure is

    q(t,x,v,w)g(v+w)/g(v) |w|^(-d-sigma)dw.

The full second velocity moment is assumed where covariance and the
integrated determinant conclusion are used. The raw observation is a
strictly positive Student spatial kernel of fixed tail exponent b>d.
The proof never replaces the ordinary law by a physically truncated
law. Its small-mark process is an exact component representation.

The covariance bound is at every output for the explicit convolved
posterior. Indeed its mass is strictly positive and its second moment
finite at every output, since the kernel is bounded and the actual
second moment is finite. This avoids a choice-of-version ambiguity.

The buffer condition is material: h=c_t epsilon^(sigma/(1+sigma))
must fit inside the actual continuation interval. One can explicitly
take the admissible r range below
min(1/4,(buffer/c_t)^(1/sigma)). This is consistent with the stated
epsilon_* and fixed elapsed-time buffer.

## 2. Full large rate and canonical small drift

For r<|w|<=1, the ground ratio is bounded above and below uniformly
in v. Thus this part of the large rate is at most C r^(-sigma).
For |w|>1, the complete tail is controlled by the Student
sub-convolution inequality

    int g(v+w)<w>^(-d-sigma)dw<=C g(v).

A direct proof splits according to which of |w| and |v+w| is at least
|v|/2; one factor then supplies g(v), and the other is integrable.
This verifies the UNIFORM upper large rate in KCS3, including every
far receiver. The annulus r<|w|<2r supplies its lower bound.

The retained small generator is the principal-value small receiving
integral. On symmetric annuli the term w q cancels by original
increment evenness. The remaining ratio difference has size C|w|
for |w|<=r, so its drift is exactly

    b_r=int_(|w|<=r) w q(g'/g-1)nu_d,
    |b_r|<=C r^(2-sigma).

No symmetry of the transformed row Q is asserted. Omitting this
cancellation and assigning a generic O(1) drift would be invalid in
some orders; the frozen proof uses the correct drift.

At the stated smooth stage the conservative small generator, killed
at its state-dependent large rate, is the exact no-large-mark
semigroup. With the positive receiving kernel J_r, the decomposition
L_full=(L_small-Lambda_r)+J_r yields KCS7 by Duhamel. The actual
parent at the final large mark is mu_s, and the whole killing factor
remains inside the subsequent semigroup.

## 3. Uniform small-segment estimates and output weights

Over a<=c_t r^sigma, the scaled drift is at most C c_t r and the
scaled compensated quadratic variation is at most C c_t. The
martingale maximal inequality therefore gives the probability bound
C c_t/delta^2 once c_t is small relative to the fixed delta.

After scaling by r, jumps are bounded by one. For a fixed coordinate
and exponential parameter theta, the exponential compensator is
bounded by C_theta a r^(-sigma)<=C_theta c_t. Applying the exponential
maximal inequality with a larger parameter than the desired moment
and then integrating its tail gives all finite polynomial moments
of the scaled supremum. The estimates are uniform in initial
position, initial velocity and the selected smooth row.

The spatial displacement error is bounded by a times the velocity
supremum. Hence its scale relative to the observation is controlled
by a r/epsilon<=c_t. The Student Peetre inequality and the preceding
moments prove KCS11 with no restriction on the output y. On the
good event the kernel has a uniform lower ratio, and the retained
killing factor lies between exp(-C c_t) and one.

These are unconditional estimates for a small segment from each
initial state. Their later use at the random actual prefix state is
legitimate by the Markov property and uniform constants; it is not
a claim that future coefficients are independent of that state.

## 4. Full receiver affine variance, including the exterior hole

For the baseline receiving weight rho, KCS uses

    B_u=B_(r/4)(u+(r/2)(u-v)/|u-v|).

If |u-v|>r, every point u' in this ball satisfies
|u'-v|>=|u-v|+r/4>r and |u'-u|<=3r/4. The receiving jump distances
are comparable, the ground ratios are comparable, and the Student
likelihood ratio is bounded because a r/epsilon<=1. The possibly
irregular multiplier contributes only its lambda/Lambda ratio.
Thus rho(u')>=c rho(u) on the ENTIRE ball.

For any affine scalar L(u)=xi dot u-b_0, integration over that ball
is at least c r^(d+2)|xi|^2. In the reversed integration order,
possible original u lie within B_(3r/4)(u'), a set of volume C r^d.
Using the weight comparison proves KCS13.

This argument is valid for every b_0 and retains the full receiving
tail. It neither replaces the exterior domain by a full ball nor
requires a globally injective receiver translation. Nonnegative
Fubini applies even if an intermediate affine-square integral is
infinite.

## 5. Suffix transfer and the required order of choices

For a good suffix, the elementary inequality

    (xi dot V_end-b_0)^2
       >=(1/2)(xi dot u-b_0)^2-delta^2 r^2|xi|^2

is correct. Since the weighted kernel/killing factor is bounded
below on that event and its probability is at least one half,
one obtains the displayed positive baseline loss minus a
C delta^2 r^2 baseline-mass error. If the algebraic lower bound
is negative at a particular u, nonnegativity of the true square
still justifies the integrated lower bound.

The exterior-ball constant c_0 is uniform for c_t<=1. Therefore
one first fixes delta small relative to c_0, then fixes c_t small
enough for the good-event probability and drift bound. The upper
terminal output bound n<=C n_0 pays normalization. This proves
KCS15 uniformly for every parent, remaining age and affine constant.

The mean of an individual component is never substituted for the
mean of the whole actual law. The inequality holds for ALL affine
constants, so arbitrary positive mixing of the last-jump components
preserves it without a conditional-law identification problem.

## 6. Exact coverage of the no-large remainder

The no-large output from a fixed parent (x,v) at t-h is bounded
above by C k_epsilon(y-x-hv). The comparison component is the exact
positive term

    int_(middle third)
       S_r(t-h,s) J_(r,2r)(s) S_r(s,t)ds.

It has one annular large mark and no other >r mark. The positivity
of Duhamel shows that it is a submeasure of the complete last-large
term in KCS7.

On good prefix and suffix segments, the displacement from x+hv is
bounded by C h r. The large, possibly unbounded initial velocity
cancels algebraically in KCS16. Both killing factors are retained.
The annular rate is bounded below at EVERY prefix state, and the
suffix good probability is uniform at EVERY receiver. Integrating
over the middle-third time interval yields
c h r^(-sigma)k_epsilon(y-x-hv).

Since h r^(-sigma)=c_t is a fixed positive structural number, this
component covers the no-large output pointwise, with a constant
allowed to depend on c_t. Integration uses the SAME mu_(t-h) parent
on both sides. It does not compare unrelated initial populations
or discard a rare-output normalization factor.

Consequently the full last-large output has a uniformly positive
fraction of the full output at every y. This is the indispensable
step converting component variance into the ordinary covariance
floor; KCS18 supplies it correctly.

## 7. Covariance, inverse pressure and spatial consequence

Integrating KCS15 over the exact last-jump parents, using KCS18,
then minimizing over the common affine constant proves

    Sigma_epsilon(t,y)>=c epsilon^(2/(1+sigma))Id.

This is a pointwise output floor for the actual ordinary posterior,
uniform across the selected smooth rows. Integrating its matrix
inverse gives KCS19 with no covariance ridge.

The positive determinant budget NPB is applied to the UNRIDGED
spatially convolved actual moment matrix. Its full force and physical
endpoint terms are retained. The covariance floor implies

    (det Sigma_epsilon)^(1/d)
                         >=c epsilon^(2/(1+sigma)),

hence KCS20 with q_*=1+1/d. A positive kernel comparison for a
spatial epsilon-ball and Holder in physical time and space yields

    [d(q_*-1)-2/(1+sigma)]/q_*
       =d(sigma-1)/[(d+1)(sigma+1)],

which verifies KCS21 exactly. It is positive only for sigma>1.
The covariance estimate itself has the wider stated sigma range.

This is a time-retaining SPATIAL occupation bound. It is not a
pointwise-in-time density, a phase-density estimate, a common
transition submeasure, or a completed two-color communication proof.
The note keeps those limitations explicit. Passing its uniform
smooth-stage estimates to a separate limiting law would require
the corresponding already-established moment/weak-limit
identification; this audit does not add an all-rough-row existence
or uniqueness theorem.

## 8. Verdict and remaining gate

No material algebraic, conditioning, full-tail, normalization, or
scale-order gap was found in the frozen proof. The covariance floor
and its stated consequences are accepted at the exact scope above.

The source/communication gate remains open. In particular, a
positive time-integrated spatial concentration power and a covariance
floor that vanishes with the observation width do not imply
unsmoothed absolute continuity or overlap of two native populations.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
