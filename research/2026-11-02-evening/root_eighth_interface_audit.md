# Eighth interface audit: moment completion, chart obstruction, and OU viscosity reduction

Date: 3 November 2026. Auditor: `/root`.
Status: no gap found in the stated auxiliary scopes below. None is a proof or counterexample for the unrestricted target. The fixed research deadline remains 04:09:12 UTC.

## EIA1. Two-cemetery moment completion

Source: `entropy_two_cemetery_moment_completion.md`, blob
`5ff4e90651890ae0ea1c67454246c9ccd6e9ad3d`, TCM1--10.
The complete source was read and the new algebra reconstructed.

For scalar mass and momentum sources q,b and exterior speed M, the signed measures q_+=(q+b/M)/2 and q_-=(q-b/M)/2 solve both cancellation equations exactly. Filling each positive Jordan part backward and each negative part forward gives positive auxiliary laws with source -q_epsilon at velocity epsilon M. Thus BOTH moment equations are conservative, including spatially localized source-time atoms. Integrating the two conservative equations in x gives the raw hinge Hessian [[P,-j],[-j,rho]] with no leftover time correction. Compact support fixes the integration constants.

The negative-velocity moving-CDF calculation was checked separately: along ell(t)=y-M(t-s),
d integral G(x-ell(t))rho_t = integral g(x-ell(t))(M rho+j)dt + integral G(x-ell(t))q.
Hence the nonnegative mixed term is at most m_T+|q|. The positive line gives m_0+|q|. Complete-line domination pays both half-line completions, uniformly in their source time and point. Because the lifted horizontal current is the ACTIVE current, no cemetery--cemetery product is being hidden. The active--cemetery Hessian product contains exactly |v-c| times a bounded threshold/direction factor and is paid by these positive CDF integrals.

The existing FSC synchronized smoothing and inverse-resolvent pushback apply to this new positive moment Hessian. The phase transfer remains -q_+ delta_M-q_- delta_-M. It cancels tests 1 and v only. A compact velocity test eta with eta(+-M)=0 has zero DIRECT cemetery source, but this does not erase its mixed pair work. No convex-entropy sign, original full stable row, or source-cohort identification is supplied.

Verdict: NO_GAP_FOUND in the auxiliary own-chart completion and lift.

## EIA2. Weighted chart-transition obstruction

Source: `trace_weighted_chart_transition_obstruction.md`, blob
`a41ca31af4c20ce93fbf439824f584ea7fc9fa88`, WCO1--6.
The full proof, not merely its matrix example, was reconstructed.

For the rank-one/transverse lemma, in the (n,m) basis the determinant is at least (1+kl)(1+Z_mm), since Z is positive semidefinite. The extra directions have |Z_nm|<=C Z_mm; this bounds the amplified first row. The remaining row is controlled by the positive contraction (Id+N)^(-1). Thus the pointwise lemma itself is sound.

For the synchronized two-atom observation,
A0=diag(1,L), A1=[[3/2,-sqrt(L)/2],[-sqrt(L)/2,3L/2]].
The determinant of Id+A1 is (5+7L)/2 and the transition entry is exactly (1+L)sqrt(L)/(5+7L). Bounded velocities and weights, and even A0<=A1<=2A0, therefore do not bound its Euclidean norm.

For the singular whole-graph realization, Fubini applied to the null support of the Cantor law gives mutual singularity of the two translated spatial components for almost every physical time. Both hinge gradients are continuous everywhere because the marginals are nonatomic. The maps Id+grad H are actual global homeomorphisms by strict convex minimization, not hypothetical formal derivatives.

Writing m_+=m((1-a)r) with 2m_+=m((1+a)r), the two exact increments are
(r/delta+3 delta m_+/2, ar+m_+/2) and (r/delta+2 delta m_+, ar).
The relation m_+>=m(r)/2 and m(r_n)/r_n tending to infinity give limiting quotient at least 1/(4delta). The countable mixture retains compact support, zero mass and momentum sources, ordinary whole-graph structure, and finite pressure. At every fixed component all other supports are separated in a neighborhood of its central point, so their CDF gradients are constant there. Unbounded quotients accumulate at a single image point. This proves the asserted failure of local Lipschitz continuity in ONE example.

Verdict: NO_GAP_FOUND. The dynamics are free streams, without a stable receiving floor. The example refutes the stated abstract transfer shortcut, not the kinetic target.

