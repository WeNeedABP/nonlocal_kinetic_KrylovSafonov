# Independent audit of WTO26: a time-oscillating cell and the weighted transport gate

Date: 2026-11-17 UTC. Auditor: `/root/native_information`.
Frozen target: `notes/challenge_time_oscillating_cell_and_weighted_transport_fidelity.md`,
WTO26 version 1, Git blob **b64d972b2497c5c97e9c12eac563623037a5600e**.

**Verdict: NO_GAP_FOUND at the written actual-law, one-color scope.**
The sufficient weighted supremum condition in SLT is not implied by
these one-color source, future-reward and ordinary/count-weighted work
budgets. The construction does not violate the separated-level estimate:
its fixed separated-level crossing cost is eventually identically zero.
It supplies no two-color coarse face and no counterexample to the target.

I read the complete frozen draft and reconstructed the load-bearing
steps against the precise NSL and LRE geometry, the already audited NSM
actual time-average baseline, and the exact natural count identities.
In particular I reopened NSL14--23, rather than inferring a relative
perturbation margin from a global absolute estimate.

## 1. Fixed scales and terminal quadratic mass

The fixed quantities satisfy

    ell_k = r rho^k,
    A_N = c^N ell_N^2 = r^2 (c rho^2)^N,
    D_N = c^N ell_N = r (c rho)^N,
    c rho > 1,       c rho^2 < 1.

Thus the bump amplitude decreases while its time derivative can grow.
The factor c rho may be very large, but it is fixed before N. No
estimate below quietly treats it as a modest universal constant.

The exact finite template is quadratic on a neighborhood of each closed
child cube. Repetition therefore makes the Hessian of h_N equal to
((−c)^N−1)M on a neighborhood of every terminal cube. The relative
width of this neighborhood is uniform after the ONE template is fixed.
The effective natural quadratic coefficient adds the bounded baseline
Hessian and the ground-gradient times the prefix gradient. The latter
is at most C r c^N rho^(N−1)/c, hence is a small fixed fraction of c^N
after the inherited choice of r. Consequently the terminal natural
increment has two opposite cones at radii comparable to ell_N. Their
absolute masses are at least c c^N ell_N = c D_N, since sigma=1.
The fixed coarse sign sets add the constant lower mass. This proves
the new terminal version WTO9.

For an earlier last open active generation k<N, NSL18--19 give
c(1+c^k ell_k) once the saddle is dominant. There are only finitely
many smaller k; the persistent coarse signs give the same displayed
bound after reducing its constant. At child boundaries the preceding
open generation is used, exactly as in the finite-template collar
argument. This establishes WTO8 with no lower Hessian assumption at
an arbitrary transition point.

## 2. Complete receiving tails of the new bump

On the fixed root compact, both g and 1/g are bounded. The exact identity

    D_B(v,w) = g(v)^(-1)
       [delta_w^2(g B)(v) − B(v) delta_w^2 g(v)]

is useful because the two first-order ground terms have not been
discarded. The first term is bounded by the minimum of
C epsilon c^N |w|^2 and C epsilon A_N. Splitting the radial integral
at ell_N gives C epsilon c^N ell_N = C epsilon D_N. The ground
potential term costs at most C epsilon A_N. This proves WTO12 on
the whole compact, including terminal cubes other than the selected
one; WTO9 pays this bound there.

If the sender has last active generation k<N, it lies outside every
open generation-(k+1) cube. The selected bump is supported a fixed
relative distance inside its generation-N cube. All intermediate
ancestors have the fixed template collars. Its distance from the sender
is therefore at least c_0 ell_(k+1), also at child boundaries and on
other branches. The sender bump value is zero. Applying the full
natural receiving-rate estimate above that radius gives

    int |D_B| nu <= C epsilon A_N / ell_(k+1).

I recomputed the ratio to the earlier local mass:

    [A_N / ell_(k+1)] / [c^k ell_k]
       = c^(N−k) rho^(2(N−k)−1)
       = (c rho) (c rho^2)^(N−k−1)
       <= c rho.

This proves the claimed relative estimate, with one epsilon allowed to
depend on the frozen template. It is crucial to sum amplitudes across
the distant descendants, not their Hessian norms.

Outside the root the bump is separated by c r. The full natural rate
above c r is uniformly O(r^(−1)), including unbounded sender velocities.
It yields C epsilon A_N/r <= C epsilon r. The fixed baseline mass
then pays this term. The receiving factor g(v+w)/g(v) has remained in
this estimate throughout; no symmetric-endpoint assertion is used.

The transport derivative is supported only where the selected bump
is nonzero, hence in its terminal cube. All those velocities lie in
one fixed compact. The spatial/time cutoff derivative costs
C epsilon A_N, and the oscillatory derivative costs epsilon A_N/ell_N
= epsilon D_N. WTO9 pays both. This proves the complete WTO11.

## 3. Margin stability and exact full-row realization

Write S and A for the old absolute and signed paired masses. If the
two errors in WTO11 are at most e S in total, the new numerator has
absolute value at most (1−omega+e)S and the new denominator mass is at
least (1−e)S. Taking e sufficiently small relative to omega gives

    |A_tilde + 2 T P_tilde/a_ref|
           <= (1−omega/2) S_tilde,
    S_tilde >= s_*/2.

