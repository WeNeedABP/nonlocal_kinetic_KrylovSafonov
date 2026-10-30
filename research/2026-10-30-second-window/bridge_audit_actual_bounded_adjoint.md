# Independent audit: actual bounded payoff adjoints and fixed row constraints

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Frozen source: `geometry_actual_bounded_adjoint_and_value_gap.md`, git blob
`b352fa5b08e717b922fbfe46e956b9b40ce78150` (ABV).
Status: **NO GAP FOUND in the corrected statements and stated scope.**
The original two-sided fixed-row-box admissibility issue was identified
independently and repaired before this audit was frozen. No scalarization
or dynamic programming conclusion is established by ABV.

## 1. Actual jump covariance, without a representation assumption

For the bounded actual Doob martingale G, predictable projection of its
physical-jump signed measure produces xi with |xi|<=2M. This construction
can be performed first on finite annuli and then exhausted; it does not
require finite total physical-jump activity. Conditional Jensen for the
projection gives

    E integral xi^2 q nu dt
      <=E sum_(physical jumps) (Delta G)^2
      <=E (F-E[F|F_0])^2.

The last inequality retains any continuous or orthogonal component of G.
It is an inequality, not a representation of all its variance by physical
jumps. The conditional stopped version follows by the same projection and
conditional martingale isometry after the stopping time. These facts
justify ABV1--3 for the retained actual filtration, including the initial
tag and phase point.

## 2. The even score and its exact derivative

Because q and nu are even, even projection f=(xi(w)+xi(-w))/2 is
contractive in L2(q nu). The score H=int(f/q)(N-q nu dt) has bracket
int f^2/q. Stopping this continuous accumulated bracket at R bounds it
pathwise, and also bounds int f_R^2 nu by L R. FME's exponential and L2
score expansion therefore apply for small parameters, as actual changes
of law in some fixed enlarged positive interval if necessary.

The response equals

    E F H_(tau_R)=E integral xi f_R nu dt
                =E integral f_R^2 nu dt.

The factor is one: there is no centered-second-difference factor 1/2 in
this physical score identity. The final equality follows by integrating
the odd part of xi against the even f_R. Stopping at tau_R is independent
of the sign of the current mark, so it preserves evenness.

## 3. Correction: competitors must stay in the optimizer's fixed box

A row q which touches l or L need not admit the full direction f_R with
both signs inside the original class. Merely enlarging the row interval
after selecting its global approximate minimizer would not preserve the
minimizing property. The corrected ABV3 explicitly distinguishes this
point from FME's positive-interval likelihood construction.

With an independently verified uniform interior margin, the full
two-sided direction is admissible. Otherwise ABV5a fixes epsilon_0 and
clips the direction by its available inward distance:

    a=min(1,(L-q)/(epsilon_0 f_R))       when f_R>0,
    a=min(1,(q-l)/(epsilon_0 |f_R|))     when f_R<0,
    h=a f_R.

Both q and f_R are predictable and even, hence so are a and h. Directly,
l<=q+epsilon h<=L for every 0<=epsilon<=epsilon_0. Moreover |h|<=|f_R|
and its score bracket is still <=R. The same parity calculation gives

    derivative at zero from above = E integral a f_R^2 nu dt >=0.

This can vanish because the desired direction points out of the box.
ABV correctly retains that boundary degeneracy. It does not claim the
unprojected positive energy is always available to the constrained
optimizer.

## 4. Bounded likelihood stopping and the continuous ancient field

Stopping the likelihood on exit from [B_0^-1,B_0] gives a terminal density
between fixed positive multiples of these barriers, since its one-jump
ratio is uniformly bounded above and away from zero. The initial joint
distribution is unchanged. Under this equivalent actual change, the
already realized continuous U_alpha semimartingale changes source by

    (epsilon/2) integral h 1_(before likelihood stop) D_w U_alpha nu dt.

This uses predictable jump covariation and evenness. It uses no classical
derivative of U_alpha. A possible continuous martingale component of the
field has zero covariation with the purely discontinuous likelihood.
The enriched raw K cost gives absolute integrability; the added source
variation is <=|epsilon| M K. Bounded densities preserve its first and
second moments as well as the reference source/range bounds. Localization
followed by those bounds promotes the transformed field martingale to
the required square-integrable actual one.

The extra likelihood stop does not change the first derivative. FME's
L2 estimate and Doob imply that the likelihood tends uniformly in
probability to one, hence its fixed-barrier exit probability tends to
zero. The squared L2 difference between the stopped and unstopped score
martingales is bounded by R times that probability: the remaining score
bracket is at most R pathwise. The stochastic exponential expansion then
has the same L2 first derivative. This applies to either the interior
direction or the corrected inward direction.

Only the PAYOFF derivative has been computed. The transformed enriched
source and the raw curvature/source objective also change. ABV does not
discard their derivatives or claim payoff stationarity at a minimizer
of cost+alpha E F.

## 5. Degeneration and the exact scalar covariance cancellation

For ENS payoffs F_j=A_j-Phi_j(I,Z0), subtracting the initial conditional
expectation removes Phi_j exactly. Since 0<=A_j<=L_eta,

    E (F_j-E[F_j|F_0])^2
      =E Var(A_j|F_0)<=E A_j^2<=L_eta a_j.

Together with q>=l this proves the even score energy bound in ABV7.
For every physical score of bracket <=R, conditional mean zero at time
zero and Cauchy--Schwarz give ABV8. Consequently a residual bounded away
from zero need not have positive uniformly coercive actual adjoint
energy. This is a statement about actual low-cost readable laws, not a
claim about a limiting convergence of prelimit Doob integrands.

For the scalar-potential score, its bracket expectation is <=Gamma_j/l.
FME13's exact identity and the preceding innovation bound give

    |Gamma_j/2+E(B_j^sc H_j^sc)|
       <=sqrt(L_eta a_j Gamma_j/l).

All factors and signs in ABV9 are consistent. BSP bounds Gamma_j
uniformly. Thus the old signed drift covariance equals -Gamma_j/2 up to
an error tending to zero, even if Gamma_j stays positive. This quantifies
the cancellation previously left as an uncontrolled covariance sign.

## 6. Remaining value obligations are correctly separated

ABV's actual bounded Doob process does not construct a dynamic value
process. The listed missing obligations are genuine: conditional actual
continuations and measurable near-optimal pasting; accumulated K and
source-variation state including quadratic cross terms; control of a
normalized cost adjoint beyond its expectation; and a coercive link
from constrained optimality to scalar residual zero. A general low-cost
law does not automatically possess SMS's signed pathwise margin.

This audit therefore validates the actual covariance construction, the
corrected constrained local competitors, and the degeneration diagnostic.
It supplies no unrestricted scalar law or resolution of the repository's
original target.
