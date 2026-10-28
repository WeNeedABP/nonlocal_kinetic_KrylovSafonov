# Original-classical realization with a global logarithmic period

Date: 2026-10-28. Author: `/root/entropy_approximation/square_dini_audit`.
Status: complete compactness-interface candidate; independent audit
requested. The original scalar OCM source remains unchanged.

Dependency: `original_classical_row_budget_martingale_realization.md`
(OCM), frozen blob `068d2fd8522ac6671baa878b2fabea2983697aa6`, independently
audited in `label_rigidity_original_classical_row_budget_audit.md`, blob
`f6619fd7aa30924ed52757b8749f159e0b62cfff`. We inherit its original
classical cutoff, null-set, tightness, exact-profile martingale and clipping
arguments. This note replaces its scalar-row-budget control constraint
by a logarithmic-period constraint and proves its closure, including the
degenerate zero-period limit. It supplies no entropy theorem by itself.

## LPR1. Fixed-alpha realization statement

Fix d,sigma,lambda,Lambda,T and a finite P_0>0. Retain OCM's original
normalized classical STF failure sequence, exact original kernels and
essential sources, growing classical regions and receiving-velocity
tails. Fix alpha throughout the inner sequence, with

    0<4alpha<beta<min(1,sigma).

Replace the scalar-budget assumption by the following hypothesis. Each
original kernel k_j has ONE deterministic global period P_j in (0,P_0],
independent of time, phase base, direction, and history, such that

    k_j(z,exp(P_j)w)=k_j(z,w)                           (LPR1.1)

for almost every increment w at every good base z. Good bases may form
only a full time/phase Lebesgue measure subset. The original stable bounds
and increment evenness remain in force. No lower bound on P_j is assumed.

After a subsequence P_j converges to P in [0,P_0]. For any prescribed
tagged initial law with finite beta moment, there is an actual conservative
kinetic law retaining that initial joint law and tag, with OCM's stable
bounds, zero symmetric-truncation velocity drift and no continuous
velocity martingale, such that its predictable actual multiplier bar k
satisfies, for dt times P-almost every point,

    if P>0: bar k_t(exp(P)w)=bar k_t(w) a.e. w;
    if P=0: bar k_t(w)=bar A_t(w/|w|) a.e. w,           (LPR1.2)

where bar A is a bounded even predictable angular field. The period P
is deterministic and the SAME for the entire realized law.

The exact fixed-alpha sharp profile satisfies

    M_t=u(-t,X_t,V_t),       dX_t=-V_t dt,

as a true square-integrable martingale in the filtration retaining the
initial tag and limiting controls. With initial discrepancy at most
D alpha, all original energy, clipped source and label-deficit estimates
OCM1.3 hold uniformly in the permitted alpha range. Their constants do
not depend on the chosen periods, including their approach to zero.

## LPR2. Compact closed space of period/kernel pairs

Use OCM's finite measure

    dm(w)=(1 wedge |w|^2)|w|^(-d-sigma)dw

and its compact metrizable weak-star multiplier space

    U={k in L_infinity(m): lambda<=k<=Lambda, k even}.

For P>0 let U_P be the subspace of multipliers satisfying
k(exp(P)w)=k(w) almost everywhere. Let U_0 consist of the angular
homogeneous multipliers k(w)=A(w/|w|), with A even and between lambda
and Lambda. Define

    C={(P,k):0<=P<=P_0, k in U_P}.                     (LPR2.1)

Every fiber U_P is convex. We now prove C is closed in the compact
metrizable product [0,P_0] times U, so C itself is compact. The whole
set need not be convex in the period coordinate; only its deterministic
period fibers will be barycentered.

Let (P_j,k_j) converge to (P,k) weak-star as a pair. Write
F_j(q,theta)=k_j(exp(q)theta), and dmu_c=dq dtheta=|w|^(-d)dw.
Weak-star convergence in U implies weak-star convergence against all
compact-annulus L1(dmu_c) tests: such a test defines an L1(m) dual
functional by multiplication by dmu_c/dm.

