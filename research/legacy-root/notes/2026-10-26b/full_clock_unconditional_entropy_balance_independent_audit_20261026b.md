# Independent audit of full-clock unconditional entropy and its complete defect

Date: 2026-10-26. Auditor: `/root/alternative_analysis/flatness_independent`.
Result: **NO_GAP_FOUND in the stated whole-space auxiliary identity and
paid-error estimates**. The full local target remains unresolved.

Frozen source: `full_clock_unconditional_entropy_balance_20261026b.md`
(UCF), hash `ec4e71552e60f2255422a2a2f2ed9be295274029`.
The complete candidate and complete UCE/SLC predecessors were read.
The auditor previously read and reconstructed the supporting DFB, DAC,
DCF, HCF, RCI, AVI and FPV arguments in the associated audit reports.

Related authorship is disclosed: this auditor authored SCM and GPJ,
the covariance and perspective-remainder inputs, and proposed the
already-incorporated DFB3 L1-BV repair. Their needed algebra is checked
again below. The auditor did not author or edit UCF. Thus this is a
reconstruction audit with explicit proof overlap, not a blind review of
all its auxiliary methods.

## UFA1. Direct unconditional chain rule and actual-law preservation

UCF uses the UNCONDITIONAL physical prior. It does not average a
clock-conditioned nonlinear entropy identity and omit the discrepancy.
The copied covariance, in contrast, is revealed independently inside
the expectation and retains its ordinary covariance-jump generator.
This difference is material and is handled correctly.

The existing original law and the exact directional normalization are
unchanged. Any SCI approximation remains fixed as part of that law;
there is no new q-truncated dynamics or asserted convergence of such
dynamics. Globally bounded velocity gradient and Hessian, bounded color,
and bounded source give bounded L_K F and bounded material color drift.
These explicit whole-space assumptions are stronger than the local
target assumptions, and UCF does not extract them from energy alone.

The exact comoving coordinate identity freezes r+h and matches actual
and copied jump directions. As audited for DFB, this cancels transport
before either separate transport entropy term is integrated, requiring
no phase moments.

For fixed positive Gaussian covariance, the symmetric scalar
second-difference expansion gives the stated L1 bounds for each
unconditional state and colored-density generator increment. Integrating
C_F min(q[1+sqrt(ell)+ell],1) against the full q measure is finite.
The original weak Ito identity consequently gives Bochner-integrable
L1 density derivatives in physical time, including the bounded continuous
color drift. These unconditional densities are absolutely continuous;
they have no individual disclosed-clock jumps.

The perspective chain rule is legitimate on this L1 derivative class.
Fubini gives absolutely continuous scalar density paths for almost every
observation point. Its partial derivatives are bounded on |q_col|<=p,
and p is positive as a Gaussian convolution of a probability. Applying
the scalar chain rule and integrating its derivative is dominated by
|dot p|+2|dot q_col|. Thus no uniform positive lower bound on p, phase
density, or phase moment is needed. This is a stronger justification
than merely saying that an arbitrary L1-Lipschitz curve differentiates.

For a mixture with weight t, the exact remainder divided by t is

    t int p_1^2(m_1-m)^2 / [(1-t)p+t p_1].

It tends pointwise to zero and is bounded by
int p_1(m_1-m)^2, since p>0. This verifies the candidate's stated
dominated first-variation interpretation without a density-ratio bound.

## UFA2. Exact negative mixture defect and its integrability

Expanding the quadratic perspective gives exactly

    R_1-R-int[2m delta q_col-m^2 delta p]
                           =int p_1(m_1-m)^2>=0.

The physical generator therefore contributes the finite endpoint
entropy difference MINUS this defect. Its sign and coefficient one are
correct. The copied covariance generator, being revealed, contributes
its finite covariance differences instead and receives no analogous
undisclosed-mixture subtraction.