## EIA3. One-sided viscosity OU transfer

Source: `copy_viscosity_ornstein_uhlenbeck_hitting_transfer.md`, blob
`e4c9dc400ff1cdd2345cc0a583c4d008dc44d89c`, VHO1--6.
The complete envelope, smoothing, and hitting passage was checked.

The inf-convolution lower test has p=d/epsilon. At every receiving mark its increment is no larger than that of the original function at the minimizing base. Therefore the inequality for M^- is in the correct direction. Its drift error is -d^T Ld/epsilon. In the original (y,z) variables,
sigma d^T Ld=(1+sigma)d_y^2+sigma d_y d_z1+|d_z|^2,
which is nonnegative for 0<sigma<2 by completing the square; the remaining coefficient is 1+sigma-sigma^2/4>0.

At fixed epsilon, semiconcavity gives local total variation of the Hessian and hence local L1 integrability of the full stable second-difference operator. Alexandrov lower tests justify the a.e. inequality. For f(a)=Lambda a-(Lambda-lambda)a^+, the exact Jensen error is nonnegative and at most a constant times min(epsilon^-1 |w|^2,L_e delta). Its stable integral tends to zero at fixed epsilon. The linear drift commutator is at most ||L||L_e delta. This explicitly pays, rather than reverses, the concave-extremal mollification inequality.

The approximants stay globally nonnegative. The literal small-mark cutoff process is chosen separately for each smooth approximant; its vanishing C_G zeta^(2-sigma) error is taken before the approximation limit. Uniform fixed-set hitting then gives the claimed lower growth comparison while retaining the actual post-exit receiver. No limiting rough-row process or two-sided homogeneous approximation is assumed.

The AHO exterior tests, compact cutoffs, and one-sign minimum argument use only these one-sided comparisons. The homogeneous kinetic test lift has exactly the claimed time and velocity scaling. Thus the extension to continuous patched-viscosity profiles is valid in AHO's one-active-position geometry.

Verdict: NO_GAP_FOUND. General ancient small-power witnesses still need a homogeneity or dilation-defect argument.

## EIA4. Quantitative weighted Euler-residual theorem

Source: `copy_robust_euler_residual_ou_oscillation.md`, blob
`529cda9dbb6b8eef57bd51ee11650cff5436d89d`, ERF1--7.
The complete proof and both calibrations were read and independently checked.

For p=2gamma the OU Lyapunov inequality outside a structural compact gives
(M^+-B)rho^p<=-(gamma/sigma)rho^p.
At a positive maximum of F-[M+A(rho^p-1)], with
A=2N+2sigma H/gamma, the ACTUAL central value is bounded by N rho^gamma. Substitution contradicts the allowed -H rho^gamma lower bound. This does not incorrectly invoke a maximum principle with a positive zeroth-order coefficient. Applying the same argument to -F gives both exterior envelopes.

The apparently large A is harmless for receiving tails: A(rho^(2gamma)-1)<=C(gamma N+H)rho^beta log rho. Here beta<sigma, so the receiving stable integral is finite. The fixed compact cutoffs produce globally nonnegative G and source O(gamma N+H). One of the two level sets occupies at least half of the fixed starting box, and VHO's genuine hit/exit comparison yields
osc_{rho<=R}F<=C_R(gamma N+H).
The constants can depend on the FIXED R; they are independent of gamma,N,H.

For the absolute residual variant, shifts F+epsilon and -F+epsilon absorb the source in the positive eigenvalue term. If the compact minimum were at least epsilon, the lower exterior comparison would make F-epsilon globally nonnegative; AHO7/VHO5 would force it to vanish. Otherwise normalization produces a fixed compact gap. The resulting O(gamma) hitting contradiction proves the stated norm bound. The weighted theorem does not imply this norm coercivity.

The exact slice identity was checked directly:
(transport U)|_{t=-1}=BF-gamma F/sigma-E_gamma U/sigma.
The source must be controlled on a neighborhood of the slice, rather than by choosing an arbitrary representative of an L-infinity source on one time plane. The revised source explicitly requires the pointwise classical or patched-viscosity sandwich; promotion from an a.e. assertion needs transport/extremal continuity and uniform receiving-tail domination. This precision was read and checked before updating this receipt. In the viscosity version the dilation-time Lipschitz or slice inequality is a separate premise, explicitly retained.

