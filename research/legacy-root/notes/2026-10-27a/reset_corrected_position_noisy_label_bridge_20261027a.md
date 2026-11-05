# Corrected position under fast Gaussian resets and an exact noisy-label bridge

Date: 2026-10-27. Author: `/root/final_actual_law`.
Status: complete auxiliary candidate; separate reconstruction requested.
This records an actual-law drift cancellation and an information comparison.
It does not prove uniform integrability or overlap of the position occupation.

The corrected coordinate was suggested by `/root`; the moment and noisy
Bayes-risk comparison were developed here. The finite-reset equivalent-law
construction FGR and the exact visible label from LSP are the research
application. The statements below concern any existing law with the stated
characteristics and do not require a Markov projection or uniqueness theorem.

## ZNB1. Actual normalized reset family

Fix d>=1, 0<sigma<2, Lambda<infinity and T>0. For each q>=1 let Q_q carry
an actual conservative kinetic semimartingale (X,V), with X'=V, whose
original velocity component has zero symmetric-truncation drift, no
continuous martingale covariance and predictable even jump density

    0<=K_t(w)<=Lambda |w|^(-d-sigma).

In addition it has genuine receiving resets with compensator

    q gamma_q(u)du dt,
    gamma_q=N(0,q Id).

Thus q is the reset RATE and q Id is also the chosen receiving COVARIANCE.
This is a dimensionless choice for the high-rate probe. At a reset V is
replaced by u; X remains continuous. The original K may depend on all
past history, including the resets. Keep an initial binary tag I in the
filtration, with the same tag probabilities for the family if desired.

Assume a uniform initial beta moment for one

    0<beta<min(1,sigma),   sup_q E_Qq |V_0|^beta<=M_0.

Set the corrected position

    Z_t=X_t+V_t/q.                                           (ZNB1.1)

No comparison law is substituted for the actual K-component.

## ZNB2. Exact bounded-test drift cancellation

For a bounded C2 function phi:R^d->R with bounded first and second
derivatives, the actual extended generator applied to phi(Z) is

    A_t^q phi(z)
      =(1/2) integral delta^2_(w/q) phi(z) K_t(w)dw
       +q integral [phi(z+(u-V_t)/q)-phi(z)
                       -grad phi(z).(u-V_t)/q] gamma_q(u)du. (ZNB2.1)

In particular the transport drift V_t and the MEAN finite reset drift
cancel exactly. To verify it, the original spatial transport contributes
V_t.grad phi(z). The original even stable component is the first centered
second-difference integral. The reset mean increment is

    q integral (u-V_t)/q gamma_q(u)du=-V_t.

Adding and subtracting this integrable finite-reset compensation proves
(ZNB2.1). The original stable term remains centered symmetrically, so no
unjustified first moment at large original increments is taken.

More precisely, after stopping before |X|+|V| exceeds a fixed bound,

    phi(Z_(t cap tau))-phi(Z_0)
          -integral_0^(t cap tau) A_r^q phi(Z_(r-))dr

is a true martingale, with the actual terminal jump value included.
This follows directly from the localized semimartingale jump formula.
All generator integrands are bounded on the pre-stop region, the original
small jumps use their finite second moment, and phi is bounded at every
overshooting receiver. The reset linear compensation is integrable because
its receiving law is Gaussian and the pre-reset V is stopped.

For sigma<=1 this bounded-test formulation is essential: original large
stable jumps need not have a finite first moment, so this note does not
claim an integrable raw martingale Z. If sigma>1 and the initial X,V have
finite first moments, the usual small/large-jump decomposition and finite
reset first moments give a genuine martingale Z on a finite horizon. The
all-order statements below do not use that stronger assertion.

## ZNB3. Local diffusion form, with its unproved limiting step retained

Write y=V_t/sqrt(q), and let G be a standard Gaussian. The reset term is

    q E[phi(z+(G-y)/sqrt(q))-phi(z)
                         -grad phi(z).(G-y)/sqrt(q)].         (ZNB3.1)

For phi with globally bounded C^(2,theta) norm, 0<theta<=1, Taylor's formula
shows that this equals

    (1/2)(Id+y tensor y):D^2 phi(z)+Err_q(z,y),
    |Err_q(z,y)|<=C_phi q^(-theta/2)(1+|y|^(2+theta)).           (ZNB3.2)

In particular the local covariance is bounded below by Id. The original
stable contribution has the exact scaling bound

    |(1/2) integral delta^2_(w/q)phi(z)K_t(w)dw|
       <=C_(d,sigma) Lambda q^(-sigma)
                         (||phi||_infinity+||D^2 phi||_infinity). (ZNB3.3)

The substitution w=q a and the usual split |a|<=1, |a|>1 prove it.
These are exact local test estimates. They do not on their own justify
averaging y tensor y, passing unbounded velocity moments, or obtaining a
Brownian limit with a uniform occupation estimate. In particular the beta
moment below is deliberately below sigma; it does not secretly supply
the 2+theta moment in a global Taylor remainder.

