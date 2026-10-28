# Realizing a sharp limit through its original classical coefficients

Date: 2026-10-28. Author: `/root/row_budget`.
Status: written auxiliary candidate; separate reconstruction requested.
This bypasses constrained viscosity approximation by retaining the actual
classical sequence used to construct the sharp profile. It uses no generic
extension of JSR's pointwise Jensen estimate to coupled control constraints.

## ROR1. Input sequence and conclusion

Fix a small alpha with 0<4alpha<beta<min(1,sigma), and a finite time
horizon T. Let u be the ancient sharp profile obtained by STF from a
sequence of normalized original CLASSICAL equations u_n, with actual
rescaled coefficients k_n(t,z,w) and sources h_n. Retain this sequence,
not only its viscosity limit. The precise STF properties needed are:

1. u_n->u locally uniformly on the ancient strip; on growing phase boxes
   their same-time alpha modulus is bounded by a fixed C.
2. Their normalized equation regions exhaust the strip and whole phase
   space; their source bounds tend to zero on every fixed box.
3. At the original expanding velocity radius R_n^orig, their whole-strip
   bounds are at most C/A_n and

       e_n=C A_n^(-1)(R_n^orig)^(-sigma) -> 0.

   On intermediate receiving velocities their values are bounded by
   C_T+C(|v|+|x|^(1/(1+sigma)))^alpha on every fixed time buffer.

These are exactly STF3--STF5. The last intermediate bound uses its
same-time estimate and the locally bounded anchors u_n(t,0,0).

In addition suppose there are deterministic even baselines a_n(w) in
[lambda,Lambda], one FIXED L>0, and B<infinity such that

    sup_(r>0) integral_(r<|w|<exp(L)r)
                   |k_n(t,z,w)-a_n(w)|^2 dmu_log <= B. (ROR1.1)

The row condition is required at almost every equation base; coefficients
may be repaired on the exceptional base set, as described below.

For any prescribed compactly supported initial phase/tag law (Z0,I),
there exists an actual conservative kinetic law with X'=-V and the
same initial law under which

    M_t=u(-t,X_t,V_t)

is a true square-integrable martingale. Its predictable even control k_t
is between lambda and Lambda and satisfies ROR1.1 with one deterministic
weak-star subsequential limit baseline a(w), at dt times P-a.e. base.

All of MRP's sharp near-binary and clipped-color conclusions follow
when the prescribed initial law has E|u(0,Z0)-I|<=C alpha: the full
color bracket, clipped BV source, and mean deficit are O(alpha), uniformly
in L and B. They depend only on stable parameters, the fixed initial
compact, T, and the sharp STE constants. The row budget is preserved.

## ROR2. A growing compact extension with a vanishing source

Choose radii R_j->infinity. Since u_n->u locally uniformly, first choose
a time shift epsilon_j>0 tending to zero such that

    |u(-epsilon_j-t,z)-u(-t,z)|<=1/j

for 0<=t<=T, |x|,|v|<=4R_j. This is possible by continuity on this
fixed compact at stage j. Then choose n(j) large enough that:

- its original equation region includes a neighborhood of
  [-T-epsilon_j,-epsilon_j] x {|x|,|v|<=4R_j};
- |u_n-u|<=1/j there, its source norm is at most 1/j, and e_n<=1/j;
- the original expanding radius is at least 8R_j.

The shift stays strictly before the ancient cap. No extension through
time zero is made. Time below is elapsed time, so write
U_j(t,z)=u_n(-epsilon_j-t,z).
Its elapsed-time transport is partial_t-v.grad_x, its jump coefficient
is k_n(-epsilon_j-t,z,w), and its backward generator residual is
-h_n(-epsilon_j-t,z). In ROR3--5, k_n^ext denotes the extension of THIS
pulled-back coefficient. The baseline a_n(w) is unchanged because it is
time independent in the present statement.

Take fixed smooth cutoffs equal to one on |x|,|v|<=2R_j and zero outside
|x|,|v|<4R_j. Multiply U_j by their product on its classical region,
and extend by zero. Call the resulting bounded globally phase-classical
function W_j. All its required derivatives are bounded for each fixed j;
no uniform derivative estimate is asserted. By the local approximation
and STF growth,

    ||W_j||_infinity <= C_T(1+R_j)^alpha.              (ROR2.1)

