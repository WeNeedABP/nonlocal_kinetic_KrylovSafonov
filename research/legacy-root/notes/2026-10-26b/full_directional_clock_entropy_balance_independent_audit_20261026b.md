# Independent audit of the direct full-clock mild entropy balance

Date: 2026-10-26. Auditor: `/root/alternative_analysis/flatness_independent`.
Final result: **NO_GAP_FOUND after repair of the DFB3 observation-Fubini
step**, within the explicitly stronger whole-space classical hypotheses.
This is not an audit approval of a full target Holder proof.

Frozen final source: `full_directional_clock_entropy_balance_20261026b.md`
(DFB), hash `2b322450981966bcef11547fa3564c66ce74d763`.
The complete original candidate and all amendments were inspected.
Complete supporting sources inspected include FCE, DAC, DCF, HCF, GSC,
RCI, AVI, FPV, and SCM. Local AVI and FPV hashes are respectively
`4fb59a4834b1d0e4a06f969d254c26d5564d8885` and
`236399eca5a2a74ea0e043b0ee2d5056c3cc4e68`; other source hashes are
recorded in the separate DAC/DCF and RCI audit reports.

Related authorship is explicit: this auditor wrote SCM, reconstructed
the mild coordinate identity in a previous note, and proposed the DFB3
repair recorded below. The auditor did not author the remaining DFB
candidate or edit it. This is independent reconstruction with disclosed
proof overlap, not a blind review of unrelated methods.

## DFA1. A real proof gap was found and repaired

The first inspected DFB3 bounded the absolute INTEGRATED entropy jump
|Delta R| and used that bound to justify interchanging the observation
integral with the pointwise quotient's infinite jump sum. That implication
alone is invalid: |int Delta(q^2/p)| does not control
int |Delta(q^2/p)|. The initial version did not yet provide the stated
Fubini justification. The auditor reported this gap before issuing a
final verdict.

The amended source now proves the stronger Gaussian-smoothed density
bounds

    ||delta p||_1<=C q ell,
    ||delta q||_1<=C_F q(1+sqrt(ell)+ell),

with both increments bounded by two in L1 for large current sizes.
It also uses the POINTWISE perspective Lipschitz inequality on |q|<=p:

    |q_1^2/p_1-q_0^2/p_0|<=|p_1-p_0|+2|q_1-q_0|.

These control absolute observation-integrated variation and genuinely
repair the gap. The final source explicitly records why the earlier
integrated-jump argument alone would not suffice. A later added uniform
inverse-covariance domination sentence also makes the diagonal limiting
argument precise. The frozen hash above includes both repairs and the
separate notation S_h for deterministic kinetic dilation.

No unqualified NO_GAP_FOUND conclusion is issued for the unrepaired
earlier version.

## DFA2. Input restrictions and exact mild cancellation

The actual process is an already constructed full stable-like law with
its fixed original SCI approximation, if one is present. DFB does not
construct a new rough martingale problem. The global bounded velocity
gradient and Hessian of F, bounded g, and bounded F imply a globally
bounded L_K F by symmetric Taylor expansion at small increments and
the integrable stable tail. Thus F's derivative along free transport is
bounded and the linear seams are absolutely integrable. These are
explicit additional whole-space classical assumptions; they do not
follow merely from the target's finite energy.

The actual directional disintegration is DAC's original-law lift, with
half-surface measure and the exact Gaussian mixture normalization. Thus
the actual and copied current intensities agree in both theta and q.
The copied covariance process has drift -B C-C B^T and the correct
rank-one injections. Its single-h law, but not its entire h-indexed
law, is SCM's backward-age covariance. DFB states this distinction.