If P>0, eventually P_j>0. For any compactly supported L1 function
psi(q,theta), periodicity gives

    int F_j(q,theta)[psi(q-P_j,theta)-psi(q,theta)]dq dtheta=0.

Translations are continuous in L1, so replacing P_j by P costs at most
Lambda times an L1 norm tending to zero. The supports remain in one
fixed finite q strip. Passing to the weak-star limit gives the same
identity with F and P. Thus F(q+P,theta)=F(q,theta) almost everywhere,
or k in U_P.

Suppose P=0 and first consider a subsequence with P_j>0. Fix ANY real
h. Choose integers ell_j with |ell_j P_j-h|<=P_j/2. Repeated periodicity,
including negative integer multiples, gives invariance of F_j under
ell_j P_j. The same compact-strip L1 translation argument yields

    F(q+h,theta)=F(q,theta) a.e.                       (LPR2.2)

It is enough to perform this argument for a countable dense set of h,
then use L1 translation continuity on compact strips. Equivalently, after
convolution in q with a smooth compactly supported approximate identity,
the resulting function is continuous and invariant under all rational
translations, hence is constant in q. Letting the convolution scale
decrease shows F(q,theta)=A(theta) almost everywhere. For example one
may choose A(theta)=int_0^1 F(q,theta)dq. The bounds and angular evenness
are inherited from k. Thus k in U_0.

If infinitely many P_j are already zero, those rows are angular. Their
limit is angular by the same compact-annulus test argument (or the
weak-star continuity of the angular lift proved in AOC4). Taking this
subsequence covers the remaining zero-limit case. This proves closedness
of C without any lower bound on the positive periods.

## LPR3. Original normalization, representatives, and the fixed-lambda cutoff

A kinetic dilation replaces k_j(z,w) by the original multiplier evaluated
at a transformed base and increment r_j w. It preserves (LPR1.1) with
the SAME P_j, since increment dilations commute. Galilean translations
and amplitude normalization do not affect its period. Thus the original
STF normalization carries this constraint exactly.

The good base set for (LPR1.1) can be chosen Borel: test its equality
against a countable dense family of compact-annulus increment functions.
Clipping and antipodal symmetrization repair increment-null bound and
evenness exceptions without altering its almost-everywhere period.
Outside the growing equation region and on bad bases set k_j=lambda;
this constant row belongs to EVERY fiber U_P. The original PDE is
unchanged almost everywhere inside the comparison region.

Use exactly OCM3's compact classical tests g_j and OCM4's cutoff

    k_(j,delta_j)(z,w)=lambda for |w|<delta_j,
                         k_j(z,w) for |w|>=delta_j,

with delta_j tending to zero, chosen using each individual Hessian so
that ||(L_(k_(j,delta_j))-L_(k_j))g_j||infinity<=1/j. The actual law
is the additive fixed-lambda small-jump process plus finite Lambda
proposals above delta_j, accepted using the original coefficient.
Neither periodic small-jump noise nor a state-dependent periodic SDE
is needed.

The cutoff generally destroys exact periodicity. However, uniformly
over ALL base rows, it becomes indistinguishable from the original
periodic row in U's weak-star topology. Indeed for every f in L1(m),

    |int f(w)[k_(j,delta_j)(z,w)-k_j(z,w)]dm(w)|
          <=(Lambda-lambda)int_(|w|<delta_j)|f(w)|dm(w) ->0. (LPR3.1)

A metric on the bounded weak-star space can be formed from a countable
dense list of L1 tests, with summable weights and truncated differences.
First discard its uniformly small metric tail, then use (LPR3.1) on
the remaining finite list. This proves uniform metric distance tending
to zero. Since (P_j,k_j(z,.)) belongs to C, the actual cutoff pair
(P_j,k_(j,delta_j)(z,.)) has distance from C tending uniformly to zero.
On any fixed compact increment annulus the two coefficients actually
agree for large j. No synchronization between delta_j and P_j is needed.

