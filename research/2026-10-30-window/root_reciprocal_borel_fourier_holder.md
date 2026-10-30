# Reciprocal pullbacks of the full bounded-digit Fourier class: all-order local Holder regularity

Date: 2026-10-30. Author: `/root`.
Status: complete proper-class candidate, author reconstructed; independent
analytic and original-classical audits PENDING. The unrestricted target is
unchanged and is not claimed resolved.

## RBF0. New mechanism and exact inherited sources

The comparison here is in characteristic functions on fixed smooth tests.
It needs neither path-law equivalence nor a bounded relative entropy.
The error vanishes in the INNER original sharp-law blowup before the
outer alpha limit. It does not prove a spatial density for an arbitrary
fixed nonzero perturbation.

Sources read: BCS `../2026-10-29-window/trace_bounded_copy_spectrum_uniform_occupation.md`
(9787c61555d466c8384379df896b0bb8ee569412), with root audit
ccc89d14cc8716f0b19aa7a1868821e4ca79b5ec; SCH
`../2026-10-29-window/trace_sparse_spectrum_holder_class.md`
(58f34d7791c9500987326f5bbebd7ad78efa8765), especially SCH3--6;
RSH `../2026-10-29-window/root_reciprocal_sparse_local_holder.md`
(0068a879fb27a210bcb8cea35635da2ae98b4b0f); BCR
`../2026-10-29-window/coupling_borel_clock_reciprocal_holder_realization.md`
(410ff5f5412a4c820db4fed9a6b8d607264bded4); RCG
`../2026-10-29-window/coupling_reciprocal_clock_generator.md`
(eb05e2790378d92ae58269a5194d84d2825a52e3), RCG1--4.
The BCR and RSH hashes above were verified against the exact local and
retrieved source bytes. PEA's scalar phase-occupation consequence is used
only at the BCR2 scope. Original STF/STE/DSC/OCM/OLU/TFS inputs remain at
the exact hashes and scopes recorded in SCH/RSH.

The standalone analytic derivation is `current_lower_order_fourier_comparison.md`
(LFC). Sections RBF2--3 below give the needed calculation explicitly, so
the mathematical interface can be audited before that source is frozen.

## RBF1. The precise supplied global class

Work in d=1, fix 0<sigma<2, a0>epsilon>0, D>=1, and choose a finite odd
B large enough for BCS with these data. Let J=(v_-,v_+) be a bounded
positive interval compactly inside (0,1), and let J1 be compactly inside J.
Fix smooth positive bounded g(v), with a fixed positive lower bound and
bounded derivatives, and a smooth cutoff 0<=chi<=1 supported in a compact
positive interval. Require g(v)=v^(1+2sigma) and chi(v)=1 on a neighborhood
of the closure of J. These fixed functions are supplied class data.

For one kappa>0, let Gamma_(s,z) be a jointly measurable finite complex
measure on frequency pairs (n,m), with exactly BCS1's convention, satisfying

    ||Gamma_(s,z)||_TV<=epsilon,
    Gamma_(s,-z)=Gamma_(s,z),
    Gamma_(s,z)(-A)=conjugate(Gamma_(s,z)(A)),
    supp Gamma_(s,z) subset
       {(kappa k,m): k in Z, ell_B(k)<=D, m in R}.       (RBF1.1)

There is NO continuity, Sobolev condition, radial-window restriction,
common-profile condition, or finite Fourier-support condition on these
measures. Their dependence on the clock s and on the mark z is Borel.
They may be extended by zero at unused original spatial clock values.

Assume that a supplied GLOBAL extension of the original multiplier is

    k_ext(t,x,v,w)=g(v){a0+chi(v)
       integral exp(i[n t+m/v]) Gamma_(x,-w/v^2)(dn dm)}. (RBF1.2)

The perturbation is defined as zero where chi=0, before dividing by v.
Its real-valuedness, increment evenness and positive stable bounds follow
from (RBF1.1). The extension agrees with the original equation coefficient
for almost every base and mark. The authoritative receiving strip, bounded
source and original classical convention are retained. Reflected/time-
reversed versions used in the backward martingale convention are also
allowed, as in RSH: the frequency reflection and arbitrary clock dependence
preserve (RBF1.1).

CLAIM RBF: there exist gamma in (0,1) and C<infinity such that

    ||f||_(C^gamma((1/2,1) x (-1/2,1/2) x J1))
      <= C[||f||_(L_infinity(Domain))+||h||_(L_infinity(Q))]. (RBF1.3)

Constants depend only on the fixed sigma,a0,epsilon,D,B,g,chi,cone margins,
not on kappa, Gamma, its clock/mark variation, or its velocity frequencies.
In particular no additional distance from original t=1 appears.