For the escaping weighted-norm calibration, the drift defect is bounded by C gamma exp(-2L)+C/W. Directional derivative bounds and the split at |w|=rho/8 give generator size C rho^(gamma-sigma) where rho>=exp(L/2); below that radius every nonzero receiver has |w|>=c exp(L). With L=1/gamma and W=1/gamma^2 the weighted residual is o(gamma), while every fixed compact profile vanishes. This does not violate the compact oscillation theorem.

Finally the two distinct constant-row forward evolutions from phi and -phi give an explicit averaging obstruction: their mean has zero initial second differences but a nonzero initial time derivative. For small positive times the derivative remains order one while the permitted extremals are order t. Thus a two-sided Pucci sandwich cannot be carried through an unweighted average without paying coefficient/second-difference covariance.

Verdict: NO_GAP_FOUND in ERF's quantitative conditional exclusion. A vanishing weighted Euler residual for the ACTUAL sharp family is not established. This is the remaining extraction obligation, not a consequence of global small-power growth.

## EIA5. Exact logarithmic averaging debt

Source: `copy_logarithmic_orbit_average_exact_defect.md`, blob
`4ebff8be2e946322c5cb44e5eeaeb0e617a14907`, LOA1--5.

Direct differentiation of the toward-anchor orbit gives the displayed positive sigma L, negative sigma B, positive gamma, and contracting source factor exp((gamma-sigma)s). Averaging and rearranging puts the endpoint term on the stated side. The two Pucci integrands are lambda a+(Lambda-lambda)a^+ and Lambda a-(Lambda-lambda)a^+; their exact opposite Jensen discrepancies are the same nonnegative J_L. Its alternative absolute-value and positive/negative cancellation expressions follow algebraically. The actual-row covariance has the correct one-half normalization and is a potentially smaller signed residual, not necessarily J_L.

The weighted endpoint bound is O(N/L). A bounded original source contributes H0/[L(sigma-gamma)]. Applying ERF to the legal sandwich gives precisely the stated compact oscillation bound. The functional rotating-orbit example and the fixed-classical-anchor Taylor decay distinguish a signed time average from a small derivative slice and from compact noncollapse. In particular the large-L limit at fixed classical prelimit cannot be used to preserve its sharp normalized pair.

Verdict: NO_GAP_FOUND in the identity and conditional exclusion. Common-law Jensen/covariance control and noncollapse remain separate unpaid obligations.

## EIA6. Own-chart compact entropy calculus

Source: `entropy_owned_chart_compact_entropy_calculus.md`, final blob
`5697a2620905ca513212dd908f0ba104edf18ed5`, OCC1--8.
Root reconstructed all formulas and independently fetched/read the complete original FPE at
`2e4c173f72fdad9b71a21afb867c032fc7fa156b`, FAT, and the inherited MI at
`eac872ed9584705971170a3f79db6be08550a871`.

Adding the time potential with second derivative beta is necessary for an entropy-source atom even though TCM conserves the first two moments. At positive common smoothing the determinant is
1+rho+P+pi+beta(1+rho).
The two adjugate formulas OCC6 have the correct signs. Smooth eta differences supply a full second velocity gap, while the cumulative source is bounded by A_eta beta. Every term is thus bounded by a multiple of the determinant. This pays uniform Lipschitz compact entropy potentials across the genuine stretched time fibers.

For the active horizontal threshold current, the threshold integral of the active--active first-gap numerator supplies a second gap; the active--cemetery term uses the fixed separation M-R. The time diagonal is bounded by beta rho/J. Therefore the threshold-integrated horizontal variation has bounded BASE density, even though no joint density in threshold is asserted. Bounded chart displacement and the area formula give finite mass. The determinant also supplies automatic active pair pressure, but this particular finite-source consequence was already established more directly by MI1--2. The new pointwise chart-density argument and the entropy chain are not confused with that inherited result.

The product rule is legitimate because c_eta depends only on the two base coordinates. Its mollified gradients converge almost everywhere in those coordinates, and the horizontal variation has bounded base density. The vertical derivative is identically zero, so a singular vertical component causes no missing term. Uniform convergence of c_eta and weak convergence of the current and its ACTUAL boundary identify the distributional limit of the whole work. They do not identify arbitrary separated products.