On the stopping region |x|,|v|<=R_j, W_j=U_j and transport derivatives
agree. At receiving velocities |v'|<=2R_j the functions also agree.
For larger receivers, use the intermediate alpha growth until the
original expanding radius, and then the original C/A_n bound. Since
|v'-v|>=|v'|/2 on those receivers, the collision tail error is at most

    C_T R_j^(alpha-sigma)+C e_n.                       (ROR2.2)

The harmless C_T R_j^(-sigma) term is absorbed. The spatial cutoff does
not change this estimate because the current x lies in |x|<=R_j.
Consequently the backward generator residual of W_j for the ORIGINAL
rescaled coefficient has magnitude at most

    H_j=1/j+C_T R_j^(alpha-sigma)+C e_n ->0            (ROR2.3)

at almost every base in that stopping region. The original exterior
values may first be clipped to their essential bound, preserving the
equation almost everywhere by Fubini, exactly as in CB7b. This ensures
the pointwise tail bound used here without changing any interior value.

## ROR3. Cut off only to the actual deterministic baseline

At good equation bases keep k_n. On exceptional bases and outside the
region needed in ROR2, extend it by a_n(w). Then its global Borel version
obeys the same stable bounds, evenness and row condition at every base
for almost every increment. Increment-null exceptions may be repaired
symmetrically; they change no generator at any base. The original
equation remains true almost everywhere on its good region.

Choose delta_j>0 and set

    k_j^delta(t,z,w)=a_n(w),                 |w|<delta_j,
                   k_n^ext(t,z,w),         |w|>=delta_j. (ROR3.1)

Its difference from a_n is obtained by setting part of the original
remainder to zero. Every log-window square budget therefore decreases.
It is essential to use a_n below delta_j: replacing the coefficient
by lambda there would generally destroy the row condition.

The centered-difference estimate on W_j gives, throughout the stopping
region,

    |(L_(k_j^delta)-L_(k_n^ext))W_j|
         <= C Lambda ||D_v^2 W_j|| delta_j^(2-sigma).   (ROR3.2)

Choose delta_j after the individual derivative norm so that this is
at most 1/j. Thus the total residual still tends to zero. No coefficient
derivatives, factorization, or solution-independent Hessian bound is used.

Construct the ACTUAL law by additive symmetric velocity noise with
density a_n(w)1_(|w|<delta_j)nu(dw), and independent finite proposals on
|w|>=delta_j at intensity Lambda nu(dw)dt with uniform acceptance marks.
At a proposal accept with probability k_n^ext(t,Z,w)/Lambda. This finite
measurable recursion gives the exact multiplier ROR3.1 and X'=-V.
Its stable characteristics and moment constants are uniform in j.

## ROR4. Finite interlacing pays essential-source exceptions

The same density and null-set interface has been independently derived
by `/root` in `truncated_baseline_interlacing_density.md` (TBI); the
argument is included here to make this realization readable on its own.
For each fixed j, the process just constructed has absolutely continuous
phase law at every deterministic positive elapsed time. This fact needs
no uniform density bound in j.

First the additive small-jump kinetic process has a smooth density at
every positive age tau. Its characteristic exponent, up to transport
reflection, is

    Phi_tau(xi,eta)=integral_0^tau psi_delta(eta-r xi)dr,

where lower ellipticity gives

    psi_delta(q)>=c lambda |q|^sigma-C lambda delta^(-sigma).

Indeed subtract the integrable |w|>=delta tail from the full isotropic
stable exponent. By continuity and homogeneity on the unit sphere,

    integral_0^tau |eta-r xi|^sigma dr
                   >=c_tau(|eta|^sigma+|xi|^sigma), c_tau>0.

The integral can vanish only if eta-r xi=0 at every r, hence xi=eta=0.
Therefore exp(-Phi_tau) and every polynomial multiple are integrable.
Fourier inversion gives a smooth density of the joint integrated
velocity and terminal velocity. Constants may depend on delta and tau.

Now condition on the finite proposal times, increments and uniform
marks up to a deterministic horizon. They are independent of the
additive small-jump noise. Each positive inter-proposal interval applies
an affine free transport followed by convolution with the additive
kinetic density. At a proposal with fixed increment w and fixed mark,
the map of the pre-proposal phase state is the identity on one Borel
set and translation by (0,w) on its complement. Preimages of a
Lebesgue-null set lie in its union with one fixed translate, so this
map preserves absolute continuity. The first inter-proposal duration
is almost surely positive. Recursion proves the assertion at each
positive deterministic time; averaging over skeletons preserves it.