This includes arbitrary bounded even annular profiles, even different
profiles at different shells, in the raw reciprocal class at EVERY order.
It also includes nonshell BCS principal activity. The supplied reciprocal
global Fourier representation remains a genuine additional hypothesis.

## RBF2. The exact reciprocal plane-wave defect is lower order

Before an original positive-velocity cone exit use position clock s=X_t,
reciprocal velocity R=1/V, and new position Y=t, so Y'=R. Write r=1/v.
On the live cone the linearized principal row is EXACTLY

    a(s,y,r,z)=a0+integral exp(i[n y+m r]) Gamma_(s,z)(dn dm). (RBF2.1)

Indeed RCG4 gives a_lin=r^(1+2sigma) k_ext(y,s,1/r,-z/r^2), and the
factors cancel because g(1/r)=r^(-1-2sigma). There is no hidden cutoff
or multiplier left on the live cone, since chi=1 there.

The exact reciprocal jump map in the linear mark z=-r^2 w is

    psi_r(z)=r z/(r-z).

The generator is paired in the ORIGINAL even mark before changing
variables. For small |z| it differs from z by O_K(z^2), uniformly for
r in the fixed reciprocal cone K. The exceptional pole z=r has zero
mark measure. Large original marks have finite intensity and a bounded
test pays them, including the pole. RCG2 proves that this paired generator
is exactly the reciprocal PV generator; its non-even drift is retained.

Applying RCG4 to the bounded plane wave exp(i eta r) gives

    |(L_rec-L_a)exp(i eta r)|
       <= C_K[1+|eta|^(sigma/2)].                     (RBF2.2)

One can reconstruct the estimate directly before any change of measures:
the difference in the receiving test values is at most
min(2,C_K |eta| |z|^2), and its stable radial integral is bounded by
C_K |eta|^(sigma/2); the remaining marks cost C_K. No difference,
derivative or modulus of Gamma in its MARK argument occurs. This is why
arbitrary raw profiles are permitted.