The exact matrix cancellation is
grad c_eta dot Hhat_a=(G_eta rho_active^<a+rho_eta,total j_active^<a-j_eta,total rho_active^<a)/J.
Its symmetric active pair term has (v-w)^2/(2J) times nu(dv)nu(dw). Thus both endpoint weights and cutoffs occur. The mixed active work contains eta at the cemetery velocity, so it vanishes exactly when eta(+-M)=0. Replacing the active current by the TOTAL current would introduce the additional explicitly displayed terms. Those two currents cannot be interchanged.

FPE's phase source and its postphase convention were checked against the primary repository proof. The final OCC version correctly retains the selected scalar BOUNDED-JUMP whole-graph law; all physical marks in that inherited generator are included. It does not establish an unbounded-tail extension merely by saying full row. The O(h^-2) bound written in OCC is safe but deliberately coarse; a later separate refinement may improve it. No uniform additive constant is concluded.

Verdict: NO_GAP_FOUND in the own-chart normal lift, entropy chain, and exact work identity. An old-chart transition, arbitrary history restriction, pressure/source anchor, or additive-constant source estimate is not furnished by these conclusions.

## EIA7. Energy-to-Jensen interface and its exact limitation

Source: `copy_original_energy_to_ou_jensen_interface.md`, blob
`1af0ff6d69d7823ce2c0ec628114fce1d021feb6`, OEJ1--6.
The full proof and its calibrations were reconstructed.

The Cauchy--Schwarz large-mark estimate has the factor r^(-sigma/2)
against the SAME occupation's original energy. For small marks the
one-sided Hessian upper bound supplies r^(2−sigma). Optimizing those
two terms gives the displayed exponents with denominator 4−sigma.
There is no uniform small-mark estimate from first-increment energy
alone: the two positive ripple profiles have energy tending to zero
and an order-one positive/negative second-difference cancellation.
They are a functional calibration, not actual kinetic solutions.

At a fixed finite annulus, the marked likelihood construction changes
one row to another legally, with the displayed Lp cost exponential in
T r^(−sigma). The capped original energy transfers at that fixed
annulus. Sending r to zero does not preserve those constants. The
annulus-count strong law for two distinct constant stable intensities
also verifies the asserted infinite-small-mark singularity. Neither
this change of measure nor the log-energy factor exp(2gamma s)
constructs one common all-orbit occupation. The compatible scaling
L tending to infinity and gamma L tending to zero leaves both
noncollapse and the common-law defect unpaid.

Verdict: NO_GAP_FOUND in the conditional estimate and obstructions.

## EIA8. Direct logarithmic-age source budget

Source: `entropy_logarithmic_age_source_and_chart_budget.md`, blob
`e66b02c47e844a23d47258155a76a595dac243a4`, LAC1--7.
Root co-derived the size-biased and reverse-source estimates and read
the complete final note and its provenance correction.

With c=1/h, the exact shot-noise second moment gives
E a^2<=m(lambda_0+c). Jensen under the a-size-biased measure gives
E[a log(1+a)]<=lambda_0 log(1+lambda_0+c). Thus the positive source
gain and the complete phase-source variation have the claimed
O(c log c) upper bounds, improving the safe earlier O(c^2) estimate.

The reverse conditional source age is bounded by the reverse
martingale c E[N_T|future]. Doob's L2 inequality and the original
source compensator give an O(c) source expectation. The elementary
relative-entropy bound D_psi(a||gamma)<=psi(a)+gamma then pays
h times the original-source divergence by an absolute constant.
The exact positive/negative phase-source decomposition retains the
non-source Bregman dissipation with its correct sign; the displayed
identity does not discard it.

The inherited JRS entrance-atom result already isolates a stronger
leading-log gate. LAC correctly presents its new content as direct
constants and the improved own-chart budget, not the first discovery
of that gate. The improved chart budget still leaves h beta of order
log c, so it is not an additive-constant closure.

Verdict: NO_GAP_FOUND in the direct budgets and exact reduction.

## EIA9. Marked normal-current boundary cohorts

Source: `trace_marked_boundary_source_cohorts.md`, blob
`0325d2704a3f9c2f89f6586777a972517c3617e2`, MBC1--8.
The full construction was read. Root independently opened the primary
Paolini--Stepanov paper, `Decomposition of acyclic normal currents in a
metric space`, at https://cvgmt.sns.it/media/doc/paper/1162/paoste12-acycl.pdf
and checked Proposition 3.8, Definition 4.4, Lemma 4.16 and Theorem 5.1.