## ZNB4. A uniform actual beta-moment Lyapunov bound

Put Phi_beta(v)=(1+|v|^2)^(beta/2). Its centered second difference obeys

    |delta_w^2 Phi_beta(v)|<=C_beta min(|w|^2,|w|^beta)

uniformly in v. A bounded Hessian handles small w; global beta-Holder
growth for beta<=1 handles large w. Thus the original even component gives

    L_(K_t)Phi_beta(v)<=C_(d,sigma,beta) Lambda.                (ZNB4.1)

The reset contribution is exactly

    q [c_q-Phi_beta(v)],
    c_q=E Phi_beta(sqrt(q)G)<=C_(d,beta)(1+q^(beta/2)).          (ZNB4.2)

Localization, the compensated jump formula, and Gronwall consequently give

    E_Qq Phi_beta(V_t)
       <=e^(-qt) E_Qq Phi_beta(V_0)
          +(c_q+C Lambda/q)(1-e^(-qt)).                       (ZNB4.3)

One can justify removal of localization by first using smooth bounded
concave truncations of Phi_beta. Their original stable generators have
the same uniform upper bound; the positive reset integral is bounded by
q c_q. The resulting finite moment bound gives the usual localization
passage, and then the negative linear reset term yields (ZNB4.3) by the
integrating-factor inequality. Equivalently the stopped nonnegative
Lyapunov-supermartingale argument gives the same bound by Fatou.

In particular

    (1/T) integral_0^T E_Qq |V_t|^beta dt
       <=C(1+q^(beta/2))+(1+M_0)/(qT),                       (ZNB4.4)

with constants independent of q, all history dependence of K, and the tag.
This is a moment statement for the ACTUAL reset law. It is not deduced
from a weak approximation by a Gaussian law.

## ZNB5. Gaussian Bayes risk is stable under this corrected-position shift

Let U be an independent uniform time on [0,T], and let G be an independent
standard Gaussian, independent also of U and the actual tagged law. For r>0
define

    R_q^X(r)=E_Qq Var(I | U,X_U+rG),
    R_q^Z(r)=E_Qq Var(I | U,Z_U+rG).                           (ZNB5.1)

The time U is revealed exactly in BOTH observations. Neither quantity
changes the actual path law. The Gaussian is only a static observation.

For any joint law of (I,X,Z), write its two tagged smoothed densities as
p_i^X and p_i^Z. Their exact binary risk integrand is

    H(a,b)=ab/(a+b),   H(0,0)=0.

On the nonnegative quadrant, both partial derivatives of H are at most1,
so H is Lipschitz for the sum norm. The L1 translation estimate for a
Gaussian of covariance r^2 Id gives

    ||gamma_(r^2)(.-x)-gamma_(r^2)(.-z)||_1
                         <=C_d min(1,|x-z|/r).

Apply it to the actual coupling Z=X+V/q, separately for the two tags, and
sum the tag masses. For beta<=1, min(1,a)<=a^beta. Integrating physical time
therefore proves the EXACT comparison

    |R_q^X(r)-R_q^Z(r)|
       <=(C_d/T) integral_0^T E_Qq min(1,|V_t|/(q r))dt
       <=C_(d,beta) (q r)^(-beta)
                    [(1/T) integral_0^T E_Qq |V_t|^beta dt].  (ZNB5.2)

Combining with (ZNB4.4), for every fixed 0<kappa<1/2 and r_q=q^(-kappa),

    |R_q^X(r_q)-R_q^Z(r_q)|
       <=C q^(-beta(1/2-kappa))
          +C(1+M_0)T^(-1)q^(-1-beta(1-kappa)) ->0.            (ZNB5.3)

The harmless q^(-beta(1-kappa)) term from the constant in (ZNB4.4) is
absorbed into the first term for q>=1. The argument needs no density of
the unsmoothed position and no regularity of a proposed label partition.

## ZNB6. The exact outstanding information criterion

Under FGR, every FIXED finite q law is equivalent to the original LSP law,
so the same Borel chi retains I=chi(t,X_t) almost everywhere in physical
time. This gives R_q^X(0)=0 separately for each q. It does NOT give the
uniform statement

    R_q^X(q^(-kappa)) ->0.                                  (ZNB6.1)

If (ZNB6.1) were proved for some kappa<1/2, (ZNB5.3) would transfer that
vanishing noisy risk to corrected position Z at the same scale. One would
then still need a contradictory lower-risk/mixing statement for the actual
Z laws, or a suitable strong information limit. A merely weak Brownian limit
does not automatically supply such a statement at q-dependent vanishing
observation scales.

Neither proximity of X and Z nor uniform integrability of Z occupations
alone implies uniform integrability of X occupations. Arbitrarily fine
measurable rearrangements can preserve weak proximity while retaining an
exact label. FLO records the corresponding failure for weak limits of
equivalent laws. The present contribution is the explicit bounded-test
generator and the precise positive-noise comparison, not an assertion that
either remaining information requirement is solved.