Under a kinetic/Galilean reciprocal normalization of physical scale ell,
time scales by ell^sigma and velocity by ell. Therefore the normalized
remainder satisfies, on every live pre-exit base,

    |B_ell exp(i eta r')|
      <= C_K[ell^sigma+ell^(sigma/2)|eta|^(sigma/2)].   (RBF2.3)

The same bound holds after any principal-mark truncation, with the SAME
constant. It is a test-generator statement, not a path total-variation
bound and not a comparison of forward generators on arbitrary products.

## RBF3. Fourier contraction compares the two actual laws

On a fixed normalized horizon [0,T], let Q be the normalized reciprocal
prefix, appended with the exact target law a after its cone exit. Retain
the actual exit jump and its reciprocal overshoot. After the append time
the remainder is zero, while the principal coefficient remains the ONE
deterministic BCS coefficient (RBF2.1). Before the exit, (RBF2.3) holds.
The remainder may thus be predictable/history-dependent; its bound is
uniform. Let P be the BCS target law from the same initial probability.

For f_Q(t,xi,eta)=E_Q exp(i[xi Y_t+eta R_t]), use the free backward
plane wave, eta_u=eta+(t-u)xi, and

    P0(u,t)=exp[-a0 c_sigma integral_u^t |eta_l|^sigma dl].

Transport cancels exactly. The bounded test's remaining generator is
integrable uniformly on the finite horizon, so localization and bounded
convergence give

    f_Q=f_free-T_Gamma f_Q+E_ell,
    f_P=f_free-T_Gamma f_P.                           (RBF3.1)

The same principal Fourier operator occurs in both identities because
the coefficient a is not selected from the actual path or initial tag.
Its BCS2 norm on bounded functions of (t,xi,eta) is

    ||T_Gamma||<=q=epsilon/a0<1.                     (RBF3.2)

It includes all frequencies and all marks. The exact accepted frequency
shift is (xi,eta_u)->(xi+n,eta_u+m), as in the corrected BCS convention.

The remainder in (RBF3.1) obeys

    |E_ell|<=C integral_0^t P0(u,t)
            [ell^sigma+ell^(sigma/2)|eta_u|^(sigma/2)]du.

Since integral P0 |eta_u|^sigma du <=1/(a0 c_sigma), Cauchy--Schwarz
against P0 du bounds integral P0 |eta_u|^(sigma/2)du by
sqrt(T/(a0 c_sigma)). Thus

    sup_(t<=T,xi,eta)|f_Q-f_P|
        <= C_T ell^(sigma/2)/(1-q),  0<ell<=1.        (RBF3.3)

No moment of the receiving overshoot is needed for this bounded-plane
identity. The actual reciprocal prefix exists by transformation of an
original law; the post-exit target is supplied by BCS. The comparison
does not assume uniqueness of the reciprocal law.

There is a minor receiving-test interface here. A reciprocal plane wave
composed with original velocity is exp(i eta/(ell v)), which need not
be smooth at v=0. Approximate it by bounded smooth receiving tests,
changing it only on |v|<1/N and keeping its exact values on the live
departure cone. From a departure velocity in that cone, marks landing
in |v+w|<1/N have uniformly O(1/N) rate because their distance from zero
is bounded below. The actual exit jump lands at v=0 with probability
zero. These facts and bounded convergence pass stopped Dynkin, including
the exit value. Thus no global smoothness of that composed test is assumed.

For each fixed smooth compact spatial-time test phi(u,y), Fourier inversion
at eta=0 gives

    |E_Q integral phi(u,Y_u)du-E_P integral phi(u,Y_u)du|
      <= C_T ell^(sigma/2) integral ||hat phi(u,.)||_L1 du. (RBF3.4)

This error is test-dependent. No uniform estimate for all bounded tests
is asserted. In particular (RBF3.3) does not imply spatial density for
fixed ell, and is compatible with singular reciprocal path laws.

## RBF4. Original finite-mark laws and the original PDE are preserved

Here is the original-classical interface for the FULL measure class.
Do NOT truncate Fourier frequencies, and do NOT invoke a geometric-shell
tail. For delta>0 put

    Gamma^delta_(s,z)=1_(|z|>=delta) Gamma_(s,z),

and form k_ext^delta by (RBF1.2). On the support of chi, |v|>=v_*>0.
Thus the ratio k_ext^delta/(a0 g) differs from one only for physical
marks |w|>=delta v_*^2. The ratio stays in [1-epsilon/a0,1+epsilon/a0].
This is a state-uniform FINITE-rate change from the scalar reference
k_base=a0g(v).

BCR2 constructs a conservative scalar reference law from every initial
probability. It fits PEA with one-dimensional factors b=a0g and c=1,
so its phase occupation is absolutely continuous, including after either
initial tag. The bounded positive finite-rate likelihood is a true
strictly positive martingale. BCR3's proof therefore gives an exact
original law for k_ext^delta, and equivalence pays every joint phase-time
null set. Its jump drift correction is zero by ORIGINAL increment
evenness. All original stable bounds and initial tagged probabilities
are unchanged. The likelihood bounds need not be uniform in delta.

The omitted principal marks correspond, where chi is nonzero, to
|w|<delta v^2. On any stopped compact original velocity region the C2
centered test estimate and ||Gamma||_TV<=epsilon give

    |(L_k-L_(k^delta))g_j|
           <= C_j ||partial_vv g_j||infinity delta^(2-sigma). (RBF4.1)

No Fourier-frequency tail or clock supremum enters this bound. For each
original normalized classical prelimit, choose delta_j so small that its
individual debit is at most 1/j. This choice may depend on its Hessian
and scale. Keep the original source and full receiving-tail cutoff error
as in OCM. Phase occupation AC of the finite-mark law pays the a.e. PDE
and supplied-extension agreement. The standard stopped classical test,
actual exit overshoot, stable beta moment and square uniform integrability
then realize the exact fixed-alpha sharp limit as in BCR4/RSH4.

The corresponding principal coefficient is exactly a^delta, obtained
by setting Gamma=0 only on |z|<delta. It retains the full BCS class with
identical constants. Equations RBF2--3 hold uniformly in delta. Existence
of the full untruncated arbitrary-Borel original martingale problem is
neither asserted nor needed.

## RBF5. Exact clock geometry gives a weak conditional occupation bound

Use RSH3's original kinetic normalization at a physical scale ell:

    t=t0+ell^sigma u,
    x=x0+v0 ell^sigma u+ell^(1+sigma)y,
    v=v0+ell z,

with v0 in a fixed compact part of J and the normalized initial phase in
the small entry box. Condition on any nonnegative past weight of positive
expectation, possibly involving the tag and retained controls. The actual
finite-mark original coefficient remains the prescribed state coefficient.
All estimates below are independent of the event probability.

The reciprocal normalized time/position coordinates satisfy exactly

    u'=v0 u+ell y,       y'=-y/v0,       |Jacobian|=1.  (RBF5.1)

The initial reciprocal clock u'_0=ell y0 may be random. Disintegrate
it and the initial tagged state. For ell small, the original buffered
window J_tau=[tau/2,tau], |y|<1 maps into one fixed reciprocal buffered
strip J'=[v_-tau/4,2v_+tau], a positive distance after every initial
u'_0. BCS applies from every conditional initial probability, uniformly;
mixing the target densities preserves their L2 bound by Jensen.

For a nonnegative phi in C_c^infinity(J_tau x (-1,1)), its image is

    phi'(u',y')=phi(u'/v0+ell y',-v0 y').               (RBF5.2)