It follows by Fubini that every joint Lebesgue-null spacetime base set
has zero expected time occupation. Hence the almost-everywhere source
residual from ROR2--3 holds along the actual law. This is the only
null-set interface needed here. No restart-uniform density estimate or
unrestricted endpoint-smoothing result is being inferred.

## ROR5. Stop, pass the original martingales, and retain controls

Let tau_j be first exit from |x|,|v|<R_j, and put

    Y_j(t)=W_j(t wedge tau_j,Z_(t wedge tau_j)).

The stopped jump formula and ROR4 show that Y_j has drift with total
absolute expectation at most T(H_j+1/j). Its compensated part is a
true martingale retaining the initial tag. Actual overshoot values of
W_j are retained after exit.

The stable moment estimate gives

    E sup_(t<=T)|Z_t|^beta<=C_T,
    P(tau_j<=T)<=C_T R_j^(-beta).

Before exit W_j is within 2/j of u(-t,Z_t). At exit its global norm is
C_T R_j^alpha; because the exiting phase norm is at least R_j, this
is bounded by C_T(1+sup|Z|)^alpha. The fourth moments of Y_j are thus
uniformly bounded since 4alpha<beta. Its squares are uniformly integrable.

Retain the compact weak-star baseline a_n, actual control k_j^delta,
tag, and relaxed control occupation jointly with the phase paths.
The MRP4 martingale compactness argument applies unchanged. RWC's
closed-support proof, now on every fixed log-window of length L,
retains ROR1.1 in the predictable barycenter. For the simultaneous
supremum over window origins, first use rational log origins; open
annulus integrals depend continuously on their origins because the
integrand is bounded on each compact annulus. This recovers all origins.

The exit probability vanishes, while local convergence of W_j to u
and the path convergence identify Y_j(t)->u(-t,Z_t) at every fixed t.
Uniform integrability passes the martingale identities with bounded
past tests; the residual tends to zero. Thus M=u(-t,Z_t) is a true
square-integrable martingale in the tagged filtration. Its control
retains the original row budget and stable interval.

## ROR6. Sharp budgets are unchanged

STE's two-anchor range gives

    E dist(M_t,[0,1])<=C alpha,
    E dist(M_t,[0,1])^2<=C alpha^2.

The proof is its pointwise logarithmic overshoot estimate plus the spare
beta moment; no L,B-dependent estimate is introduced. For the initial
near-binary law, MRP5's binary algebra gives

    E(M_T^2-M_0^2)<=C alpha.

The sum of actual square jumps is bounded by this full martingale
bracket. Clipping AFTER realization via Tanaka therefore gives the same
continuous predictable BV source and O(alpha) expected variation as
MRP6, and the clipped continuous field retains the exact sharp modulus.
Thus this law satisfies every LSP1 family hypothesis when alpha tends
to zero, with constants independent of the retained row window length.

## ROR7. Application and quantifier warning

If a FIXED row-window class has no positive uniform Holder exponent,
STF creates profiles for arbitrarily small alpha from classical inputs
inside that class. ROR then constructs the corresponding sharp laws
inside it, without TVA. If no finite logarithmic length L admits any
uniform positive Holder estimate at fixed B, choose L_n->infinity and
alpha_n->0 and apply this construction separately in each failed class.
RWC then yields a global-budget limit, LSP makes its nontrivial tag a
function of (t,X_t), and RGL excludes it.

That contradiction is a candidate proof of existence of a sufficiently
long row window with a uniform positive Holder exponent. It still
requires whole-chain scrutiny, including STF's exact failure quantifier
and the hypotheses of the inherited DSC initial fibre-purity result.
It is NOT an unrestricted theorem: B is fixed while the required L may
depend on it, and arbitrary kernels need not obey the resulting condition.

Sources: same_time_sharp_failure_profiles_20261027a.md (STF),
sharp_temporal_extension_of_same_time_profiles_20261027a.md (STE),
sharp_profile_relaxed_martingale_realization_20261027a.md (MRP3--6),
direct_same_time_contact_overlap_reduction_20261027a.md (DSC initial laws),
row_window_relaxed_control_compactness.md (RWC), and
truncated_baseline_interlacing_density.md (TBI).