For any probability prior and bounded hidden label, an invertible linear
change of observations gives

    R(F_t#P,b;D)=R(P,b;F_(-t)D F_(-t)^T).

This requires neither phase moments nor prior density. For the comoving
prior and D_h=F_h C_h F_h^T, the entropy consequently depends on the
deterministic pullback F_(-(r+h)). Along partial_r-partial_h its parameter
r+h is fixed. Actual direction F_(-r)e_theta equals copied direction
F_(-(r+h))F_h e_theta exactly. This proves transport cancellation before
forming its two separate possibly nonintegrable derivatives. The signs
agree with Y'=V and copied drift -B.

## DFA3. The repaired full-clock finite-variation chain rule

Fix a positive observation covariance Sigma and write
xi=F_(-r)e_theta, ell=xi^T Sigma^(-1)xi. The actual frozen jump W has
E W=0 and E W^2<=L^2 q. Applying a symmetric second-difference Taylor
formula to the Gaussian density gives the first L1 bound in DFA1.
For the colored density, differentiate twice in w the product

    F(r,physical_z+e_theta w) phi_Sigma(o-z-xi w).

Its observation-integrated derivative bounds are respectively
||D_vv^2 F||infinity, 2||grad_v F||infinity sqrt(ell), and C ell.
Gaussian translation does not change those L1 norms. This proves the
second bound uniformly over every hidden pre-prior and measurable map.
No derivative of the kernel or prestate dependence is taken. The
continuous colored drift has L1 norm at most sup|L_K F+g|.

Given the actual clock, sum_(q<=1)q is finite and only finitely many
q>1 atoms occur on each bounded interval. The smoothed density paths
therefore have L1 bounded variation. The perspective gradient bounds
give L1 bounded variation for their quotient as well. Tonelli controls
pointwise absolute variation for almost every observation, permitting
the usual finite-variation quotient chain rule to be integrated. This
does not assert total-variation bounded variation of the UNSMOOTHED
conditional phase measures.

The weak conditional measure evolution used here follows by projecting
the original Ito identity and using DAC's current Gaussian innovation.
After conditioning on the clock, the martingale linear-in-W parts have
zero mean and the remaining small-current terms are bounded by Cq.
Future actual clock increments are independent of the earlier physical
state, so causal and extended-clock conditional expectations at that
earlier time agree. No original prestate is recomputed along a truncated
trajectory. This point is essential for preserving the source law.

The constant-covariance interpolation estimates in DFB3.1--2 also check:
the two state currents cost C ell and the bounded martingale-color
coefficient costs C_F sqrt(ell) per interpolation age. The seam is
O(C_F q), and the complete entropy difference is bounded. These are
useful integrability estimates, but the amended source correctly relies
on the stronger density bounds for the observation Fubini step.

Copied covariance jumps are monotone Gaussian garblings. Their entropy
variation is nonnegative loss, bounded by C log(1+q/A). RCI proves its
full-current expectation C/h and uniform small/large current tails on
positive-horizon rectangles. Thus copied jump summation is legitimate
there as well.

## DFA4. Reconstruction of the diagonal limiting argument

The diagonal r+h=u step cannot assume continuity of the merely
measurable actual kernel in r. It does not need that assumption. The
following gives the needed domination and continuity in the OTHER
variables.

First, on h_0<=h<=H, D_h>=D_(h_0) on the SAME copied realization. Hence

    sup_h ||(F_(-u)D_h F_(-u)^T)^(-1)||
                                      <=C_u||D_(h_0)^(-1)||.

SCM gives every moment of this single dominating variable, uniformly
for u in a compact interval. This is stronger than merely separate
single-h moment estimates and ensures uniform integrability of the
score and current bounds. The largest covariance norm is finite on
the rectangle pathwise; it may be analytically localized without
requiring a finite unconditional positive first moment.

Second, changing only a positive Gaussian covariance changes the
smoothed state and colored densities in L1 by at most the L1 change of
the Gaussian itself, uniformly over all priors and bounded labels.
The perspective Lipschitz inequality then gives uniform covariance
continuity of entropy. The same argument applies to pre/post entropy
differences for an arbitrary measurable current map. On finite current
annuli and compact positive covariance sets this continuity is uniform;
the full-current tails are removed by the bounds above. The bounded
color-drift pairings have the analogous continuity, by polarization of
the Gaussian-smoothed bounded-label quadratic form. Thus the actual
r-generator is continuous in the copied covariance parameter without
requiring continuity of its actual r-dependent kernel.

Third, the copied generator needs continuity in the ACTUAL prior time.
Couple actual states at two nearby physical times using the existing
path. Its cadlag paths have no deterministic-time jumps, and the bounded
color drift and energy give continuity of the bounded labels in mean.
For r'>r, future-clock independence allows the earlier conditional law
to be evaluated in the later clock sigma-field without alteration.
Consequently the mean L1 difference of the conditional Gaussian state
densities is at most

    E ||phi_Sigma(.-Ztilde_(r'))-phi_Sigma(.-Ztilde_r)||_1,

which tends to zero by stochastic continuity and bounded Gaussian
translation differences. The colored density has, in addition, a term
bounded by E|F_(r')-F_r|. No phase moment is used. Compact positive
covariance localization makes this continuity uniform in the needed
copied parameters, and copied-current tails are uniform by RCI.

Now split each increment along a partition of r+h=u into an r increment
at fixed h and an h decrement at fixed r. The separate integral
evolutions apply to these increments. Covariance continuity and the
single inverse-norm dominator pass the r pieces to the line. Mean
conditional-prior continuity passes the h pieces to the same line.
Finite current annuli and compact covariance sets may be used first;
the verified uniform tails and inverse moments remove those analytic
restrictions. This yields the weak directional identity with u fixed,
and then its two-variable distributional form by integrating over u.
No derivative in u or phase moment is silently inserted.

## DFA5. Full-clock algebra, signs, and absolute integrability

The three-step decomposition has exact endpoints: insert aq ee^T with
the original color, change that color by J at the enlarged covariance,
then interpolate the actual state and martingale color while removing
the residual covariance. Its three interpolation currents have the
stated signs: negative diffusion with coefficient kappa-a, covariance
times posterior Hessian, and positive Brownian color cross-current.

The first insertion loss cancels the SUBTRACTED copied generator on
the entire theta,q measure. There is consequently no omitted-current
C_cut. The common-covariance portion of the linear seam cancels -L_K F;
bounded classical velocity derivatives ensure this cancellation is
between absolutely integrable terms here. The remaining predictor
mismatch, quadratic seam, and source are exactly DFB4.2. This does not
condition original first-order compensation on a future actual clock;
the copied clock alone is included independently.

On h>=h_0, RCI bounds the absolute Hessian and diffusion currents. The
martingale-color current is also absolutely integrable: pointwise
Cauchy--Schwarz absorbs it into a fraction of the negative diffusion
and a constant multiple of Brownian color energy. The latter is at
most original Gamma after the exact seam-plus-Brownian energy identity.
This argument handles large q; relying only on a uniform beta bound
and integrating a crude q-length estimate would not suffice for every
alpha. DFB supplies the energy absorption argument.

## DFA6. All-dimensional amplitude telescope and paid bounds

For fixed prior and label, covariance monotonicity gives
q ee^T<=(q/A_h)C_h and the log-amplitude telescope with weight
w(y)=min(log(1+y),W). The joint single-h scaling of (C_h,A_h) is valid;
after q=A_h y it produces dh/h times A_1^(-alpha). It is important that
the same realized C_1 stays in both the posterior variance and this
weight, as in the candidate.

To check the dimension-independent kinetic telescope, put
H_h=diag(h^(2+1/alpha)I_d,h^(1/alpha)I_d). If m,M are the extreme
eigenvalues of C_1, matrix order brackets the variance difference by

    V(a_0 m H_h)-V(a_1(1+y) M H_h).

For R=[(a_1/a_0)(1+y)M/m]^alpha, the smaller exponent 1/alpha gives
a_1(1+y)M H_h<=a_0m H_(Rh). Thus the difference is bounded above by
the decrement of the SINGLE monotone function V(a_0mH_h) under h->Rh.
Its integral against dh/h is at most Var(b) log R. This proves DFB5.2
in every dimension, without an unprovided coordinatewise variance
factorization.

The y integral is finite: its integrand is O(y^(-alpha)) at zero and
O(y^(-1-alpha)(1+log y)) at infinity. Since A_1>=m, all inverse moments
of m control its negative-log factors; the stable trace has finite
positive moments below alpha, controlling log M. Cauchy--Schwarz with
a positive exponent beta satisfying 2beta<alpha proves the stated
correlated condition-number expectation. The full fixed-prior insertion
charge is therefore bounded by C Var(b).

Finally K_C-K_D is a positive contraction for D>=C, so its squared norm
on a label is at most the insertion variance loss. Joint Cauchy--Schwarz
in h,theta,q,a then gives C sqrt(H Gamma_P) for the absolute predictor
pairing, and physical-time Cauchy--Schwarz gives C sqrt(H T E). The
quadratic seam is bounded by W H E, and the source by its stated
2 W H first-moment cost. The prior is fixed throughout each copied
h/theta/q integration, and may change at the next physical time; no
different evolving prior is inserted into the fixed-prior telescope.

## DFA7. Final scope and remaining obligations

The four-edge entropy formula has the correct signs. Its positive-h
traces are justified by the integral evolution (or almost-everywhere
endpoints). The current-clock cutoff has been removed on the SAME
existing actual law, with no phase first/second-moment hypothesis.

The conclusion remains a WHOLE-SPACE identity under explicit globally
bounded velocity derivative assumptions. It supplies neither those
assumptions for the exact local target nor the actual stopping/exit
entropy required to localize it. The retained attached-prestate
coefficient/color current is still unpaid as h_0->0; general RCI
control is only C T log(H/h_0). The paid color replacement, disclosure,
source, and Brownian-color terms do not establish spatial occupation or
projected overlap.

Subject to those explicit limits, and after the recorded L1-BV repair,
the candidate's full-clock balance and paid-term estimates reconstruct
without a remaining gap at the frozen final hash.
