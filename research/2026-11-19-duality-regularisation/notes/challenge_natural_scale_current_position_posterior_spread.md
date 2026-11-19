# From the forecast envelope to ordinary noisy-position posterior spread

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: proved consequence of the independently audited adaptive-envelope
theorem; independent audit requested for this transfer. The unweighted
geometric conclusion is already contained in the stronger historical NGB
estimate. The purpose here is to record an exact connection from the new
convex functional, including arbitrary past cohorts, a bounded Bayes-risk
formulation, and the error incurred by spatial localization.

Inputs read in full:

- `duality_actual_adaptive_envelope_chain_rule.md`, blob
  `2c16ebffa3b13144ac117bfb19867b119ac20687`, independently audited in
  `../audits/challenge_audit_actual_adaptive_envelope_chain_rule.md`,
  blob `1f541b939da56b29b99e1a5879171717c7746285`;
- `root_directional_deficit_and_posterior_spread.md`, blob
  `077a7a8085ac5b6ba6514fa86e40f015aefa9e65`, audited in
  `../audits/challenge_audit_directional_deficit_posterior_spread.md`,
  blob `b3f0fe700bbd1bb80e2eda7522541bc55793d306`;
- `../../2026-10-30-window/scalar_noisy_position_arbitrary_hyperplane_bound.md`,
  blob `4c9f15064d9f5327c4c54b5ef6d42d48163d9508`, and its independent
  audit `current_audit_noisy_position_hyperplane_bound.md`, blob
  `ad783134549d53c8547075a473b10928f28cbc21`;
- `../../2026-10-28-window/natural_scale_weighted_covariance_coercivity.md`,
  blob `b64896b6faf6a2e5044ddf9d4c87f6c232829aae`.

## 1. A bounded decision functional

For a finite positive joint measure nu on `(V,Y) in R^d x R^d`, define

    ell_epsilon(s)=min{|s|^2/epsilon^2,1},
    R_epsilon(nu)=inf_(Borel eta,a; |eta(Y)|=1)
                   int ell_epsilon(eta(Y).V-a(Y))dnu.       (X1)

The center has no boundedness or continuity requirement. Disintegration
identifies this with the integral of the posterior minimum. Countably
dense unit directions and rational centers suffice for the pointwise
infimum, by bounded convergence, and measurable near-minimizers suffice
for (X1). In particular `0<=R_epsilon(nu)<=nu(total)`.

We use FULL total variation throughout:

    ||zeta||_TV=|zeta|(whole space),

