# Original classical failure sequences preserve convex row budgets in martingale realization

Date: 2026-10-28. Author: `/root/entropy_approximation/square_dini_audit`.
Status: new proof-interface candidate; fresh independent audit requested.
This avoids any new Bellman/Jensen or unrestricted TVA realization.
It constructs the actual law from the ORIGINAL normalized classical
failure sequence, and only then passes to its sharp continuous limit.

## OCM1. Precise input and conclusion

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, T>0 and B<infinity. Let

    nu(dw)=|w|^(-d-sigma)dw,
    dm(w)=(1 wedge |w|^2)nu(dw),
    dmu_c(w)=|w|^(-d)dw.

Choose `0<4alpha<beta<min(1,sigma)`. Fix this alpha throughout the
entire sequence construction below. Let u_j be the ORIGINAL normalized
classical functions in a same-time STF failure blowup, with actual
even multipliers k_j and sources h_j. Assume their original row budgets,
before or after normalization, satisfy

    lambda<=k_j(z,w)<=Lambda,
    a_j(z) in [lambda,Lambda] is a measurable scalar reference,
    sup_(rho>0) int_(rho<|w|<exp(L_j)rho)
                         |k_j(z,w)-a_j(z)|^2 dmu_c(w)<=B,
    L_j -> infinity.                                      (OCM1.1)

The row bound may hold at every base or almost every base. In the latter
case the base representatives are repaired as described below. The scalar
reference may depend arbitrarily on time, position and velocity and may
vary with j. It is retained as a control coordinate, not used as a
state-dependent small-jump noise in the approximating construction.

The fixed-alpha STF limit u is continuous and ancient, has its exact sharp
same-time modulus and normalized two-anchor gap, and has the usual growth
of order alpha. Let (Z_0,I), I in {0,1}, be ANY prescribed joint initial
law with `E|Z_0|^beta<infinity`. There exists a conservative actual kinetic
law retaining that initial joint law such that

    dX=-V dt,
    K_t(dw)=bar k_t(w)nu(dw),
    lambda<=bar k_t<=Lambda,   bar k_t(w)=bar k_t(-w),
    A_t in [lambda,Lambda] is predictable,
    int_(w!=0)|bar k_t(w)-A_t|^2 dmu_c(w)<=B             (OCM1.2)

for almost every time and path. Its symmetric-truncation velocity drift
is zero, it has no continuous velocity martingale, and its multiplier is
predictable. The EXACT limit field satisfies

    M_t=u(-t,X_t,V_t)

as a true square-integrable martingale in the filtration retaining I.
No sharp modulus for an approximating function is asserted or needed.
Reflection of x changes the transport to X'=V without changing any
increment budget.

If additionally `E|u(0,Z_0)-I|<=D alpha`, then the original martingale
energy, clipped source, and label-deficit conclusions of MRP hold:

    E[M_T^2-M_0^2]<=C alpha,
    E int_0^T int |delta_w u(-t,Z_t)|^2 K_t(dw)dt<=C alpha,
    b(t,z)=clip_[0,1]u(-t,z),
    b(t,Z_t)=b(0,Z_0)+N_t+B_t,
    E TV(B)<=C alpha,
    E int_0^T Gamma_K b(t,Z_t)dt<=C alpha,
    sup_(t<=T)E|b(t,Z_t)-I|<=C alpha.                    (OCM1.3)

Here N is square-integrable and B is continuous predictable finite
variation. Constants are uniform for `alpha<=alpha_0` with
`4alpha_0<beta`, fixed initial beta-moment and D, and fixed structural
parameters and T. They do not depend on L_j, cutoff proposal rates,
individual Hessians, or the original oscillation normalizations.

Thus, after completing this construction separately for EACH fixed small
alpha, an outer alpha->0 LSP passage can start from actual laws with ONE
uniform GLOBAL row budget B. This statement does not interchange that
outer passage with STF's fixed-alpha Arzela compactness.

## OCM2. Exact inherited STF data used here

