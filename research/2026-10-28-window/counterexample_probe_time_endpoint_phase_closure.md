# Phase-envelope closure for weakly converging time-dependent intervals

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: complete auxiliary lemma; independent audit requested. The lemma
is a classical-sequence closure statement. It does not define a pointwise
viscosity operator for an arbitrary measurable time representative.
The separate temporal smoothing and two-sided approximation are owned
by `/root/reset_trace`.

## TPC1. Setup and precise output

Write T=partial_t+v.dot.grad_x and nu(dw)=|w|^(-d-sigma)dw,
0<sigma<2. Let l_n(t,w),b_n(t,w) be deterministic in phase, even in w,
and lambda<=l_n<=b_n<=Lambda. Suppose the endpoints converge weak-star
to l,b on compact subsets of time times compact increment annuli.

Let u_n be uniformly bounded by M on a time/spatial strip with all
velocities, locally classical on increasingly large phase regions,
and locally uniformly convergent to a continuous u. Assume on each
fixed compact equation region, for large n,

    M^-_(l_n(t),b_n(t)) u_n-H_n <= T u_n
                  <= M^+_(l_n(t),b_n(t))u_n+H_n,

almost everywhere, with H_n tending to H>=0. The physical extremals
have the factor 1/2 and the usual positive/negative second differences.
For the clean bounded version assume the receiving functions are
continuous and classical on each compact set needed below. The final
paragraph explains the growing-profile localization.

On any smaller compact phase cylinder, there are bounded functions
a_j,b_j, continuous in time and smooth in phase with all fixed phase
derivatives continuous in time, such that a_j,b_j tend locally
uniformly to u, their sup norms are at most M+o(1), and

    T a_j <= M^+_(l(t),b(t)) a_j + H+epsilon_j,
    T b_j >= M^-_(l(t),b(t)) b_j - H-epsilon_j,       (TPC1.1)

in distributions in time and phase, with epsilon_j tending to zero.
All fixed phase jets are bounded on the enlarged cylinder. The
construction gives no pointwise continuity of the endpoints in time.

## TPC2. Extend an essential inequality only in phase

At almost every fixed t, Fubini gives the original inequality for
almost every phase point. At that t, truncate the ORIGINAL extremal
at a large receiving radius R. Its coefficient depends on t,w but
not on phase. The truncated operator is continuous in phase by the
local classical jets and dominated convergence; T u_n is continuous
in phase as well. Thus its a.e. phase inequality extends to every
phase point, with the bounded far-tail debit C M R^(-sigma).
If the input is classical on all receiving compact sets at this fixed
n, letting R tend to infinity gives the exact inequality at every
phase point of that good time section. For expanding classical regions,
instead choose a slowly growing available radius R_n tending to infinity,
uniformly over the fixed base compact and shift ball. Retain the debit
C M R_n^(-sigma), and absorb it into H_n throughout TPC3--TPC5. The
enlarged H_n still tends to H. One must not send R to infinity at a fixed
n whose classical receiving region is only finite. This precision was
identified independently by `/root/reset_trace`.

This step is needed before taking an active envelope shift: the shift
may hit an exceptional spatial point. No extension across exceptional
times is asserted or required.

## TPC3. Phase-only group envelopes and their a.e. inequality

For q=(beta,c), use the left group translate

    q star (t,x,v) = (t,x+beta+t c,v+c).

It preserves T, preserves velocity increments, and leaves the time
section and hence both deterministic endpoints unchanged. On a bounded
time strip define the infimum and supremum convolutions

    W_n^-(t,x,v)=inf_q [u_n(t,x+beta+tc,v+c)+|q|^2/(2epsilon)],
    W_n^+(t,x,v)=sup_q [u_n(t,x+beta+tc,v+c)-|q|^2/(2epsilon)].

Restrict q to a fixed small compact shift ball. For epsilon small
relative to M and that ball, every optimizer lies strictly inside it;
work on a smaller spatial strip so all candidate shifts are admitted.
The same shift set is used on the entire velocity fiber.

The standard endpoint comparison is especially simple here: for fixed
t and receiving phase y, the penalty involves

    q=(y_x-x-t(y_v-v), y_v-v).

Its phase gradient and Hessian are uniformly bounded on the shift
ball and bounded time strip. Consequently W_n^- is uniformly phase
Lipschitz and semiconcave, and W_n^+ is uniformly phase Lipschitz and
semiconvex, with constants depending on epsilon,M and the time strip
but not n or absolute velocity. Each W_n is locally Lipschitz in time
for each fixed n, since the original classical jets are bounded on
the compact sets reached by its candidate shifts. Uniform time
Lipschitz constants are NOT assumed.

At an attained minimizing q and an a.e. differentiability point,
the elementary envelope derivative identity gives

    T W_n^-(t,x,v) = T u_n(t,x+beta+tc,v+c).

Indeed the time derivative of the translate contributes c.dot.grad_x,
which combines with v.dot.grad_x into the original transport at v+c.
The penalty is constant when q is held fixed. Also, using this SAME
candidate at both velocity receivers,

    delta_w W_n^- <= delta_w u_n(t,x+beta+tc,v+c)

