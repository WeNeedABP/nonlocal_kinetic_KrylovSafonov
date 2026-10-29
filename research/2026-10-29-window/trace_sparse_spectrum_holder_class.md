# Classical Holder regularity for a scaling-closed sparse spatial Fourier class

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: complete proper-class theorem candidate; author reconstructed,
independent audit requested. The original unrestricted target is unchanged
and is NOT resolved by the extra coefficient hypotheses below.

The new analytic input is BCS,
`trace_bounded_copy_spectrum_uniform_occupation.md`, frozen
`9787c61555d466c8384379df896b0bb8ee569412`. Its uniform spatial L2
estimate is applied to ORIGINAL classical coefficients before either law
limit. No sparse Fourier representation of a relaxed limiting control
is asserted. This distinction is essential.

Exact inherited sources read in full for this interface:

* STF, `../../same_time_sharp_failure_profiles_20261027a.md`,
  `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`.
* STE, `../../sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
  `a1de247bcedcfc1a67087f94cacc7252ab3a76b2`.
* DSC, `../../direct_same_time_contact_overlap_reduction_20261027a.md`,
  `05030514477db8193b9b0181d14d1831ad114ec6`, only DSC1--3.
  Its later unrestricted TVA realization is NOT used here.
* OCM, `../2026-10-28-window/original_classical_row_budget_martingale_realization.md`,
  `068d2fd8522ac6671baa878b2fabea2983697aa6`, OCM2--6 and OCM8--9.
  Its row-budget assumptions and row-constraint closure are not needed.
* CWH, `../2026-10-28-window/entropy_approximation_channel_window_holder.md`,
  `18fe82f66df4f23ec3d89ec16fe0f724f7fa3a04`, especially the original-
  classical realization and two successive conditional-estimate limits.
* UCE, `../2026-10-28-window/uniform_conditional_entropy_closure.md`,
  `c62c68e07c0ff1aea103ba2bf5902daa6be474ae`.
* RCE, `../2026-10-28-window/entropy_approximation_restart_entropy_communication.md`,
  `192cc2f995bf99323b666e823bfb47d3a65cb758`.
* OLU, `binary_original_law_spatial_tag_upgrade.md`,
  `dff516979027fa63cb85d0d789f7e5fd17514f06`, and its independent
  `root_original_tag_and_first_source_audit.md`.
* TFS, `../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`,
  `4485189182ba4780faeb435e6d169f94bf32ab90`, for actual tagged full
  phase support at every positive deterministic time.

The conditional closure and spatial communication modification are proved
below, rather than assuming phase-density entropy from a spatial estimate.

## SCH1. Precise coefficient hypothesis and conclusion

Work in d=1, put sigma=2s in (0,2), and fix a0>epsilon>0 and D>=1.
Choose a finite odd B satisfying BCS6.2 for these parameters. For each
original kernel assume that one number kappa>0 and one SUPPLIED jointly
measurable family Gamma_(t,w) give a GLOBAL extension

    k_ext(t,x,v,w)=a0+int exp(i(nx+mv))Gamma_(t,w)(dn dm),
    ||Gamma_(t,w)||_TV<=epsilon,
    supp Gamma_(t,w) subset
          {(kappa k,m):ell_B(k)<=D, k in Z, m in R}.    (SCH1.1)

The reality and increment-even conditions are exactly BCS1. At the
original equation bases, this extension agrees, for almost every base
and increment, with K(t,x,v,v+w)|w|^(1+sigma). It is defined for every
real phase point and all original physical times in [0,1]. It may be
extended by Gamma=0 at additional times when convenient.

The global extension is part of the hypothesis. One cannot replace a
kernel by a constant on an arbitrary PHASE base set while preserving
SCH1.1. In particular a merely local Fourier description with no supplied
global extension is not claimed to meet this theorem's premise.

Then there exist gamma_*>0 and C_*<infinity depending only on
(sigma,a0,epsilon,D,B), not on kappa, the Fourier measures, their
velocity frequencies, or their time/mark variation, such that every
bounded classical solution in the exact authoritative geometry obeys

    ||f||_(C^(gamma_*)((1/2,1) times B_(1/2) times B_(1/2)))
       <=C_* [||f||_(L_infinity(Domain))
                          +||h||_(L_infinity(Q))].     (SCH1.2)

Here Domain=[0,1] times B_1 times R is the full receiving strip, Q is
the original equation cylinder, and the Holder norm is Euclidean.
One may reduce gamma_* to lie in (0,1). These are qualitative structural
constants. The ellipticity interval supplied by SCH1.1 is
[a0-epsilon,a0+epsilon]. No relation to a smaller supplied interval
is needed; applying this larger valid interval only changes constants.

## SCH2. Exact invariances of the original coefficient class

Under a kinetic/Galilean change

    t=t0+r^sigma u,
    x=x0+r^(1+sigma)y+r^sigma u v0,
    v=v0+r z,
    w=r w',

the Fourier term (n,m) becomes

    exp(i[n x0+n r^sigma u v0+m v0])
                          exp(i[r^(1+sigma)n y+r m z]).

Push forward Gamma_(t,rw') by (n,m)->(r^(1+sigma)n,r m) and multiply
by the unit phase in front. Its total variation does not increase,
its spatial lattice factor is kappa'=r^(1+sigma)kappa, and ell_B
and D are unchanged. Reality and mark evenness persist. Position
reflection changes n to -n, which also preserves the class. Arbitrary
time restriction, reversal for the backward law, and translation are
allowed because Gamma has no regularity requirement in time.

Consequently the original normalized classical failure coefficients
remain in SCH1.1 with the SAME structural data. BCS was proved
uniformly over all kappa>0 precisely to pay this change.

## SCH3. Buffered conditional spatial L2 and its weak-law closure

Fix a structural normalized horizon tau>0 and J_tau=[tau/2,tau].
Call an actual law conditionally bounded in spatial L2 if for every
deterministic restart s, scale r>0, phase center (x_c,v_c), with
s+tau r^sigma inside its horizon, and every nonnegative bounded
past weight W with E W>0, the normalized conditional spatial occupation

    E[W int_(J_tau) delta_(Y_u) du]/E W,
    Y_u=(X_(s+r^sigma u)-x_c-r^sigma u v_c)/r^(1+sigma),

has a density rho_W with

    int_(J_tau) int_R rho_W(u,y)^2 dydu<=H_tau.          (SCH3.1)

The constant is independent of event rarity, scale and center. Requiring
the normalized initial phase to lie in a fixed compact box would suffice
for communication, but BCS in fact gives the stronger displayed form.
Indeed conditioning at a deterministic time changes only the initial
law, not the original state-dependent future coefficient. BCS applies
from every initial probability, after SCH2's normalization. This also
holds for past weights involving retained original controls or jump
coins: future martingale characteristics are unchanged, and BCS's exact
characteristic identity applies to every actual law with those coefficients.

This property is closed under joint tagged path/control weak limits
with the usual stable bounds. Here is the proof at the precise scope
needed below. For a bounded continuous past-cylinder weight W, including
the initial tag and any retained control-prefix coordinates, use the
same functional W_n on the convergent laws. Fixed deterministic phase
evaluations are almost surely continuous because stable characteristics
have no fixed-time jump atoms; control-prefix restrictions have no atom
at their endpoint. Thus E W_n->E W, and normalized weighted position
occupations on J_tau converge weakly. Position paths are continuous,
so the time integral presents no additional trace issue.

On finite positive spacetime measures, the functional

    F(mu)=int rho^2 if mu=rho du dy, and +infinity otherwise,
    F(mu)=sup_(phi in C_c)[2 int phi dmu-int phi^2 du dy]

is weakly lower semicontinuous. Therefore SCH3.1 passes to the limit
for every such W. For an arbitrary positive past event E, approximate
1_E in L1 of the LIMIT past law by bounded continuous past-cylinder
functions between zero and one. Their normalized future occupations
converge in total variation to the conditional occupation given E.
Another lower-semicontinuity passage proves the same H_tau. Bounded
past weights follow by the identical approximation or randomization.

The division by P(E) occurs only in approximation convergence for one
fixed event. It does not enter H_tau. The past sigma field is the
completed tagged-phase past, optionally with the retained relaxed
control past, exactly as in UCE1--3. No assertion concerns an additional
unretained hidden variable. Fixed restart/scale parameters are arbitrary;
the same already chosen path subsequence proves the property for each
choice separately, so no uncountable diagonal subsequence is used.

The argument can be repeated for a second weak limit. It needs only
the occupation estimate and actual stable compactness, not a limiting
Fourier representation or uniqueness of the limiting martingale problem.

## SCH4. Spatial L2 after restart forbids an immutable spatial tag

Suppose an actual conservative uniformly stable kinetic law has SCH3.1
and an initial bit I with both values of positive probability. Assume

    I=chi(t,X_t) for dt times law-almost every point,
    chi Borel and taking values in {0,1}.                (SCH4.1)

Choose tau small enough, structurally, that every conditional normalized
law started with |Y_0|,|V'_0|<1/4 has

    P(sup_(u<=tau)|V'_u-V'_0|>1/4)<=1/4,
    tau<=1/2.

This is the stable maximal-increment estimate used in RCE3. On the
complement |V'_u|<=1/2 and |Y_u|<=1/2 for all u<=tau. Hence

    E int_(J_tau) 1_(|Y_u|<1) du >=3tau/8.              (SCH4.2)

Let H_tau be SCH3.1's fixed constant. Choose eta>0 with
sqrt(H_tau eta)<tau/8. For every normalized spatial-spacetime set
D of Lebesgue measure less than eta, Cauchy--Schwarz gives

    E int_(J_tau) 1_D(u,Y_u)du<tau/8.                  (SCH4.3)

Tag one's conditional spatial occupation on an interior buffered
interval has a density and positive total mass by SCH3.1. It is
carried by A1={(t,x):chi(t,x)=1}; thus A1 has positive Lebesgue
measure in a bounded region strictly between time zero and T.
Choose an anisotropic Lebesgue density point (t0,x0) there for
dilations (t,x)->(r^sigma t,r^(1+sigma)x). This differentiation
basis follows from the ordinary doubling quasi-metric ball covering
argument, as in RCE4, now on the abelian (t,x) group. Fixed backward
rectangles are contained in comparable balls and have a fixed positive
volume proportion, so they differentiate at almost every such point.

For r small let s=t0-tau r^sigma>0 and

    Q_r={s<t<t0, |x-x0|<r^(1+sigma)}.

Choose r so that the normalized volume of Q_r minus A1 is less than
eta. By tagged phase full support TFS, the deterministic-time event

    E={I=0, |X_s-x0|<r^(1+sigma)/4, |V_s|<r/4}

has positive probability. There is no need for a lower bound on its
probability. Condition on E and normalize with center (x0,0).
SCH3.1 still has the SAME H_tau. Confinement SCH4.2 gives at least
3tau/8 occupation in the spatial cylinder on J_tau. Its complement
of the rescaled A1 has volume less than eta, so SCH4.3 pays at most
tau/8. Thus this tag-zero conditional law has at least tau/4 positive
occupation in A1, contradicting SCH4.1.

Only SPATIAL occupation density was used. The velocity coordinate is
confined probabilistically and is not integrated against any unproved
phase density. The positive-time buffer J_tau is kept throughout;
no estimate at the restart time itself was assumed. This is the
spatial version of RCE's communication argument, with its small-set
payment supplied by L2 instead of entropy.

## SCH5. Original-classical realization preserves the needed premise

Suppose SCH1.2 fails for every positive structural exponent. By STF2,
the same-time estimate then fails for every sufficiently small fixed
alpha. Fix 0<4alpha<beta<min(1,sigma) during the INNER construction.
STF supplies normalized ORIGINAL classical functions u_j on expanding
cylinders, their original coefficients k_j in SCH1.1 by SCH2, source
bounds tending to zero, and a locally uniform ancient sharp limit u.
The exact prelimit data are OCM2: on the growing receiving region

    |u_j|<=C_T(1+|v|+|x|^(1/(1+sigma)))^alpha,

and the remaining whole-strip receiving tail costs e_j->0. No kernel
is selected from the limiting Pucci sandwich.

Use OCM3's slowly growing compact phase cutoffs in the TEST function,
g_j=chi_j^x chi_j^v u_j. On its inner equation cylinder g_j=u_j,
and the changed receiving tail costs C R_j^(alpha-sigma)+e_j->0.
All individual derivatives of g_j are finite. Crucially, keep the
supplied GLOBAL Fourier extension k_j at every phase base, including
outside this cylinder. Do not use OCM4's generic constant phase-base
extension or its bad-base coefficient repair: neither preserves the
present spatial frequency hypothesis.

Replace only the microscopic MARK rows by the constant a0:

    k_(j,delta)(t,z,w)=a0 for |w|<delta,
                       k_j(t,z,w) for |w|>=delta.      (SCH5.1)

This simply sets Gamma_(t,w)=0 on those mark rows, so it retains all
BCS hypotheses EXACTLY. The resulting test-equation debit is at most

    C ||D_v^2 g_j||_infinity delta^(2-sigma).

Choose delta_j decreasing to zero so that this is at most 1/j. Its
rate may depend on the individual classical Hessian. The law consists
of independent additive a0-stable SMALL jumps and finite independent
proposals above delta_j, accepted with the original coefficient divided
by a fixed upper intensity. This is a literal measurable recursion.
It realizes SCH5.1, and is also the unique actual BCS law for it.

At each fixed positive time this finite-proposal law has a phase
density, with either initial tag retained. For completeness its
additive small-jump kinetic characteristic is bounded by

    exp(C h delta_j^(-sigma))
       exp[-c int_0^h |eta+s xi|^sigma ds]

over any fixed h>0. The exponent controls a positive multiple of
(|xi|^2+|eta|^2)^(sigma/2), so Fourier inversion gives a smooth
phase density. Condition on the finite proposal times and the
history at the last proposal before t. The positive final interval
contains only fresh additive noise, independent of that history and
the proposal clocks, hence has that density. Mixture gives the
claim. Fubini then pays every joint time/phase null set on which
the original PDE or the agreement with its supplied extension was
exceptional. No arbitrary modification of the coefficient is needed.

Stop the classical test g_j at first exit from its inner growing
cylinder, retaining its ACTUAL overshoot value. OCM6 gives vanishing
integrated source, uniform stable beta moments, and uniform square
integrability of the stopped test because 4alpha<beta. Retain the
initial tag and the actual bounded controls and take the standard
joint path/control limit as in OCM7/MRP4, without any claim about
Fourier support of that limit. OCM8 identifies

    M_t=u(-t,X_t,V_t)

as a true square-integrable martingale for the exact sharp field u.
Backward transport X'=-V is reflected to X'=V if desired. The
original coefficient class is invariant under that reflection.

Each prelimit law has SCH3.1 uniformly, including after every fixed
kinetic restart and every past weight, by BCS and SCH2. SCH3 therefore
passes this property to the exact fixed-alpha martingale realization.
No coefficient averaging is performed before applying BCS. The
occupation estimate is what survives when the Fourier structure is
lost in relaxed control compactness.

## SCH6. The outer sharp-family limit and the contradiction

For each fixed alpha, DSC3 provides two raw sharp spatial anchors
0 and x_alpha, with c_*<=|x_alpha|<=1, and one common compact receiving
velocity law nu0, such that the initial discrepancy of u from its
fair initial branch label is O(alpha). Run SCH5 from

    P(I=i)=1/2,
    Law((X_0,V_0)|I=0)=delta_0 tensor nu0,
    Law((X_0,V_0)|I=1)=delta_(x_alpha) tensor nu0.

STE and OCM9 give the exact sharp modulus, O(alpha^2) squared
overshoot, O(alpha) initial and later clipped deficit, continuous
clipped source variation O(alpha), and full martingale and original
jump energy O(alpha). All constants are uniform for sufficiently
small alpha; the finite proposal rates and Hessian cutoffs need not be.

Now, and ONLY now, take alpha_n->0. OLU applies to these original
sharp laws. Its capped original receiver count, spatial classifier,
and tagged path/control compactness give an actual original-bound
limiting law with a nontrivial immutable spatial tag I=chi(t,X_t)
for almost every physical observation time. No testing channel is
removed in this route. The tagged initial masses, stable bounds and
compact initial moments remain uniform.

The same weak conditional-L2 closure in SCH3 applies a SECOND time
to the outer sequence. It supplies the limiting law with SCH3.1.
Actual tagged full support TFS and stable confinement hold with the
original bounds. SCH4 forbids its nontrivial immutable spatial tag.
This contradiction proves SCH1.2.

Alternatively one could use LSP's bounded no-J likelihood and pay the
corresponding conditional L2 factor before the outer limit, in the
style of CWH5/UCE5. OLU makes that extra change of law unnecessary.

## SCH7. Scope, distinctions and audit obligations

This proves a proper-class conclusion with genuine infinite radial
complexity allowed: there is no radial-window gap or finite total
radial-channel budget in its premise. A fine Fourier carrier may
copy a convex mixture of arbitrarily many coarse carriers at D=2;
the original absolute Fourier budget is paid before using the theorem.
All phases, velocities, mark profiles and their time dependence may
vary throughout the class.

The essential additional restrictions are the global Fourier extension,
the per-mark total variation epsilon<a0, and bounded spatial balanced-
digit cost for a sufficiently large fixed B. Neither bounded pointwise
amplitude nor an arbitrary measurable common-state selector implies
these restrictions. Unbounded Fourier variation or unbounded digit
complexity remains outside the argument. A dense packet of modes
with unbounded word cost is likewise not covered.

The newly checked interfaces are: dilation-uniform BCS occupation;
conditional spatial-L2 closure; the buffered spatial density-cylinder
communication; and original-classical small-MARK realization without
phase-base coefficient changes. The inherited STF/STE/DSC contact
machinery, GFD/PTC concentration input, and TFS actual full-support
theorem retain their saved hypotheses and independent-audit scope.
An independent audit of this complete chain is requested before the
research summary treats it as an established new Holder class.
