# Angular-reference delta to original-classical martingale realization

Date: 2026-10-28. Author: `/root/entropy_approximation/square_dini_audit`.
Status: complete proof-interface candidate; independent audit requested.
This is a separate extension of the frozen scalar OCM proof, not a change
to that proof and not an application of an unrestricted TVA selector.

Frozen dependency: `original_classical_row_budget_martingale_realization.md`
(OCM), blob `068d2fd8522ac6671baa878b2fabea2983697aa6`. Its independent
audit is `label_rigidity_original_classical_row_budget_audit.md`, blob
`f6619fd7aa30924ed52757b8749f159e0b62cfff`. We use OCM2--OCM6 and
OCM8--OCM9 exactly, and prove the angular replacement for its paired-control
step OCM7 below. The analytic communication input, used only at the end,
is `entropy_approximation_angular_remainder_entropy.md` (ARE), blob
`80f27c89b8ba4381093aac254b18ec0273b12e6d`.

## AOC1. Exact input and conclusion

Retain all of OCM's fixed parameters, original normalized classical STF
sequence, essential source convention, receiving-velocity tails, and fixed
alpha requirement `0<4alpha<beta<min(1,sigma)`. Write

    nu(dw)=|w|^(-d-sigma)dw,
    dm(w)=(1 wedge |w|^2)nu(dw),
    dmu_c(w)=|w|^(-d)dw=dq dtheta,
    w=exp(q)theta,  theta in S^(d-1).

Surface measure is used on the sphere; for d=1 this is the counting
measure on its two points. Replace the scalar-reference premise OCM1.1
by the following angular premise on the ORIGINAL normalized coefficients:
there are L_j tending to infinity and jointly measurable even fields
A_j(z,theta) in [lambda,Lambda] such that, at every good base,

    int_(S^(d-1)) int_(-L_j/2)^(L_j/2)
       |k_j(z,exp(q)theta)-A_j(z,theta)|^2 dq dtheta<=B.  (AOC1.1)

It is sufficient to have this ONE central-window bound with ONE angular
field per row. The field may change with j and may depend arbitrarily
on the full time/phase base and on direction. Good bases may be a full
Lebesgue measure subset; AOC3 explains representative repair.

For ANY prescribed initial joint law (Z_0,I), I binary, with finite beta
moment, there is an actual conservative kinetic law, retaining that
initial joint law and tag, with the same characteristics as OCM1, and
an even predictable angular field bar A_t(theta) in [lambda,Lambda], such
that its actual multiplier satisfies

    lambda<=bar k_t(w)<=Lambda,
    int_(w!=0)|bar k_t(w)-bar A_t(w/|w|)|^2 dmu_c(w)<=B  (AOC1.2)

for dt times probability-almost every point. The exact fixed-alpha sharp
profile gives a true square-integrable martingale

    M_t=u(-t,X_t,V_t),       dX_t=-V_t dt.               (AOC1.3)

If the initial discrepancy is at most D alpha, all the original and
clipped color-energy, continuous predictable finite-variation source,
and label-deficit bounds OCM1.3 hold with the SAME uniformity in alpha.
In particular the angular dimension or representative does not enter
those bounds. The angular field in (AOC1.2) may depend on the whole past;
no state-only reference, common Markov selection, or separate angular
stochastic differential equation is asserted.

## AOC2. Optimized radial windows provide one measurable angular field

For a bounded jointly measurable kernel define

    A_(z,a,L)(theta)=(1/L)int_a^(a+L) k(z,exp(q)theta)dq.

Fubini gives a jointly measurable representative in (z,a,theta). It is
between lambda and Lambda and is even whenever the multiplier is even.
For every angular competitor C(theta), the elementary variance identity is

    int_S int_a^(a+L)|k-C|^2 dq dtheta
       =int_S int_a^(a+L)|k-A_(z,a,L)|^2 dq dtheta
                         +L int_S|C-A_(z,a,L)|^2 dtheta. (AOC2.1)

Thus the radial mean minimizes the square error direction by direction.
No measurable selection of minimizers is needed. In particular, the
scale-invariant hypothesis

    sup_(a in R) inf_(C even angular) int_S int_a^(a+L_j)
                              |k_j-C|^2 dq dtheta<=B    (AOC2.2)

implies (AOC1.1) for the ONE central mean

    A_j(z,theta)=(1/L_j)int_(-L_j/2)^(L_j/2)
                                      k_j(z,exp(q)theta)dq. (AOC2.3)

Competitors can be restricted to [lambda,Lambda], since projection onto
that interval decreases the cost. Arbitrary kinetic dilation shifts q by
a constant, preserves theta and dq dtheta, and leaves the window length
unchanged. Therefore (AOC2.2) passes through the original STF coordinate
normalization, after which (AOC2.3) is chosen. It is not necessary that
the means chosen before and after normalization be the same function.