so the distance between probabilities is at most two. The following
properties follow directly from (X1):

    R is homogeneous and concave;
    R(nu_1+nu_2)>=R(nu_1)+R(nu_2);
    |R(nu)-R(nu')|<=||nu-nu'||_TV.                       (X2)

The last assertion holds also for unequal masses, since every loss in
(X1) is between zero and one. Countable superadditivity follows by
integrating a common decision against each summand, then taking the infimum.

If Z is obtained from Y by a Markov kernel conditionally independent of V
given Y, then

    R(Law(V,Z))>=R(Law(V,Y)).                            (X3)

Indeed a decision based on Z becomes a randomized decision given Y, and
its conditional average loss cannot be less than the minimum available
given Y. This argument uses no moment of V. Forgetting a retained cohort
label is another instance of concavity or (X3).

## 2. Statement at the ordinary current-position observation

Let `(X,V)` be an existing conservative original law with the precise
predictable increment-even stable characteristics in (E1) of the first
input. Fix q=2 in its adaptive functional. Let L, nu, B, eta_* be its
structural constants, and let gamma>0 be the constant in (G13) of the
second input. Set

    theta=max{1,2eta_*/nu}, beta=sigma/2 in (0,1),
    epsilon=h^(1/sigma), s=t-theta h.                   (X4)

Choose any fixed Bessel rate satisfying `m epsilon^2<=1`; all constants
below are independent of that choice. There is a structural `K>=L` such
that, whenever `s>=0`, for an independent standard Gaussian G and

    Y_t=X_t+rG, r=K h epsilon,
    pi_y=Law(V_t | Y_t=y), rho_r(y)dy=Law(Y_t),

one has

    int rho_r(y) inf_(|e|=1,a)
                 int ell_epsilon(e.V-a)dpi_y dy>=gamma/2.    (X5)

For a law of mass M, the right side is `(gamma/2)M`. More generally, the
same statement holds for the finite law obtained by weighting the
original paths with ANY nonnegative integrable `F_s`-measurable variable
A. Its mass is `M E A` and its own posterior is used in (X5). This is a
past-cohort assertion, not conditioning on a terminal rare event.

At least a fraction `gamma/(4-gamma)>=gamma/4` of the ordinary noisy-Y
mass has posterior risk at least gamma/4. On each such fiber EVERY unit
normal and scalar center has that truncated spread. If its second
velocity moment exists, its covariance is at least
`(gamma/4)epsilon^2 I`. The risk statement itself has no moment hypothesis.

## 3. Proof: retain the true velocity, remove the forecast by comparison

The adaptive actual-law theorem, restarted at s, gives its full gap by
time t because `t-s=theta h>=2eta_*h/nu`. The geometric input therefore
gives

    int omega(u) R_epsilon(Law(V_t,
             X_t+hu V_t+Lh epsilon G))du>=gamma.       (X6)

The row may retain all pre-s history. Weighting by an integrable positive
`F_s`-measurable variable preserves its subsequent predictable
compensator; this can first be checked for bounded weights and then by
monotone approximation. Consequently (X6) holds for every such weighted
law, with its mass factor retained.

We also use the conditional maximal-increment estimate underlying NGB2:

    P(sup_(s<=l<=t)|V_l-V_s|>R | F_s)
                     <=min{1,C Lambda(t-s)R^(-sigma)}.

Integrating its tail at beta=sigma/2 gives

    E[sup_(s<=l<=t)|V_l-V_s|^beta | F_s]
                          <=C(Lambda theta h)^(beta/sigma). (X7)

This estimates increments, not the incoming velocity, so no moment of
V_s is needed. It also holds under each past-weighted law.

Partition R^d into countably many Borel cells of diameter at most epsilon,
with centers v_j at distance at most epsilon from their cells. On the
past events `A_j={V_s in cell_j}`, (X7) and beta<1 imply

    E[|V_t-v_j|^beta | A_j]<=C_theta epsilon^beta,      (X8)

where `C_theta=1+C(Lambda theta)^(beta/sigma)` is structural. The same
calculation applies after an arbitrary past weight A, since (X7) holds
conditionally on F_s. We may therefore prove (X5) for one normalized
positive cohort and subsequently sum the cohort measures.

For `c=hu`, the forecast observation in (X6) is

    Y_c=X_t+cV_t+Lh epsilon G_1.

Let `r=K h epsilon`, K>=L. Within cohort j, subtract the fixed shift c v_j
and add an independent Gaussian of covariance
`[r^2-(Lh epsilon)^2]I`. The resulting observation Z'_c has conditional law

    Z'_c | (X_t,V_t) ~ N(X_t+c(V_t-v_j),r^2 I).

It is a Markov postprocessing of Y_c, so (X3) gives

    R(Law(V_t,Z'_c | A_j))>=R(Law(V_t,Y_c | A_j)).     (X9)

Compare this JOINT law, retaining V_t, with the ordinary observation
`Z=X_t+rG`. For Gaussians of the same covariance,

    ||G_(r^2)(.-z)-G_(r^2)||_1
       <=min{2,sqrt(2/pi)|z|/r}
       <=C_beta(|z|/r)^beta,                           (X10)

where one may take `C_beta=2^(1-beta)(2/pi)^(beta/2)`.
Condition first on the entire actual pair (X_t,V_t), then integrate
(X10). This is valid despite arbitrary dependence between position and
velocity. Using (X8), uniformly for |c|<=h,

    ||Law(V_t,Z'_c | A_j)-Law(V_t,Z | A_j)||_TV
                          <=C_beta C_theta K^(-beta). (X11)

By (X2), (X9), and averaging in c with omega, the ordinary observation
risk in cohort j is at least

    gamma-C_beta C_theta K^(-beta).

Choose once and for all

    K>=max{L,(2 C_beta C_theta/gamma)^(1/beta)}.        (X12)

This gives gamma/2 for each normalized cohort. Multiply by its mass and
sum. Superadditivity in (X2) permits forgetting the birth-velocity cell
and proves (X5). The argument also proves its asserted arbitrary
past-weighted form. No regular conditional future law, changed feedback
kernel, moment of V_s, or regularity of the observed normal was needed.

The good-fraction and covariance consequences follow from `0<=R<=1`:
if its mean is at least gamma/2, then the mass where R>=gamma/4 is at
least `(gamma/4)/(1-gamma/4)`. On that set, the full squared deviation
dominates the truncated loss for every normal and center.

## 4. Exact coarse localization, with an absolute error

The past-cohort statement implies a useful but limited weighted version.
Let `0<=psi<=1` be a bounded beta-Hoelder function of the spatial output,
with seminorm `[psi]_beta`, and put

    B_s=X_s+theta h V_s, A=psi(B_s).

This A is a legitimate past weight. The current noisy observation is
`Y_t=X_t+rG` as above. By (X7), beta<1, and the pathwise integral bound,

    E|Y_t-B_s|^beta
       <=(theta h)^beta E sup_(s<=l<=t)|V_l-V_s|^beta
                              +r^beta E|G|^beta
       <=C_theta,d r^beta.                            (X13)

The finite joint laws on `(V_t,Y_t)` weighted by A and by psi(Y_t)
therefore differ in full TV by at most

    err=E|psi(Y_t)-A|
                         <=C_theta,d [psi]_beta r^beta. (X14)

Write gamma_0=gamma/2. Apply (X5) to the A-weighted law and use (X2),
including the possible mass difference. Since weighting by a function
of Y alone leaves the velocity posterior at that Y unchanged, we obtain

    int psi(y)rho_r(y) R_epsilon(pi_y)dy
       >=gamma_0 int psi(y)rho_r(y)dy
                          -(1+gamma_0)err
       >=gamma_0 int psi rho_r
                       -C [psi]_beta r^beta.         (X15)

For total mass M, multiply the error by M. More generally (X15) is valid
inside any past-weighted law, with that law's mass in the error.

This is an ABSOLUTE localization error. For a cutoff varying on scale R,
it is `C(r/R)^beta M`, which can dominate the mass of a rare output set.
It is not a relative reverse-Hoelder inequality, a terminal-event
conditioning argument, or a small-set capacity estimate.

## 5. Provenance and the remaining scale debt

NGB already proves, for every Borel normal n(y) and center a(y),

    P(|n(X_t+delta G).V_t-a(X_t+delta G)|<=u)
                <=C min{1,(u/delta^(1/(1+sigma)))^zeta},

after its stated positive age, for all d and sigma and arbitrary initial
tails. At delta=r=K h epsilon this implies an estimate at least as strong
as (X5), after structural changes of constants. Its proof also applies
after past conditioning; it moreover gives quantitative covariance tails
and scale-losing density bounds. Thus ordinary noisy-position spread is
not a new conclusion here. The new route is its derivation from the
adaptive convex forecast envelope and its exact original-law upper
chain rule.

The older NVC statement has a different strength: in d=1, 1<sigma<2,
for its bounded-jump and ground-weight setup, it gives a POINTWISE
conditional variance lower bound at every polynomially observed spatial
point. It must not be replaced by, or confused with, the good-fraction
Gaussian observation statement above.

As h decreases, the guaranteed velocity spread is only
`epsilon^2=h^(2/sigma)`, while the spatial blur is
`r=K h^(1+1/sigma)`. Neither the Bayes-risk transfer nor (X15) removes
that loss. They do not supply an exact-X conditional covariance,
spatial absolute continuity, negative pressure moment independent of
scale, or the target oscillation estimate. A genuinely relative
localization or a stronger original-current estimate remains required.