For div T=S−D the mass-additive acyclic arc decomposition has source
start measure S−(S wedge D) and sink end measure D−(S wedge D).
The original gross source marks are retained by disintegrating at
that start measure, with the surviving Radon--Nikodym factor. A bounded
birth-mark selector consequently gives an actual positive normal
subcurrent and exact selected birth mass. The decomposition alone
does not give the original stochastic post-source continuation.

Original downward source marks have v_post<a<v_pre=u(t,x), whereas
the ordinary decay sink has u<a. Their joint marked projections are
therefore mutually singular, including on the common chart. The
linear-age downward source has no cancellation with that decay sink.
The nonlinear receiving-log inequality retains the exact threshold
straddling length, original Bregman costs and true localization faces;
it is not an unweighted count of every source event.

Truncating the ORIGINAL source density q with respect to the fixed
active law gives chart density at most K rho_nu/J. The omitted mass
is its original integrable tail, so the limiting source is uniformly
integrable. OIW below strengthens this to domination by the active
chart measure, without assuming regularity of the Borel velocity graph.

Verdict: NO_GAP_FOUND in marked geometric cohort selection; original
source-future identification remains a separate obligation.

## EIA10. Inactive work and critical physical time

Source: `trace_owned_chart_inactive_entropy_work.md`, blob
`bdd85471c4300dd2c8ba67adf9dfc1a0182111c6`, OIW1--8.
Root derived the first Jacobian and critical-time refinement, and read
the complete final note. The independent entropy audit is separate.

The original phase mark is retained before observation. Its joint
limit has z=G(y) and the original marginal nu; this preserves a BOREL
graph v=u(z), without a false closed-graph weak-limit argument. Hence
the limiting phase law is m(y)dy delta_(u(G(y))), with 0<=m<=1 and
partial_1 tau>=m.

The exact first Jacobian Jac(tau_n,c_eta,n)=rho_eta,n/J_n passes in
distributional divergence form through uniform Lipschitz convergence.
The source cofactor cancels here. The time projection of the ENTIRE
normal current passes by its product rule and actual boundary,
giving grad tau dot H=m 1_(u<a). The horizontal base bound makes the
limiting products unambiguous.

On m>0 and eta(u)=0, the first Jacobian makes grad c_eta parallel to
the nonzero grad tau. On the inactive side u>a its current work is
therefore zero, including points with det DG=0. On m=0 and
|grad tau|>0 the same proof works for every compact eta. The only
unhandled zero-density work is on Z_tau={grad tau=0}. The original
source truncation proves P<<m dy da, so births do not start there.
It does not prevent later entry into Z_tau or into the active side.
In particular it supplies no weak-Sard or immediate nondeparture
theorem; the inherited CCV countertest prevents that shortcut.

Verdict: NO_GAP_FOUND in the exact zero-work restrictions and source
support. Critical-time work and the actual-future bridge remain open.

## EIA11. Actual positive martingale and pure terminal cohort tilts

Sources: `entropy_linear_age_martingale_tilt_chart.md`, blob
`40de10f98b32229ca3356010845e08fc4632d8e8` (LMT1--7), and
`copy_terminal_pure_source_cohort_tilt.md` (PCT1--7; final audited
version recorded in the source index). Root co-derived the integrating
factor and distinguished-flag laws and read their complete proofs.

For LMT, L_t=kappa T_h+C−lambda_0 kappa has differential
c kappa(dN−lambda_0 dt) and a positive floor. Its terminal value thus
defines a genuine positive path martingale density. Optional marked
compensation gives the actual history row K+c kappa j_A/L_pre and
its ordinary conditional projection K+c kappa j_A/B. The latter is
not asserted to define an unmarked Markov process. The extra phase
source has zero mass and momentum exactly because the source marks
have zero first moment.

Expanding L_b as its initial-age branch, positive background and sum
over ACTUAL source events gives a second, distinguished-source
representation. At the distinguished source the density is already
past measurable, so its future is exactly the original selected
future. Revealing the born flag yields the stated pre-birth extra row
c kappa j_A/D(t), with at most one distinguished jump and the exact
born marginal kappa a_h mu. This is not the independent repeated
extra-coloring construction, whose future would remain tilted.