For completeness the optimized variance is continuous as a function of
the window starting point a: by (AOC2.1) it is

    int_S int_a^(a+L)|k|^2 dq dtheta
                          -L int_S |A_(z,a,L)|^2 dtheta.

The first term is continuous by boundedness, and a shift of the interval
changes its mean by at most a constant times the shift length, uniformly
in theta. Hence a countable dense set of window locations tests (AOC2.2).
This also makes its good base set Borel. For this realization lemma the
single central-window condition (AOC1.1) is already sufficient.

## AOC3. The actual approximating laws and null-set payment are unchanged

Keep OCM3's compact phase tests g_j, its slowly growing comparison radii,
its original-coefficient receiver-tail estimate, and all original source
bounds. At good bases use the original k_j and the angular field just
constructed. Outside the growing equation region, and on the exceptional
null base set, set BOTH k_j and A_j equal to lambda. Kernel increment-null
exceptions can be repaired by clipping and antipodal symmetrization; this
changes neither generator nor variance at a good base. Angular sections
are likewise understood up to sphere-null sets. All relevant radial
integrals are unchanged by these section repairs.

As in OCM4, define k_(j,delta) to equal the FIXED constant lambda for
|w|<delta and the original repaired k_j for |w|>=delta. Choose delta_j
tending to zero by the INDIVIDUAL Hessian of g_j, so that

    ||(L_(k_(j,delta_j))-L_(k_j))g_j||infinity<=1/j.     (AOC3.1)

The original angular field A_j is retained as an extra control coordinate;
it is not inserted into the small-jump construction. The cutoff may
violate (AOC1.1), and generally has infinite global residual norm relative
to A_j. Neither property is claimed or used at finite j.

The law is precisely OCM4's additive lambda-small-jump kinetic process
with finite independent Lambda proposals above delta_j and acceptance
by the actual original multiplier. OCM5's Fourier proof gives a smooth
phase density over every positive gap between proposals. Conditioning on
the last proposal and using independence of the subsequent additive
noise gives phase absolute continuity at every deterministic positive
time, including for tagged initial laws. Consequently its occupation
pays EVERY joint Lebesgue-null time/phase exception of the original PDE
and the representative repairs. This uses no uniform density estimate,
no entropy assumption, and no angular reference process.

The stopped test has the same vanishing drift as OCM6. Its actual exit
overshoot is retained. Uniform stable-upper beta moments, the original
growth bound, and 4alpha<beta give the same square uniform integrability.
All these steps depend only on the actual stable bounds and the original
classical tests; adjoining an angular coordinate changes none of them.

## AOC4. Angular weak-star compactness and joint lower semicontinuity

Let

    H_A={A in L_infinity(S,dtheta): lambda<=A<=Lambda,
                                              A(theta)=A(-theta)},
    U={k in L_infinity(m): lambda<=k<=Lambda, k even}.

Both carry their weak-star topologies. They are compact metrizable:
their preduals are separable, and their bounds and symmetry conditions
are weak-star closed. The paired space H_A times U is therefore compact
metrizable. The controlled generator still depends ONLY on k.

For an integer R>=2 set E_R={R^(-1)<|w|<R}. The angular lift
J_R A(w)=A(w/|w|) is weak-star continuous on E_R. Indeed, for any
psi in L1(E_R,dmu_c),

    int_(E_R) J_R A(w)psi(w)dmu_c(w)
       =int_S A(theta)[int_(-log R)^(log R)
                                      psi(exp(q)theta)dq]dtheta. (AOC4.1)

The bracket is an L1 sphere test by Fubini. In particular this applies
to every L2(E_R,dmu_c) test because this annulus has finite measure.
Weak-star convergence of k in U also implies weak L2 convergence on E_R:
the corresponding dual function in L1(m) is
`1_(E_R) psi(w) dmu_c/dm`, whose L1(m) norm is exactly the L1(dmu_c)
norm of psi on E_R. Thus if (A_n,k_n) converges weak-star as a pair,
k_n-J_R A_n converges weakly in L2(E_R,dmu_c). Consequently

    F_R(A,k)=int_(E_R)|k(w)-A(w/|w|)|^2 dmu_c(w)        (AOC4.2)

is jointly lower semicontinuous. Its sublevel F_R<=B is closed AND convex;
convexity follows directly from the squared norm of the linear difference.
No pointwise angular convergence or strong coefficient convergence is used.

## AOC5. The actual control limit has the global angular row budget

