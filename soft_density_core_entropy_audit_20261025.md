# Whole review of Gaussian pair-moment transfer and soft density entropy

Reviewer: `/root/backward_coupling`. Date: 2026-10-25.

Complete frozen sources reviewed:

- `gaussian_pair_core_moments_20261025.md`,
  `1fc760b423099b4f21ad941f33473aca996fb6ce`;
- `soft_density_core_entropy_20261025.md`,
  `8ea7c1fbffffbd9124b2f11770e41a55364d54f4`.

**Verdict: NO_GAP_FOUND for GPM1–GPM4 and SDE1–SDE5 in their stated d1,
sigma>1, actual-law and entropy-regularity scopes.** In particular the soft
cutoff does pay its new density-entry terms. Its final density threshold
still diverges as smoothing vanishes, so neither source proves UI or the
original Holder estimate.

## Provenance and dependencies

I read both sources in full, reread the complete CDE dependency at
`8f3bad2bbed49fe68ed4bad5b4ed115dac23068b`, and previously whole-reviewed GCE
and SPD. I authored the antecedent OPI/FDC mechanism and discussed the
above-quadratic moment with the author, so this is a separate written whole
review with shared project context, not a blind audit or formal/external
certification. I independently reconstructed the new Gaussian convolution,
all cutoff derivatives, every Young exponent and the diagonal ODE below.

## A1 — Gaussian pair transfer and robust recentering

Tonelli and `int G_a(x-y)G_a(x-z)dx=G_(2a)(y-z)` give GPM1.1 with precisely
the squared output density m_a^2. SPD then controls its time integral.
There is no claim of an unweighted global P-th endpoint moment.

At a compatible stationary core, the score residual vanishes in a fixed
inner ball and is bounded by C|V-b| outside. Its outside probability is at
most C d. Holder therefore gives
`|u-b|^P<=C d^(P-1) E|V-b|^P`. Taking the fixed core threshold high enough
absorbs this term into the centered P moment. Conditional Jensen gives the
pair moment bound, proving GPM2.1–2.2. Finiteness on the integrated region
follows from the Gaussian pair identity; no undefined mean is used there.

For GPM3, the inner-core variance costs C r^2 d, while the tail costs
`C (M_P^b)^(2/P)d^(1-2/P)`. With `u=2/P`, the ratio in GPM3.2 is exactly
`d^(2-u)(d+kappa)^(-1-epsilon*u)`, bounded by
`d^(1-u-epsilon*u)`. The stated stronger choice epsilon<1-u makes that
exponent positive. Young with conjugate exponents 1/u and 1/(1-u) gives
`r^(sigma(P/2-1))/(M theta^(P/2))`; the powers and high-density factor M^-1
are correct. At the kinetic diagonal the multiplied cost is exactly
`C/(M L^P r^P)`. GPM correctly leaves the flux of a hard density localization
unpaid; SDE is what supplies a replacement.

## A2 — Exact soft-cutoff physical and heat equations

All derivatives of `zeta_M(L)=L-M log(1+L/M)` in SDE1.1 check. The perspective
L=m eta(Z/m) is convex, and composition with increasing convex zeta preserves
convexity. The cutoff and its derivatives vanish outside the canonical
high-core branch.

The conservative vector equation is
`U_t+(bU)_x=S-F_x+(0,K b_x)`. Applying the chain rule gives exactly the
compression coefficient `Phi-gradPhi dot U+Phi_Z K` in SDE1.2. The heat
identity follows from `U_a-U_xx/2=(0,-R)` and has the stated negative Hessian
term. The spatial-flux qualifications remain those of GCE/CDE and the full
law has a finite first moment because sigma>1.

Homogeneity of L gives `grad L dot U=L`. Its Hessian is the rank-one form
`(eta''/m)(-q,1) tensor(-q,1)`. Thus the physical mixed term splits into
`zeta' eta'' W q_x+zeta'' G L_x`, with
`G=eta'W+eta J`, and the compression term is
`zeta'eta'K-B_M`. These equalities retain every new cutoff contribution.
The heat defect splits into exactly the three squares displayed in SDE2.