for every w. Monotonicity of the scalar extremal integrand therefore
gives T W_n^->=M^-_(l_n,b_n)W_n^--H_n wherever its full integral exists.
For the supremum envelope both orders reverse, giving the upper
inequality. This direct active-shift proof uses the original classical
sequence; it does not need a full time-space Alexandrov theorem for
a merely phase-semiconcave limit.

## TPC4. Local operator integrability and phase-only Jensen smoothing

A phase-semiconcave Lipschitz function has locally finite Hessian
measure in phase. On nested compact phase sets K inside K', the
second-difference formula for that measure gives, for small w,

    int_K |delta_w W_n^-(t,z)| dz <= C_(K',epsilon)|w|^2,

uniformly in t,n. The same estimate applies to -W_n^+. One can first
prove it for phase mollifications, using the uniform total variation
bound of the velocity Hessian on K', and then pass to the limit.
Integration against nu is finite because sigma<2. The large increment
part is paid by 4M. Thus the full operator is locally L1 in time and
phase, uniformly at fixed epsilon, and the a.e. inequalities in TPC3
are legitimate distribution inequalities.

Mollify ONLY in phase with a nonnegative compactly supported rho_delta.
Write U_n^-=W_n^-*_(x,v)rho_delta, and similarly U_n^+.
The transport commutator is

    T U_n-(T W_n)*rho_delta
      =int eta_v.dot.grad_x W_n(t,z-eta)rho_delta(eta)deta,

bounded by C L_epsilon delta. For fixed t,w the exact concave Jensen
defect is

    (b_n-l_n)(t,w) [E(delta_w W_n^-)^+
                                      -(E delta_w W_n^-)^+].

As in JSR it is bounded by

    C min(C_epsilon |w|^2, L_epsilon delta).

Its integral is at most C C_epsilon^(sigma/2)
(L_epsilon delta)^(1-sigma/2), uniformly in t,n and in the endpoint
functions. The corresponding semiconvex upper-envelope estimate has
the opposite sign. Consequently

    T U_n^- >= M^-_(l_n,b_n) U_n^- -H_n-r(epsilon,delta),
    T U_n^+ <= M^+_(l_n,b_n) U_n^+ +H_n+r(epsilon,delta),

distributionally, where r(epsilon,delta) tends to zero as delta tends
to zero at each fixed epsilon. No temporal convolution has occurred.

## TPC5. Weak-star passage in time and increments

At fixed epsilon, the envelopes converge locally uniformly to the
corresponding envelopes of u: their optimizing shifts lie in one
compact set. At fixed delta the phase mollifications and all their
phase derivatives converge locally uniformly. Let U^-,U^+ denote
these limits. Test the distribution inequalities against a smooth
compactly supported nonnegative function of time and phase.

Split the increment integral into |w|<r, r<=|w|<=R and |w|>R.
The first part is uniformly bounded by the fixed phase C2 norm times
r^(2-sigma); the last by C M R^(-sigma). On the middle annulus,
second differences converge uniformly on the compact test support.
After replacing their positive and negative parts by the limiting
ones, integrate the phase variable against the test. The remaining
coefficient pairings are against FIXED L1 functions of (t,w), so they
converge by the assumed weak-star endpoint convergence. T U_n passes
to T U distributionally by local uniform convergence. Send n to
infinity, then r to zero and R to infinity.

The result is (TPC1.1) at fixed epsilon,delta with error
r(epsilon,delta). Choose delta after epsilon to make that error small,
then let epsilon tend to zero. Equicontinuity of u on compact sets
pays the envelope approximation. Smooth phase convolution also gives
continuity in t of every fixed phase jet, since the receiving values
of u are continuous.

One may additionally obtain a local BV-in-time L1-in-phase bound:
the one-sided inequality, local L1 operator bound and bounded phase
transport gradient control one sign of partial_t W_n; bounded endpoint
values control its other sign after integration over a time interval.
This useful refinement was pointed out by `/root/reset_trace`; the
weak-star passage above already follows directly in distributions.

## TPC6. Growing sharp profiles and scope

For the STF sharp sequence, first fix a large receiving radius R and
smoothly clip only remote velocities, on a smaller spatial strip. The
clipped functions are uniformly bounded by C R^alpha, are classical on
every compact receiving set for large n, and have additional source
C R^(alpha-sigma)+o_n(1). The original far exterior contribution is
the separately controlled vanishing STF tail. Apply the bounded lemma
at that fixed R, and only afterward let R increase. Since alpha<sigma,
the debit vanishes. Spatial patching away from the smaller strip does
not change the velocity operator there.

TPC supplies phase-smooth distributional one-sided barriers under
weak-star convergence in (t,w). Passing directly to pointwise patched
viscosity inequalities at a fixed time would be invalid with merely
measurable endpoints. A complete time-dependent Holder extension still
requires the separate temporal regularization, exact interval-preserving
classical construction, and its uniform reference estimate.