For completeness, GPJ's full-clock integrability bound reconstructs as
follows. Decompose the numerator delta q_col-m delta p into

    E[(F'-F)phi_new] + E[(F-m)(phi_new-phi_old)].

Weighted Cauchy--Schwarz with denominator p_1 bounds the first squared
term by the actual label energy e_(theta,q). The second term is bounded
using the Gaussian identity

    int (phi(.-z-eW)-phi(.-z))^2/phi(.-z-eW)
                                          =exp(ell W^2)-1.

The bound |W|<=L sqrt(q)|G| gives Cq ell when q ell is small. For large
q ell, the defect is bounded directly by the bounded entropy and bounded
linear first-variation terms. Thus

    B_true<=C[e_(theta,q)+min(q ell,1)].

Full current integration of the second term is C ell^alpha. Exact
directional source disintegration gives the first term Gamma_P, and
the copied directional inverse moment gives E ell^alpha<=C/h. This
proves the claimed positive-horizon defect integrability without phase
moments. It does not assert that the full defect is integrable down to
h=0 independently of its color replacement error.

The diagonal r+h passage uses DFB's repaired argument. Its uniform
domination is on the SAME copied realization: D_h>=D_(h_0) implies a
single inverse-covariance norm bound with all moments on the rectangle.
Actual unconditional Gaussian densities are continuous in mean under
nearby-time path coupling; their bounded labels are continuous in mean
under the original color martingale. Covariance continuity, finite
current annuli, and uniform current tails then justify the diagonal
partition limit. No temporal continuity of K is required.

## UFA3. Complete full-clock balance and endpoint bookkeeping

For each actual frozen channel, the same three-step endpoint
decomposition as DFB is exact: insert Gaussian covariance, change the
initial color by its seam, and run the true heat-martingale interpolation
while removing residual covariance. The full copied generator cancels
the whole initial insertion because the actual and copied theta,q
intensities match. The common-covariance linear seam cancels L_K F,
which is absolutely integrable under the explicit global derivative
bounds. The remaining terms are I, predictor mismatch, quadratic seam,
source, and the negative B_true.

There is no omitted-current/copied-charge term. There is also no hidden
expectation over disclosed actual histories: every occurrence uses the
same unconditional P_r. The four rectangle entropy edges have the
correct signs and are retained in subsequent use. Actual local exits
are absent because this is explicitly a whole-space identity, not
because they have been estimated away.

## UFA4. The centered all-dimensional attached-defect bound

Fix a hidden prestate and let J=T(sqrt(q)G). Oddness and the Lipschitz
bound imply

    E exp(tJ)=E cosh(tJ)<=exp(t^2 L^2q/2).

For Sigma=2aC_h and ell=e_theta^T Sigma^(-1)e_theta, completing the
Gaussian square in arbitrary phase dimension gives

    1+chi^2(Law(e_theta J+N_Sigma)||Law(N_Sigma))
                                           =E exp(ell JJ'),

with independent conditional copies J,J'. Conditional subGaussianity
in J', followed by |J|<=L sqrt(q)|G|, yields

    E exp(ell JJ') <= (1-L^4q^2 ell^2)^(-1/2).

For L^2q ell<=1/2 this is 1+O((q ell)^2). Thus the conditional
chi-square divergence, and hence relative entropy, are quadratic in
q ell. Averaging over the SAME hidden prior gives the joint
hidden-state/observation KL bound, including for singular hidden priors.

The KL chain rule subtracts a nonnegative observation-marginal KL,
leaving an upper bound on the post-observation average posterior KL.
Pinsker controls the squared difference of posterior expectations of
the bounded ATTACHED label. This gives exactly B^0, with its p_post
weight, rather than a quantity weighted by the old observation law.
For large q ell use B^0<=1. Since ell=(2aA_h(theta))^(-1), UCF4.1 follows.
No prestate or angular coefficient derivative is taken.

## UFA5. Coefficient-one freezing of the entire favorable defect

The true and attached labels are compared at the SAME endpoint state
and observation. Conditional Jensen gives the squared posterior-color
difference at most e_(theta,q). Expanding their two squared differences
from the same old posterior then gives

    |B_true-B^0|<=2 sqrt(e_(theta,q)B^0)+e_(theta,q).

This preserves the full coefficient one of B^0. The centered estimate
makes its cross term bounded by C sqrt(e_(theta,q))min(1,Cq/A_h).
Using the single-h Schur scaling, the integral of this leverage factor
over the copied clock and h<=H is bounded by C min(H,q^alpha). Its
square integrates against the full current clock to CH; split at
q=H^(1/alpha). The finite sphere mass and uniform directional inverse
moments give the same bound jointly in theta,q.

Joint Cauchy--Schwarz and the exact original Gamma identity therefore
give C sqrt(H Gamma_P)+H Gamma_P. Physical-time Cauchy--Schwarz yields
C sqrt(H T E)+C H E. The prior stays fixed while performing the copied
h and current theta,q integrations. These error bounds hold down to
h=0 even though the full defect and passive expression are only being
identified on positive-horizon rectangles.

## UFA6. Square-root leverage pays the source current without diffusion loss

Gaussian posterior differentiation bounds the directional derivative
of the bounded martingale color by C sqrt(ell) in L2 of the observation.
Conditional Jensen bounds E[A beta|O] in the same L2 space by
L(E beta^2)^(1/2). This proves the absolute observation-current bound
in UCF6.1. The copied clock is independent of beta and the hidden
current law, so its h-integrated leverage can be taken next.

Minkowski and then Jensen in L2(rho^(-alpha)d rho) give

    ||M_H||_2
      <= int_0^H [E int_0^infinity
                     rho^(-alpha)/(rho+A_h) d rho]^(1/2)dh.

The inner integral is A_h^(-alpha) times the finite beta integral
int_0^infinity z^(-alpha)/(1+z)dz. Its expectation scales like h^(-1),
so the last h integral is C sqrt(H). This proof works for EVERY
0<alpha<1 and needs no separate exclusion at sigma=1.

Tonelli converts the q,s integral of M_H(q-s)^2 to
(c_sigma/alpha)int M_H(rho)^2rho^(-alpha)d rho. Joint Cauchy--Schwarz
in theta,q,s pairs this CH bound with the Brownian color energy, which
is at most original Gamma_P after its initial seam is separated. This
proves C sqrt(H Gamma_P), and then C sqrt(H T E), for the ENTIRE absolute
martingale-color current. No Young absorption is used, so all of the
negative diffusion remains available. The amplitude average is over a
fixed compact positive interval and only changes constants.

## UFA7. Exact residual and final scope

With a label attached to its prestate throughout the frozen heat
interpolation, the Brownian color current vanishes. The Hessian and
negative diffusion terms integrate to

    I^0=R(P^channel,attached F_0;aC_h)
                         -R(P,F_0;a(C_h+q ee^T)).

Applying the same perspective identity to this passive endpoint state
channel gives R_post-R_pre=T^0+B^0. Substitution proves exactly

    I^0-B^0=T^0+R(P,F_0;aC_h)
                         -R(P,F_0;a(C_h+q ee^T)).

The signs, the insertion term, and the full retained diffusion coefficient
are correct. DCF and the preceding error estimates pay the transition
from the true currents/defect to this passive expression. AVI pays its
fixed-prior insertion part after amplitude averaging. No sign for the
general state-dependent passive first variation is implied.

The approved result is a direct all-dimensional full-current-clock
unconditional balance on positive-horizon rectangles under the stated
whole-space global classical bounds, together with full-h paid errors.
It supplies no h=0 coercivity for the passive terms, no actual local
exit correction, no derivation of global derivative hypotheses from the
target, and no spatial overlap/Hölder conclusion. Within this explicit
scope, no gap was found at the frozen candidate hash.