Read in full: STF `same_time_sharp_failure_profiles_20261027a.md`,
`13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`; NLB
`near_local_weighted_holder_blowup_20261026b.md`,
`2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879`; STE
`sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
`a1de247bcedcfc1a67087f94cacc7252ab3a76b2`; and MRP
`sharp_profile_relaxed_martingale_realization_20261027a.md`, canonical
`24bf43568433987c8b6f000bae1ca60d227d8b25`.

Only the following explicit prelimit information is required from STF.
On a growing backward kinetic box of radius H_j->infinity, the u_j are
classical, satisfy their ORIGINAL equations

    T u_j=L_(k_j)u_j+h_j,      ||h_j||infinity<=epsilon_j->0,

and converge locally uniformly to u. The equation may hold only almost
everywhere after the legitimate essential-bound clipping of exterior data.
For each fixed [-T,0], uniformly in j on the expanding receiving region,

    |u_j(t,x,v)|<=C_T[1+(|v|+|x|^(1/(1+sigma)))^alpha].   (OCM2.1)

This follows from STF3's same-time bound and STF4's bounded central time
level. On the whole receiving-velocity strip one only has the larger
bound M_j from the original oscillation normalization, but STF proves

    e_j:=C M_j H_j^(-sigma)->0.                          (OCM2.2)

All fixed compact centers have this same vanishing remote-tail bound.
Changing H_j by a fixed structural factor has no effect. These estimates
use no target regularity theorem. For fixed alpha they give the sharp
continuous u by STF's actual classical failure blowup.

The kinetic coordinate dilation sends w to r_j w and leaves dmu_c
invariant. It therefore sends each window in (OCM1.1) to another window
of the SAME length L_j. Galilean base translations and amplitude
normalization leave the row bound unchanged. The class assumption must
be carried on these original normalized coefficients; it would not be
legitimate to apply an unrestricted selector to u afterward.

## OCM3. Compact phase cutoffs with a vanishing original-coefficient source

Put p=1+sigma. Choose R_j->infinity sufficiently slowly that
`R_j/H_j->0`, the phase region
`[-T,0] x B_(3R_j^p) x B_(3R_j)` lies in the classical region, and
u_j converges uniformly to u there with error at most 1/j. Such a diagonal
choice exists by local uniform convergence and the expanding domains.
It may be slowed further at any later finite stage.

Choose smooth cutoffs chi_j^x,chi_j^v, equal to one on
`B_(2R_j^p)` and `B_(2R_j)`, respectively, supported in the corresponding
balls of radius `3R_j^p,3R_j`. Define on [-T,0]

    g_j(t,x,v)=chi_j^x(x)chi_j^v(v)u_j(t,x,v),

and set it to zero outside that support. The support lies strictly inside
the classical region, so this is a globally bounded C1_(t,x)/C2_v test
on the time strip, with continuous compact phase jets. Its bound is
`||g_j||infinity<=C_T(1+R_j)^alpha`; its individual derivative bounds
may be arbitrarily large and need not be uniform in j.

At a base with `|x|<R_j^p, |v|<R_j`, the cutoff is locally one, so
`Tg_j=Tu_j` and `g_j=u_j`. Changed velocity receivers have `|w|>=R_j`.
Up to the original expanding radius H_j, (OCM2.1) bounds the absolute
receiver difference by `C_T |w|^alpha`. The extra term R_j^alpha from
the bounded cutoff is no larger on this range. Beyond a fixed multiple
of H_j the original whole-velocity bound is paid by (OCM2.2); g_j is
already zero there. Hence, uniformly on this comparison region,

    |L_(k_j)g_j-L_(k_j)u_j|
           <=C_T R_j^(alpha-sigma)+e_j ->0.              (OCM3.1)

The x cutoff introduces no collision change at these bases, and its
transport derivatives vanish there. This calculation uses the ORIGINAL
coefficient and the actual receiving values, including the remote strip.
It is not a passage from weak coefficient convergence to a classical PDE.

## OCM4. Representative repair, small-jump replacement, and exact laws

At good original bases retain the pair (a_j,k_j). Outside the growing
equation region, and on any exceptional base set where the row bounds
fail, set BOTH a_j and k_j equal to lambda. The good set can be taken
Borel and full measure: testing window
integrals at a countable dense set of log radii suffices, since the
integral over a moving finite log window is continuous in its location
for a bounded integrand. Kernel bound/evenness exceptions on increment-null
sections can be repaired without changing any generator at a good base.
This is the standard Fubini representative repair; on bad bases the
constant extension makes all row constraints automatic. The original
equation remains valid almost everywhere in the comparison region.
If the premise is expressed as existence of a scalar on each row,
measurability can also be recovered: each rational-window quadratic
sublevel is a closed interval in [lambda,Lambda] with measurable
endpoints, and the nonempty intersection of those countably many
intervals has measurable endpoints. Choose its midpoint.

For each delta>0 replace ONLY the very small jumps by the FIXED constant
lambda, regardless of the state-dependent scalar reference:

    k_(j,delta)(t,z,w)=lambda,           |w|<delta,
                      k_j(t,z,w),     |w|>=delta.        (OCM4.1)

This preserves the exact ellipticity and evenness and supplies an explicit
additive small-jump process. It need NOT preserve the prelimit window
budget relative to a_j(z). That preservation is not used: for each fixed
compact increment annulus, the cutoff is eventually smaller than its
inner radius. OCM7 passes the original constraints on that annulus before
exhausting all increments in the limit. Since g_j is one fixed classical test,

    |(L_(k_(j,delta))-L_(k_j))g_j|
       <=C Lambda ||D_v^2g_j||infinity delta^(2-sigma).   (OCM4.2)

Choose `delta_j<=1/j` so that this quantity is at most 1/j. There is no
need for a uniform Hessian bound across the failure sequence.

Construct an actual whole-space law with backward transport X'=-V and
the elapsed-time coefficient `k_(j,delta_j)(-t,z,w)` as follows. Use an
independent additive symmetric Levy velocity process with density
`lambda 1_(|w|<delta_j)nu(dw)`. Superimpose independent proposals of marks
`|w|>=delta_j` at deterministic intensity `Lambda nu(dw)dt`; at each
proposal accept using the actual coefficient divided by Lambda and an
independent uniform random variable. The proposal count on a bounded
time interval is finite, so this is a literal measurable recursion.
The full compensator is exactly the desired cutoff coefficient. Evenness
annuls the finite compensating first moment of the retained proposal
marks below size one; thus the symmetric-truncation drift is zero.
The process is conservative, has no continuous velocity covariance,
and retains the prescribed initial joint law and tag in its filtration.

## OCM5. Why these finite-proposal laws pay every joint PDE null set

For each fixed j and delta_j, the additive small-jump kinetic transition
over EVERY positive duration h has a smooth phase density. Here is a
direct verification sufficient for this use. Its velocity exponent obeys

    psi_delta(eta)>=c lambda |eta|^sigma-C Lambda delta^(-sigma),

because the omitted large-mark stable exponent is bounded by its finite
rate. The modulus of the joint kinetic characteristic function is at most

    exp(C h delta^(-sigma))
       exp[-c lambda int_0^h |eta+s xi|^sigma ds],

with the sign of s xi immaterial for backward transport. For fixed h>0,
the integral in the exponent is bounded below by a positive h-dependent
multiple of `(|xi|^2+|eta|^2)^(sigma/2)`. This follows by homogeneity and
the positive minimum on the unit sphere; an affine function eta+s xi
cannot vanish almost everywhere unless both vectors are zero. Thus the
characteristic function and all its polynomial multiples are integrable.
Fourier inversion gives a smooth phase density. No uniform density bound
as delta or h tends to zero is asserted.

At any fixed t>0, condition on the finite proposal clocks up to t, their
marks/uniforms, and the state at the last proposal. There is a strictly
positive final time interval with no further proposal, almost surely.
On that interval only the additive small-jump noise acts, independently
of the preceding history. Conditioning on the proposal clocks does not
condition that future additive noise. The phase distribution is therefore
a mixture of translates of the preceding positive-duration densities.
The same conclusion holds with either initial tag retained and with an
arbitrary initial phase law. In the no-proposal case use the whole interval.

Consequently every conservative fixed-j law has a phase density at every
deterministic t>0. Fubini implies zero occupation of EVERY joint
Lebesgue-null time/phase set. Stopped occupation is dominated by conservative
occupation, so the same is true before any exit. This pays both the
essential-source exceptional set and all base-representative repairs.
The initial time is immaterial to these dt integrals. This is the exact
null-set interface; weak convergence or an unproved uniform entropy bound
is not being substituted for it.

## OCM6. Stopped test martingales and uniform integrability

Let tau_j be first exit from `B_(R_j^p) x B_(R_j)`, including tau_j=0
for an initial point outside it. Keep the ACTUAL overshoot value of g_j.
By the jump formula, the stopped process

    Y_j(t)=g_j(-(t wedge tau_j),Z_(t wedge tau_j)^j)

minus its actual integrated drift is a true martingale. On the live
comparison region that drift has absolute value at most

    H_j=epsilon_j+C_T R_j^(alpha-sigma)+e_j+1/j ->0.      (OCM6.1)

Indeed it is `-Tu_j+L_(k_(j,delta_j))g_j`, with all exceptions paid by
OCM5. The cutoff in phase is used only in the test; the conservative
law continues with its stated coefficient after exit. The bounded test
and bounded live drift justify the stopped martingale directly for each j.

The stable upper bound gives, uniformly in j,

    E sup_(t<=T)(|X_t^j|+|V_t^j|)^beta
                         <=C_T(1+E|Z_0|^beta).           (OCM6.2)

One proof splits velocity jumps at size one: the compensated small part
has bounded quadratic-variation rate, and the large part has finite rate
and finite beta moment; beta<=1 permits the subadditive sum estimate.
Transport is bounded by the velocity supremum. Hence
`P(tau_j<=T)<=C R_j^(-beta)`.

Before exit, local uniform approximation to u bounds Y_j by
`C_T(1+sup|Z^j|)^alpha+1/j`. At exit, its global bound is
`C_T(1+R_j)^alpha`, while an actual exit point has Euclidean phase radius
at least R_j. This gives the same bound, including velocity overshoots
and initial exits. Since `4alpha<beta`, the fourth moments of Y_j are
uniformly bounded, and their squares are uniformly integrable. There is
no deletion of a large overshoot and no replacement of the exit value
by zero.

## OCM7. Relaxed controls retain the GLOBAL row budget

Use the finite measure m and compact metrizable weak-star control space

    U={k in L_infinity(m): lambda<=k<=Lambda, k even},
    C=[lambda,Lambda] x U.

Along the actual law retain the PAIR
`eta_j(dt,da,dk)=dt delta_(a_j(-t,Z_(t-)),k_(j,delta_j)(-t,Z_(t-),.))(da,dk)`.
Its time marginal is dt. Uniform stable-upper stopping-time increment
estimates give Aldous tightness, while (OCM6.2) gives compact containment.
Pass to a joint tagged path/control limit. The time
integral positions converge to the transport integral, with continuous
position paths. Uniform increment estimates exclude fixed deterministic
velocity jump times.

For each integer R>=2 put A_R={R^(-1)<|w|<R}. The map

    (a,k) -> int_(A_R)|k(w)-a|^2 dmu_c(w)                (OCM7.1)

is lower semicontinuous under scalar convergence and the weak-star
topology of U. To verify this, weak-star convergence implies weak L2
convergence on A_R: every L2(dmu_c) test is L1(dmu_c) on this finite
annulus and therefore defines an L1(m) dual functional. The L2 norm is
weakly lower semicontinuous. Equivalently use the supremum of the usual
quadratic linear-dual functionals.

For all sufficiently large j, BOTH L_j>=2log R and delta_j<R^(-1).
The window in (OCM1.1) starting at rho=R^(-1) contains A_R, and the
cutoff coefficient agrees with the original one throughout A_R.
Thus every actual paired cutoff control has (OCM7.1) at most B.
The associated constraint is closed in
`[lambda,Lambda] x U`; weak limits of the relaxed control measures
retain it. Intersect the countably many constraints over R. Thus the
limiting relaxed control is supported, almost everywhere in time/path,
on pairs (a,k) satisfying

    int_(w!=0)|k(w)-a|^2 dmu_c(w)<=B,

by monotone annulus exhaustion. Disintegrate as `dt q_t(da,dk)` and take
the predictable barycenters `A_t=int a q_t(da,dk)` and
`bar k_t=int k q_t(da,dk)`. Joint convexity of |k-a|^2 and Jensen on
each A_R, followed by the same exhaustion, prove (OCM1.2). The limiting
reference A_t may depend on the whole past; no state-only or deterministic
reference is inferred. No strong convergence of coefficients is needed.

For completeness, the martingale-problem passage uses precisely MRP4's
continuous controlled generator. For a smooth compact phase test phi,

    A^k phi=-v.grad_x phi+(1/2)int delta_w^2phi k(w)nu(dw)

is bounded and jointly continuous in phase and weak-star control.
The normalized second difference divided by `1 wedge |w|^2` is
continuous in phase in L1(m). Under a joint Skorokhod representation,
path convergence holds at almost every time; the remaining weak-control
integration is valid because its time marginal is atomless. Continuous
tests of the past, including I and past control restrictions, pass to
the limit. A countable smooth core and monotone class yield the actual
martingale problem. Predictable disintegration/barycentering is obtained
by left time averages as in MRP4.

The resulting characteristics are the stated transport, even jump
compensator and zero symmetric drift. No continuous covariance can be
created: uniformly in j the small-jump second-moment rate below epsilon
is at most `C epsilon^(2-sigma)`, tending to zero. This also verifies
directly that no Brownian term is hidden when row-budget mass escapes
to small increment scales.

## OCM8. The exact continuous profile is a martingale

For every fixed t, the probability of exit tends to zero and g_j is
uniformly close to u on the whole comparison cylinder. Joint tagged
path convergence and continuity of u therefore identify the limit of
Y_j(t) as `u(-t,Z_t)`. The same holds at pairs of fixed times with
bounded continuous tests of the full past. The uniform square
integrability in OCM6 and the vanishing drift T H_j permit passage of
these expectations. Thus M_t=u(-t,Z_t) is a martingale, in the filtration
retaining the fixed initial tag and limiting controls. Rational-time
identities extend by right continuity. Its square integrability follows
from the growth and beta moment.

This construction realizes u ITSELF. It never assumes convergence of
derivatives of u_j, preservation of a sharp modulus by a mollifier, or
class-preserving Bellman approximation. It also does not assert that M
has no continuous martingale part merely because V has none.

## OCM9. Energy, clipping, and uniform small-alpha budgets

STE's sharp two-anchor estimate gives, on each fixed finite time strip,

    dist(u(-t,z),[0,1])
       <=C_T alpha[1+log(2+|z|)](2+|z|)^alpha.

The spare beta moment, with `4alpha_0<beta`, pays the logarithm uniformly
for alpha<=alpha_0. Hence, along the realized law,

    E dist(M_t,[0,1])<=C alpha,
    E dist(M_t,[0,1])^2<=C alpha^2.

Use `r^2-r<=dist(r,[0,1])+dist(r,[0,1])^2`, the martingale identity
`E M_T=E M_0`, and
`M_0-M_0^2<=(|M_0-I|)` for a binary I. This proves
`E[M_T^2-M_0^2]<=C alpha`. At an actual jump, continuity of u gives
the literal receiving increment. Compensation of its squared jump sum
is bounded by the full L2 martingale energy, proving the original jump
energy bound even if M also has a continuous martingale part.

Now write `clip_[0,1] M=M+M^--(M-1)^+` and apply Tanaka. The predictable
increasing compensators of the two convex terms have expected total
increment at most `E dist(M_T,[0,1])`, after subtracting their nonnegative
initial terms. Their jump corrections have dt compensators because all
jumps of M come from the actual velocity jumps. Their continuous local-time
terms are also continuous. Their difference B is therefore continuous
predictable finite variation, with `E TV(B)<=C alpha`.

The martingale part N is square-integrable, not merely local: its jumps
are the clipped increments because B is continuous, and their squares
are dominated by those of M; its continuous bracket is likewise dominated
by that of M through the clipped derivative. Equivalently the Tanaka jump
corrections have absolute value at most a fixed multiple of |Delta M|,
so their compensated sums are L2. This proves the stated N and original
clipped jump-energy bounds. Finally retaining I in the martingale
filtration gives

    E[(1-2I)M_t]=E[(1-2I)M_0],

and replacing M by its clipping costs its distance to [0,1]. Therefore
`E|b(t,Z_t)-I|<=E|M_0-I|+C alpha`, uniformly in t. This proves all of
(OCM1.3) with the exact sharp modulus inherited from u.

## OCM10. Scope and use in a fixed-parameter contradiction

For each fixed alpha, the inner failure sequence must simultaneously
have diverging weighted seminorm and window lengths L_j->infinity.
STF then produces its continuous sharp profile, and OCM constructs its
actual law with global row budget B. Only after this complete inner
construction may alpha tend to zero in LSP. The constants in the color
budgets are uniform in the allowed small-alpha range; the auxiliary
cutoffs and proposal rates need not be.

If instead all original paired rows lie in one fixed closed convex
control class with a fixed window length L, the identical proof preserves
those window constraints in the actual law. Each fixed window eventually
avoids the small-jump cutoff; use a countable dense set of windows, their
closed constraints and barycenter Jensen. The stronger global conclusion
(OCM1.2) specifically uses L_j->infinity during the fixed-alpha inner
sequence. Neither version assumes that the finite-cutoff laws already
possess a finite global residual budget.

There is also a deterministic increment-reference variant. If the
original comparison is with an even a_j(w) in [lambda,Lambda], independent
of every base, retain this deterministic reference as an additional
weak-star coordinate in U. Along a subsequence a_j converges weak-star
to a deterministic a(w). The finite-annulus functional
`int_(A_R)|k-a|^2 dmu_c` is jointly weak-star lower semicontinuous by the
same weak-L2 argument. Using the SAME fixed-lambda small-jump laws and
eventual annulus agreement gives global residual budget B relative to
a(w). The first reference coordinate stays deterministic in the limit.
This variant needs no regularity of a_j in its increment variable.

This interface supplies actual predictable laws and the exact MRP/LSP
input without a new Bellman Jensen estimate. It does not by itself prove
the final communication theorem for the global-budget laws, nor a Holder
estimate for the proposed original coefficient class. Those are separate
downstream obligations. The unrestricted exact target is not resolved.