For PCT the background D(t)=lambda_0(kappa_b−kappa_t) vanishes at b.
The terminal density is precisely the positive sum over source
events, so the final marginal is the pure restarted recent cohort.
The infinite integrated conditional pre-birth hazard forces that ONE
distinguished event; it does not create an exploding process. The
direct path-density construction already pays existence even though
its enhanced row lacks a uniform bound near b.

Actual source-by-source conditional moment estimates avoid the false
power-of-c loss from a bare Holder estimate. This is an application
of an inherited compensation mechanism, not a new moment method.
The full raw normal-current/compact-entropy interface is proved
separately in RCC and independently audited by trace_geometry.

Verdict: NO_GAP_FOUND in the actual laws, original marked futures,
moment conservation and source budgets. Neither a normal geometric
born subcurrent nor the logarithmic source gate is identified merely
by these path-law identities. The already audited IMS example rules
out a purely geometric dominated-lifting shortcut even for an
injective convex Minty map.

## EIA12. Uniform short-slab H1 and whole-work passage

Source: `trace_short_slab_stretched_entropy_h1.md`, blob
`6ac0e7170465ee5a95de30169f5479c95cf99362`, HST1--6.
Root suggested the unbounded-velocity obstruction, read the complete
proof, and independently checked the replacement estimate.

For |G_eta|<=C_eta beta, the only unbounded adjugate term has squared
integral integral G_eta^2 j^2/J <=C_eta integral beta P. The latter
is uniformly finite because beta has bounded total mass and the actual
source-conditioned second velocity moment is uniformly bounded.
The example rho=1,P=beta,j=sqrt(beta) correctly excludes a uniform
pointwise estimate from those moment inequalities alone.

The original-row full vertical threshold integral is bounded by a
constant times rho, so after the chart push its BASE variation is
bounded as well. Each source contribution is at most Cc rho_nu because
the actual phase weight B has a positive floor. The source and the
genuine time-cutoff term therefore have uniformly bounded chart base
density where beta=c. The other two localization terms use the full
current bound. No sharp endpoint face is silently omitted: the smooth
time cutoff replaces it with its displayed signed derivative term.

Uniform H1 gives strong L2 potentials. The current and its full
boundary have uniformly bounded base densities, which pay products
with the strong L2 errors and with continuous approximations to the
limiting Sobolev potential. This passes the WHOLE work through the
normal-current product rule. It does not multiply two weak gradients
or identify the separated source and pressure limits.

Verdict: NO_GAP_FOUND under the stated smooth interior localization.
The normalized-time and limiting velocity-graph questions require
their own statements; they are not consequences of HST's H1 bound.

## EIA13. Exact pure-cohort likelihood and ballistic test class

Source: `copy_pure_cohort_likelihood_and_ballistic_transfer.md`, final
blob `239c508d0cffbe2ac68c96eef6e21a68cfe696ff`, CBT1--6.
Root read the full likelihood/coupling proof and the corrected clipped-
fidelity qualification; the separate trace audit checks the same version.

Conditioning the Poisson count on its tilted weight gives exactly
1+Poisson(lambda_A ell h). The inequalities N<=S<=exp(ell)N yield
the stated logarithmic entropy, Lp cost and, for small h, exact total
variation exp(−lambda_A ell h). The elementary inequality
N R<=R+(N−1)_+ pays the bounded-error transfer epsilon/h+O(h).
An actual source subinterval of length epsilon/lambda_A verifies its
sharp dependence when epsilon is much smaller than h.

The distinguished source has its original future and an original
pre-source law conditional on its deterministic time. Applying the
actual upper-row maximal estimate on those TWO chronological pieces
pays the ballistic coupling with C h delta^(−sigma) error; it does
not freeze a responding row. Changing variables from the source time
to y=(theta−r)w_1 gives the stated endpoint density and |w_1| Jacobian.
The coupling's valid Borel conclusion uses the eroded receiving set.
An h-dependent positive-volume set may have empty erosion, so this is
not a Krylov--Safonov Borel hitting theorem.

Clipping both fidelity errors at one preserves the triangle-inequality
separation estimate: if either untruncated error exceeds one the
clipped right side already exceeds the required separation. The
transfer therefore applies legally, with its O(h) term retained.
The alpha/h versus alpha log(1/h) comparison diagnoses that particular
pointwise argument; it says nothing against a separately paid average
over actual slab starts.

Verdict: NO_GAP_FOUND in the actual-law likelihood, coupling and stated
test class. The source-sensitive contraction remains open.