This is a relative margin statement valid for every velocity, not
an absolute perturbation argument applied where the old mass is small.

The complete-tail function H_g has a uniformly integrable natural
majorant. The scalar inequality
|z|−z tanh(z/(beta H_g)) <= C beta H_g therefore supplies one beta>0,
independent of N, with B_tilde >= (1−omega/4)S_tilde. The selector ratio
has absolute value at most
(1−omega/2)/(1−omega/4) < 1. The resulting original-even row has one
fixed positive lower bound and one fixed finite upper bound. Direct
substitution gives

    L_q^g P_tilde
       = a_ref (A_tilde − C_tilde B_tilde)/2
       = −T P_tilde.

In the temporal gluing region both perturbations vanish with their
derivatives. The baseline row and selected row give the same required
generator value on U_0, so convex interpolation is exact there.
The time frequency grows with N but is finite at each stage. The
paired increment divided by H_g and its needed phase/scaled small-mark
derivatives have finite bounds at that stage. Differentiation of the
full selector integrals uses the integrable H_g majorant, and the
positive denominator stays uniformly separated from zero. Thus the
inherited smooth-stage process construction applies to each row.

The new bump disappears strictly before the reward interval. The
global equation, with the same later forcing −a(t)phi(x) and zero
terminal data, is therefore exact. Bounded Dynkin identifies it with
the actual signed time-average expectation under the new row. Adding
the constant remaining reward mass and scaling by a_N yields WTO19
and the SAME fixed spatial reward psi in WTO2--3. In particular,
before the reward interval both U_N and its eta average lie between
a_N/4 and 3a_N/4.

## 4. Same-parent lower bound and the weighted divergence

At the chosen cell center, on J' times the inner spatial ball, the
cutoff is constant and

    T B_N = epsilon D_N cos(t/ell_N).

The old transport derivative is uniformly bounded. At times for which
the absolute cosine is at least 1/2, the supremum of |T U_N| is
therefore at least c a_N D_N for all large N. The set of such times
has uniformly positive Lebesgue measure in J'. Counting full periods
and discarding at most two endpoint pieces proves this without any
averaging assumption on the actual law.

The compact-path IFC event applies to the new original rows at their
common bounds. Its initial velocities are drawn from a fixed compact
subset of the actual eta birth law. The same compact event has a
uniform lower ground-transform density because the endpoint ground
ratios are bounded there and |L_q g/g| is uniformly bounded. It gives
the lower probability in WTO22 at EVERY t in J'. Integrating the
good-time set consequently gives W_N >= c a_N^2 D_N under the same
actual parent law. No spatial density or product replacement of the
parent is needed. The global transport upper bound gives
W_N <= C(a_N+a_N^2 D_N).

## 5. Full future martingale and genuine reset counts

After reward accumulation starts the martingale is M=R_accum+U_N,
not U_N alone. It lies in [0,a_N] and has physical jumps Delta U_N.
Its square identity gives ordinary work at most a_N^2.

For the genuine constant-rate product reset count C, the product
formula for C M^2 has reset contribution equal to the POST-reset square
[R_accum+U_N(t,X_t,v_new)]^2. This is the last, nonnegative term in
WTO's displayed count identity. Its other term is C_(t−) Gamma U_N,
so EC_T=a_*T supplies the claimed count-weighted O(a_N^2) bound. The
terminal-count variant follows from the conditional expected future
count a_*(T−t); independence of future counts and future work is not
asserted. Every ordinary, receiving and counted one-bit error is
O(a_N) because the actual remaining payoff is bounded by a_N.

For p<1/2, a_N^2 D_N diverges while a_N and a_N^2 vanish. For p=1/2
the weighted source quantity stays bounded below. Every fixed interval
of levels 0<a<b<1 lies above the entire pre-reward range once N is
large, so its crossing indicator is zero for ALL marks and receivers.

## 6. Scope and provenance

This audit does not identify the one-color calibration with the native
two-color construction. It checks a failure of a proposed implication
to a sufficient diagnostic, not a failure of SLT itself. In particular
it cannot be cited as a separated-level crossing counterexample or as
a fixed-tuple failure of all positive Holder exponents.

The oscillating-cell proposal and amplitude schedule were communicated
by the parent to the author. I did not develop that construction. I
previously audited the NSL/NSM baseline and participated in SLT's
adaptive-radius estimate; that related prior involvement is disclosed.
The new relative-tail ratio, fixed-margin selector and actual-parent
weighted divergence were reconstructed here from the frozen draft.

An additional observation, not required for the verdict: the supremum
is genuinely the costly part in this example. The new |T U_N| is large
only on a velocity cube of volume O(ell_N^3). Its eta-integrated absolute
transport cost is at most C a_N[1+D_N ell_N^3], and
D_N ell_N^3 = r^4(c rho^4)^N tends to zero. This does NOT prove any
receiver-localized crossing theorem; it only identifies why replacing
the supremum by an exact receiver-weighted quantity would be a distinct
mathematical question.
