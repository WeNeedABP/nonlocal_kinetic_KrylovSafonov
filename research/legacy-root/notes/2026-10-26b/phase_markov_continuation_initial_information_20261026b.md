# A phase-Markov continuation and exact initial-information contraction

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: auxiliary construction and identities proved below, author checked;
separate review requested. This strengthens the available actual-law
structure without estimating the Gaussian-coarse passive current.

Inputs: the complete explicit construction in
`steering_classical_interface_20261026.md` (SCI1--4); NCL/LUC's original
stopped budgets; and `immutable_initial_label_entropy_balance_20261026b.md`
(ILE). This author and `/root/alternative_analysis` independently proposed
using one global SCI law instead of switching kernels permanently at exit.
The parent requested the exact deterministic-time contraction below.

## PMI1. Use one common globally extended SCI kernel

In forward physical age and Y=-X coordinates, write the admitted original
kernel as k(t,y,v,w)|w|^(-d-sigma), with lambda<=k<=Lambda and k even in w.
Choose ONE Borel extension k_ext, independent of initial label I and of
every alive/dead flag, equal to the original coefficient on the comparison
core and equal to lambda outside an admitted larger region. A Borel
piecewise extension suffices; no coefficient continuity is required.

At a fixed positive SCI consistency cutoff epsilon, use

    k_epsilon=lambda+(k_ext-lambda)1_(|w|>=epsilon).

Its kernel is even and lies between the SAME lambda and Lambda at every
nonzero increment. It has a full additive lambda-stable baseline plus
a finite nonnegative residual, exactly as SCI. This is not a pure jump
cutoff and not a limiting construction for the raw measurable kernel.

Construct the phase for all physical times under consideration using
that single baseline, an independent proposal PRM of intensity

    (Lambda-lambda)1_(|w|>=epsilon)|w|^(-d-sigma)dw dt,

and independent uniforms accepting a proposal with probability
(k_ext-lambda)/(Lambda-lambda). If Lambda=lambda there are no proposals.
The proposal rate is uniformly finite at this fixed epsilon. Interlacing
the additive cadlag path, Y'=V, and finitely many Borel updates is the
same concrete SCI construction already available.

Run this phase law through geometric exit rho and through any re-entry.
Do NOT switch its kernel according to a dead flag. For localization only
the COLOR flag remains dead: b=f before rho and b=I afterward. The
immutable auxiliary label I remains unchanged at all times.

With the same pre-exit drivers, this global continuation agrees with
the original SCI path up to its actual exit, including the triggering
jump. The alternative post-exit continuation is allowed because all
original stopped solution budgets use only that prefix. Thus NCL's
deficit, Gamma_b, smooth-extension, and reset estimates remain unchanged.
LUC and ILE still apply; their more general predictable-kernel setting
allowed flag dependence but never required it. Continued-phase maximal
bounds also remain uniform. No rough martingale problem is newly solved.

## PMI2. Deterministic-time phase Markov property

At any deterministic physical age r, future additive stable increments,
future proposal increments, and their fresh uniform marks are independent
of the past. Given Z_r=z, the complete future phase is obtained by the
same measurable interlacing rule from z and these fresh drivers, using
the prescribed absolute-time coefficient k_ext. No hidden alive flag,
initial label, or earlier path enters that rule.

Consequently there are Borel transition kernels Q_(r,s)(z,dz') such that
for r<s and bounded Borel phi,

    E[phi(Z_s) | full past through r]
                                =Q_(r,s)phi(Z_r).

Measurability follows from the finite-proposal recursion and its countable
mixture over proposal counts. This proves the required possibly
time-inhomogeneous Markov property directly. No Feller property, phase
density, phase moment, or uniqueness theorem for a limiting rough
generator is being invoked. A stopping-time Markov assertion is not
needed for the statements below.

The common extension must be independent of I. Choosing separate
post-exit kernels for the two initial branches would not supply this
phase-only Markov chain.

## PMI3. Exact unsmoothed information contraction

Let I be any bounded initial label, and choose Borel conditional means

    eta_r(z)=E[I | Z_r=z],
    u_I(r,0)=E eta_r(Z_r)^2.

The deterministic-time Markov property gives the actual chain
I -> Z_r -> Z_s. Therefore

    E[I | Z_r,Z_s]=eta_r(Z_r),
    eta_s(Z_s)=E[eta_r(Z_r) | Z_s].

Conditional-expectation orthogonality yields the exact identity

    u_I(r,0)-u_I(s,0)
       =E|eta_r(Z_r)-eta_s(Z_s)|^2>=0,   r<s.     (PMI3.1)

This is contraction of the FULL phase observation, with no Gaussian
noise. For every deterministic partition 0=t_0<...<t_n=T,

    sum_j E|eta_(t_j)(Z_(t_j))-eta_(t_(j+1))(Z_(t_(j+1)))|^2
                      =u_I(0,0)-u_I(T,0)<=Var(I). (PMI3.2)

For ILE's distinct deterministic initial phase atoms with labels 0 and 1,
u_I(0,0)=E I=1/2. Its near-extremal lower-edge estimate then improves
the right side to

    u_I(0,0)-u_I(T,0)<=delta+P(rho<=T),            (PMI3.3)

and the final probability is at most CT under NCL's stated structural
starting-margin and short-horizon hypotheses. This probability remains
separate from the solution deficit. These are exact finite-partition
conditional-expectation statements; no density or generator/Dirichlet
formula for eta is asserted.

## PMI4. This does not make coarse Gaussian information monotone

For an independent Gaussian observation O_r=Z_r+G, data processing gives
only u_I(r,h)<=u_I(r,0) at each fixed r. It does not compare u_I(s,h)
with u_I(r,h). In general there is NO chain I -> O_r -> O_s: future phase
depends on details of Z_r that O_r has hidden, and the measurable phase
kernel may use those details.

Thus (PMI3.1) supplies neither monotonicity of the Gaussian-coarse
information in physical time nor a sign for its combined
partial_r-partial_h current. No commutation or Gaussian-channel ordering
between the actual transition kernel and copied smoothing is proved.
The reveal-defect obligation in ARE and the positive necessary
production in ILE therefore remain.

The constructive gain is that the active immutable-label problem can be
posed on a genuine phase-Markov SCI law, with exact unsmoothed
information contraction and a telescoping partition budget. Turning that
full-phase constraint into a bound for the Gaussian-coarse signed
current remains an additional mathematical action. The target is open.