These functions have common compact support and uniformly bounded first
two y' derivatives when ell is small and v0 stays in its fixed compact
interval. In dimension one their spatial Fourier L1 norms, integrated
in u', are therefore bounded by C_phi, uniformly in ell and v0.
For example, bound |hat phi'| by its L1 norm for |xi|<=1 and by
|xi|^-2 ||partial_y'y' phi'||_L1 otherwise.

On the positive prefix, du=R du' and R<=1/v_-. Nonnegativity permits
upper-bounding its weighted occupation by (1/v_-) times the FULL pasted
reciprocal occupation of phi'. Apply RBF3.4, the target L2 estimate,
and the unit Jacobian. The original stable maximal bound pays the cone
exit probability by C_tau ell^sigma. Consequently

    E_original integral_(J_tau) phi(u,y_u)du
      <= C_tau ||phi||_L2
          +C_phi ell^(sigma/2)
          +C_tau ||phi||infinity ell^sigma.            (RBF5.3)

This is a fixed-smooth-test error, not RSH's stronger bounded-test
Pinsker estimate. That difference causes no loss at the limiting step
actually used next. The conditional error is uniform over the initial
entry box and over the finite principal-mark cutoff.

## RBF6. Inner limit, outer tag limit, and exact conclusion

Assume (RBF1.3) fails. Apply exactly the inherited same-time sharp failure,
temporal extension and two-anchor machinery used in RSH4, keeping centers
in J1. In each fixed-alpha INNER sequence, the original blowup scales
r_j tend to zero. Use the original finite-mark laws and source payment
in RBF4, not a selector from a limiting Pucci inequality.

For every fixed normalized restart, center and kinetic scale r>0 with
entry phase in a small box, the corresponding physical scale is
ell_j=r_j r. Apply RBF5.3. For each fixed nonnegative smooth compact test
and bounded continuous past-cylinder weight, its error tends to zero.
Weak tagged path/control convergence therefore gives

    integral phi dmu_W <= C_tau ||phi||_L2.            (RBF6.1)

This suffices to identify local spatial occupation with an L2 density.
One precise argument: smooth tests form a dense subspace of L2 on the
open cylinder, and (RBF6.1), applied to positive and negative parts via
smooth positive approximation, makes the measure functional bounded
on that subspace. Riesz representation gives an L2 function; equality
as distributions identifies it with the finite occupation measure.
Alternatively use the usual dual variational characterization restricted
to smooth tests. It is unnecessary that C_phi be bounded in terms of
||phi||infinity; phi was fixed BEFORE passing to the limit.

The constants in (RBF6.1) are independent of the conditioned past event.
Approximate arbitrary positive past events by bounded continuous past-
cylinder weights with slightly enlarged entry support, as in SCH3/RSH4.
Lower semicontinuity then retains the same local conditional L2 bound.
No uncountable diagonal subsequence or limiting Fourier representation
is asserted. This property is closed through the subsequent OUTER
alpha->0 limit by the same dual argument.

The original sharp law still has both spatial anchors, the true unclipped
martingale, the quantitative sharp modulus, O(alpha) deficit/source and
energy, and the stable bounds. OLU supplies a nontrivial immutable spatial
tag in that outer actual law. RSH5/SCH4's buffered spatial density-cylinder
argument applies using precisely the local entry-box conditional L2
property just proved: one tag has positive-Lebesgue-measure spatial
occupation; a density point, tagged full support, stable confinement and
Cauchy--Schwarz force the opposite tag to visit that same set. This
contradicts the immutable tag and proves (RBF1.3).

The original blowup and backward laws supply the original final-time
geometry, exactly as in RSH. We have not replaced original t=1 by an
unproved inflow boundary condition after the coordinate swap.

## RBF7. Scope and relation to the previous frontier

The new input is the lower-order plane-wave comparison amplified by a
genuine Fourier contraction. A generic small smooth-test generator error
does NOT have this consequence; BCS's bounded Fourier variation below
a0 supplies the inversion step. The bounded-digit spatial support is
needed for the target occupation L2 theorem, although not for the bare
characteristic comparison.

This removes the common H^(sigma/2) profile, mark smoothing, countable-reset
and entropy assumptions from the supplied reciprocal BCS pullback class.
It includes raw annular shells for 1<=sigma<2, where the saved actual
reciprocal path-law singularity results remain entirely compatible.
OCA supplies a separate direct classical Cauchy/outflow proof under its
local-cone hypotheses; it should not be erased when this global-class
proof is checked.

The unrestricted target permits kernels without any such reciprocal
Fourier representation or complexity bound. Neither this theorem nor
the analytic comparison lemma supplies one for an arbitrary measurable
kernel. The exact full target remains unresolved.