## A3 — Paying the new terms and checking both profile endpoints

The compatible core gives `|J|^2+|W|^2<=C m^2 d S`. Since eta'' is
nondecreasing on its active interval, the terminal slope eta'(q) has a
triangle of area at least eta'(q)^2/(2 eta''(q)) below it. Thus
`eta'^2<=2 eta eta''` uniformly in kappa. Combining it with
`L zeta''<=zeta'` pays the L_x term by its own heat square and the same
covariance remainder as GCE.

Using `B_M<=zeta'L`, `D>=c m/r^2`, and `K<=C md` gives the two terms
`zeta' m r^2 eta' d^2` and `zeta' m r^2 eta^2/eta'` in the compression
remainder. The inequality eta<=d_core eta' supplies the bound stated in
SDE2.4. Quotients are read as zero where the cutoff derivatives vanish,
or obtained by smooth convex approximation; no singular boundary term is
introduced at the threshold.

For the global tail inequality SDE3.2, substituting
`zeta'<=m eta/M` leaves precisely the profile factor
`eta^u eta'' d^(2-u)/eta'^(1-u)`. Near q=1 it is bounded by a constant times
`d^(1-u-epsilon*u)`. On the transition near q_core, the alternative bound
using S<=(M_P^b)^u leaves a factor vanishing like
`(q-q_core)^(3u-1)`. Since P<3, this exponent is positive. The comparisons
are uniform for kappa in(0,1]; on compact core subintervals the regularized
slopes have uniform positive comparability. These checks justify the global
bound without creating a baseline source on the transition region.

Young then gives the exact right-side factor
`B r^(sigma(P/2-1))/(M theta^(P/2))`. The r^2 core and root terms are
absorbed when theta>=C_* r^(2+sigma). Ordinary killing carries the exact
normalization covariance from CDE3 multiplied by zeta'; first-large-jump
killing instead leaves the separately stated Q P_M cost. Both absorptions
are made only in the announced small-r regime.

## A4 — Parameter drifts and the diagonal ODE

The radius identity is `r E_r=int zeta' eta' K`. Direct differentiation
of zeta in its density parameter gives `-M E_Mparam=int B_M`, where the
subscript here denotes the parameter derivative, not the entropy name.
Also `E<=int zeta' L<=d_core P_M`. These establish all three inequalities
in SDE4.2. A positive radius drift and negative threshold drift both add
positive costs; the proof pays them with collision damping after fixing a
sufficiently small d_core.

On `a=L^2 r^(2+2sigma)`, `M=r^(-k_dens)` and theta=a/r^sigma, the parameter
speeds are exactly those in SDE5. The time-integrated physical endpoint
term is bounded by the entropy range. Multiplying the resulting inequality
by r^sigma leaves

`a G'(a)+c_1 G(a)<=C[r^sigma+r^(k_dens-P)]`.

The exponent in the second term follows from
`r^(sigma P)/(M a^(P/2))=L^(-P)r^(k_dens-P)`.
The nonnegative G is bounded uniformly as a tends to zero, so
`a^(c_1)G(a)` tends to zero and integration from zero is justified. Both
powers on the right are positive. This proves SDE5.2 with constants
independent of the entropy regularization, whose monotone limit is valid.

## A5 — Final tail statement and its limitation

At q<=q_mid, evaluation of the maximizing bump at the ordinary posterior
mean and the bound `1-psi(z)<=C|z|^2` give S>=c r^2. The quadratic Gaussian
pair identity therefore bounds the mass of this region with m>=H by
`C/(H r^2)`. At q>=q_mid, eta has a uniform positive lower bound for all
kappa<=1, and zeta_M(m eta) controls c m once m>=C M. These two facts give
all three terms in SDE5.3, including the power k_dens-2.

The chosen threshold is `C r^(-k_dens)` and diverges at zero smoothing.
The proof does not turn it into a fixed threshold, nor obtain an arbitrary
receiving-set modulus. The source explicitly says its scale-dependent
consequence is weaker than MSE. The new valid content is the closed global
soft-cutoff entropy identity and the paid parameter drifts, not a solution
of the original target.