OCM5 supplies phase absolute continuity for the actual finite-proposal
law at each deterministic positive time and hence zero occupation of
all joint PDE and representative null sets. OCM6 then gives the exact
stopped test martingales, vanishing original-coefficient drifts, actual
overshoot control and uniform square integrability. None of those
arguments uses the scalar budget replaced here.

## LPR4. The actual limiting kernel has one deterministic period

Along the actual cutoff law retain controls in [0,P_0] times U:

    eta_j(dt,dP,dk)=dt delta_(P_j,
                        k_(j,delta_j)(-t,Z_(t-),.))(dP,dk).

The period coordinate is a deterministic constant throughout each j-law.
Extract P_j converging to P and apply OCM7's joint tagged-path/control
compactness. By LPR3, the eta_j have uniformly vanishing distance from
the compact closed set C. Hence their weak limit is supported on C.
The period marginal in the limit is exactly dt delta_P, so the limiting
predictable disintegration q_t is supported on the SINGLE fiber U_P.

Take its predictable weak-star barycenter

    bar k_t=int k q_t(dk).

Convexity and closedness of U_P give bar k_t in U_P. More explicitly,
each defining linear compact-annulus translation identity passes through
this average. If P=0 the resulting angular representative is obtained
by radial averaging over q in [0,1], or by the predictable finite-partition
construction in AOC5. It retains the same bounds and evenness.

The generator depends only on k and is bounded and jointly continuous
in phase and weak-star control for every compact smooth phase test.
Thus OCM7's passage yields the actual jump compensator bar k_t nu,
zero symmetric drift, backward transport and no hidden continuous
velocity covariance. It also retains the initial tag and control history.
The original stopped tests pass by OCM8 to the EXACT profile martingale,
and OCM9 gives its uniform clipped near-binary budgets.

The deterministic-period qualification is essential. Averaging kernels
with unrelated positive periods under one random mixing measure need
not preserve any finite period. We do not perform that averaging:
the period was global for each original coefficient and extracted as
a deterministic scalar before barycentering the corresponding fiber.

## LPR5. Outer alpha limit and removal of the testing channel

Complete LPR1--LPR4 separately for each FIXED alpha. The resulting
sharp-profile law has a deterministic period P_alpha in [0,P_0], where
zero means angular homogeneity. Only then choose alpha_n tending to zero
and apply LSP with these actual laws and their uniform color budgets.
Extract the deterministic periods P_(alpha_n) converging to P_* in
[0,P_0]. Retain those coordinates and the ORIGINAL kernel rows throughout
the outer compactness passage. Every row now lies exactly in C, so its
closedness and the same single-fiber barycenter argument give an original
limiting predictable multiplier k_t^orig in U_(P_*).

If LSP removes its fixed deterministic finite even testing channel J,
write j(w)=J(dw)/nu(dw). The actual residual generator has multiplier

    k_t^res(w)=k_t^orig(w)-j(w).                         (LPR5.1)

Its full ellipticity remains lambda/2 to Lambda. The deterministic
correction -j generally breaks periodicity, so (LPR5.1) must be kept
explicitly in any entropy or communication theorem. It has zero posterior
displacement under smoothing of the actual prior. If P_*=0, ARE applies
directly with angular reference k_t^orig, deterministic correction -j,
and zero remainder. If P_*>0, the separate log-periodic entropy theorem
must allow the same bounded deterministic correction; this realization
note does not assume or prove that analytic theorem.

Thus the ORIGINAL-classical fixed-alpha realization and subsequent
information-retaining limit preserve the intended periodic-or-angular
class. No constrained Bellman/Jensen approximation is invoked and no
unrestricted selector is applied to the sharp continuous profile. This
is the exact compactness interface needed for a proposed uniform
log-periodic proper-class Holder theorem. It does not establish the
unrestricted authoritative target.

## LPR6. Paired periodic reference plus a growing-window square remainder