Along each actual finite-proposal law retain the relaxed control

    eta_j(dt,dA,dk)=dt delta_(A_j(-t,Z_(t-),.),
                                 k_(j,delta_j)(-t,Z_(t-),.))(dA,dk).

The control-valued map is measurable: a countable dense set of L1 tests
generates each bounded weak-star Borel structure, and its evaluations
are measurable by Fubini. These adapted controls have predictable
versions, since elapsed time and the left-limit phase are predictable.

For every fixed R, eventually BOTH L_j>=2log R and delta_j<R^(-1).
The central window contains E_R and the actual cutoff kernel coincides
there with the original kernel. Therefore EVERY actual paired control
used by eta_j then satisfies F_R<=B. Outside the original region both
coordinates equal lambda, so the same statement remains true there.
This is the only preservation required. There is no need to compare
delta_j with exp(-L_j/2).

Apply OCM7's joint tagged-path/control compactness, now in H_A times U.
Weak limits of eta_j retain the closed support condition F_R<=B for
each fixed R. Intersect over integer R>=2 and use monotone annulus
exhaustion. Almost every limiting relaxed control pair satisfies

    int_(w!=0)|k(w)-A(w/|w|)|^2 dmu_c(w)<=B.            (AOC5.1)

Predictably disintegrate the limiting control as dt q_t(dA,dk), as in
OCM7/MRP4. Define the weak-star barycenters bar A_t and bar k_t by their
integrals against all L1 dual tests. This specifies the formulas

    bar A_t(theta)=int A(theta)q_t(dA,dk),
    bar k_t(w)=int k(w)q_t(dA,dk)                       (AOC5.2)

without requiring point evaluation of an L-infinity equivalence class.
There are jointly measurable predictable representatives. One explicit
construction uses nested finite antipodally compatible partitions of
the sphere and of increment space, averages each control over the cells,
and takes the almost-everywhere martingale-convergence limit. Cell
integrals are continuous weak-star coordinates, so their q_t averages
are predictable. The resulting bounded representatives obey the original
bounds and symmetry. In dimension one the angular construction is finite.

On each E_R, Hilbert-space Jensen applied to the weak-star barycenter,
or equivalently to its weak L2 realization, gives

    F_R(bar A_t,bar k_t)<=int F_R(A,k)q_t(dA,dk)<=B.     (AOC5.3)

Another monotone exhaustion proves (AOC1.2). This also explains why the
pair must be retained: separate unrelated reference and kernel limits
would not justify a budget for their difference.

The martingale-problem passage is exactly OCM7: for every compact smooth
phase test the generator is bounded and jointly continuous in phase and
k with its weak-star topology. Its lack of dependence on A makes it
continuous on the larger paired space as well. The time marginal is
dt; past tests retain the initial tag and all control histories. The
resulting actual law has the stated jump compensator and zero symmetric
drift. Uniform small-jump second moments tending to zero exclude a hidden
continuous velocity covariance. OCM8 then passes the stopped original
classical tests and their vanishing drifts to the EXACT martingale
(AOC1.3). OCM9 supplies all unchanged clipped near-binary budgets.

## AOC6. Order of limits and the actual LSP residual generator

For each FIXED alpha, first choose original classical failures with
L_j tending to infinity and their required diverging STF seminorm.
Complete STF compactness and AOC1--AOC5 at this fixed alpha. This yields
one actual sharp-profile law with the GLOBAL budget B. Only after this
inner construction is complete may alpha tend to zero in LSP. The color
budgets are uniform in the allowed small-alpha range; the proposal rates,
cutoff radii, and individual original Hessians need not be uniform.

Retain the angular/kernel paired controls in that outer limit as well.
Each fixed-annulus closed convex constraint F_R<=B holds for every
inner limiting law and hence survives the outer relaxed-control limit
and its predictable barycenter by the same argument. If LSP removes its
fixed deterministic finite testing channel J, write j(w)=J(dw)/nu(dw).
The actual residual multiplier then has the exact representation

    k_t^res(w)=bar A_t(w/|w|)-j(w)+r_t(w),
    int |r_t(w)|^2 dmu_c(w)<=B.                         (AOC6.1)

Here bar A and r are the retained original-pair limits. The subtraction
is recorded as the bounded deterministic increment correction -j; it is
NOT absorbed into the radius-independent angular field. Full residual
ellipticity is lambda/2 to Lambda, as in LSP. ARE applies to (AOC6.1):
its deterministic correction has zero posterior displacement and its
global logarithmic row bound implies the required square-Dini budget.

Thus the actual-law realization interface needed by RWV is established
without a new constrained Bellman Jensen theorem. The theorem does not
assert that arbitrary stable multipliers obey a bounded radial variance
on arbitrarily long windows. It supplies a proper-class interface only;
the unrestricted authoritative target remains unresolved.