The same realization also preserves a more general class. Retain the
original classical STF input and one deterministic global P_j in [0,P_0]
per coefficient, but assume the ORIGINAL actual multiplier k_j admits
a jointly measurable reference a_j(z,w), even and between lambda and
Lambda, such that each reference row belongs to U_(P_j), and

    int_(exp(-L_j/2)<|w|<exp(L_j/2))
                      |k_j(z,w)-a_j(z,w)|^2 dmu_c(w)<=B,
    L_j ->infinity.                                    (LPR6.1)

The reference may depend arbitrarily on the base and on j. There need
only be ONE chosen reference for this normalized central window. Its
measurable construction from a class hypothesis is a separate input;
no selection theorem is being hidden in the realization. The period
must remain global and deterministic for each j. Zero means an angular
reference. The actual kernel itself need not be periodic.

Extend both a_j and k_j by lambda outside the expanding equation domain
and on the bad null base set. Apply the fixed-lambda microcutoff ONLY to
k_j, using OCM's individual classical Hessian. The original a_j is retained
unchanged as a reference control. The actual laws, phase-null-set payment,
stopped test drifts, overshoot bounds and exact martingale passage are
precisely those already established above.

The compact ambient control space is

    [0,P_0] times U_a times U_k,

with both multiplier factors carrying the same finite-m weak-star
topology. The periodic-reference graph

    G={(P,a,k):(P,a) in C, k in U}

is closed by LPR2. For each integer R>=2, let

    F_R(a,k)=int_(R^(-1)<|w|<R)|k(w)-a(w)|^2 dmu_c(w).

This is jointly lower semicontinuous: both factors converge weakly in
L2 on a fixed finite annulus under their weak-star convergence, hence so
does their difference. Its sublevel F_R<=B is convex. Intersecting this
sublevel with the deterministic-period fiber G_P is closed and convex
in (a,k).

Retain the actual triple controls

    eta_j=dt delta_(P_j,a_j(-t,Z_(t-),.),
                              k_(j,delta_j)(-t,Z_(t-),.)).

All these triples belong to G, since the reference was not cut off. For
each fixed R, eventually L_j>=2log R and delta_j<R^(-1). The actual
cutoff kernel then agrees with the original actual kernel on E_R, so
every triple also obeys F_R<=B. Extract P_j converging to the deterministic
P in [0,P_0] and pass to the joint tagged path/control limit. Closedness
retains G and all countably many eventual F_R constraints. Annulus
exhaustion shows the limiting relaxed controls are supported on

    a in U_P,     int |k-a|^2 dmu_c<=B.                 (LPR6.2)

The period marginal is again exactly delta_P. Predictable barycenters
bar a and bar k therefore retain bar a in U_P and, by joint Hilbert-space
Jensen on each finite annulus followed by exhaustion,

    int |bar k_t(w)-bar a_t(w)|^2 dmu_c(w)<=B.           (LPR6.3)

Their jointly predictable representatives are obtained by the standard
countable-dual/finite-partition construction of OCM and AOC. The actual
limiting generator uses bar k, not the reference. Consequently all sharp
profile and color-budget conclusions of LPR1 continue to hold, with
this periodic-reference global remainder conclusion replacing (LPR1.2).

Complete the construction at each fixed alpha BEFORE the outer LSP
limit. Retaining the triples in that additional passage and extracting
the deterministic periods once more gives a limiting original pair
(a_t,k_t^orig) with a_t in U_(P_*) and the same global square budget B.
After removal of the fixed testing channel the exact decomposition is

    k_t^res(w)=a_t(w)-j(w)+r_t(w),
    int |r_t(w)|^2 dmu_c(w)<=B.                         (LPR6.4)

The bounded deterministic -j must remain separate. For P_*=0 this is
within ARE's angular-reference theorem. For P_*>0 it is within the
intended periodic-reference plus square-Dini remainder theorem, subject
to that theorem's independent analytic verification. Full ellipticity
comes from the actual residual kernel, not the individual reference.

Taking a_j=k_j recovers the exact-periodic realization with B=0; an
arbitrary sequence L_j tending to infinity can then be inserted without
changing its hypothesis. Thus the single-period and periodic-reference
window interfaces use one coherent actual-law compactness argument.
