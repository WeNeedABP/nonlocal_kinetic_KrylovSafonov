# Independent reconstruction of positive-diffusion crossover

Date2026-10-27. Reviewer /root, separately from author /root/near_local_audit.
Candidate: all_order_positive_diffusion_crossover_20261027a.md, ADC1–ADC5.
Scope: weighted selection inherited from NLB; the new lower-order tail argument,
crossover transformation, source scaling, and conditional approximation rate.
Verdict: NO_GAP_FOUND within the stated classical class and named local
continuous-viscosity Pucci Liouville input. This is a written mathematical
review, not formal verification or a full-target proof.

## Tail reconstructed without a hidden amplitude assumption

Let rho=r/b, R=c/rho, q=r^(2-sigma), and A>=M rho^beta/2.
For the far exterior,

 q A^(-1) R^(-sigma)
 <= C M^(-1) b^(2-sigma) rho^(2-beta) ->0.

This identity works on either side of beta=sigma. In particular, the
whole-velocity normalization A^(-1) is paid explicitly. On the intermediate
annulus, integrate r^(beta-sigma-1). If beta<=sigma, the bound is
q log R <=r^(2-sigma_+)log(C/r)->0. If beta>sigma, it is
C b^(2-sigma)rho^(2-beta)log(C/rho)->0. The order range is a fixed compact
subset of(0,2); beta<1<2. The test-ball contribution is
O(q eta^(2-sigma)/(2-sigma)) and also vanishes. Thus no tail has been
silently discarded merely because q->0.

## Crossover reconstructed

Take ell=min(rho_0,epsilon^(1/(2-sigma))) and a=ell^2/epsilon.
The kinetic affine map with time scale a, velocity scale ell and spatial
scale a ell transforms epsilon A:D_v^2 into A:D_w^2, and transforms the
jump coefficient into q k with q=ell^(2-sigma)/epsilon<=1.
The source is a h. Since0<epsilon<=1 and ell^(2-sigma)<=epsilon,
ell^2<=a<=ell^sigma. Fixed transformed boxes fit by choosing rho_0 small
with rho_0^sigma small. Their whole-velocity strips are legitimate.

The central d_2 formula transforms exactly: time, velocity, and sheared
space denominators are a^(1/2), ell, and(a ell)^(1/3). Each is >=ell.
Consequently d_2(transformed pair)<=ell^(-1)d_2(original pair).
Pairs with distance O(ell) can be placed in a transformed core using the
later-time center; farther pairs are paid by boundedness. This proves
the claimed epsilon^(-beta/(2-sigma)) upper bound, up to the fixed
rho_0^(-beta) factor. It is not a lower-bound obstruction.

## Rate interpolation

If ||f_epsilon-u||<=Cepsilon^kappa and
|f_epsilon(z)-f_epsilon(z')|<=Cepsilon^(-p)D^beta,
p=beta/(2-sigma), then
|u(z)-u(z')|<=C(epsilon^kappa+epsilon^(-p)D^beta).
Choose epsilon=D^(beta/(kappa+p)). The kinetic exponent is
beta kappa/(kappa+p), and the bounded-core Euclidean exponent is one
third of this. The claimed algebra is correct. The existence of a
structural convergence rate is an explicit unproved premise.

## Scope and next use

The coefficient matrix may be measurable: local Pucci extremal envelopes
are continuous at a smooth test, which is what the essential-norm passage
uses. No continuity of A is assumed. The pure nonlocal target corresponds
to epsilon=0 and is not covered. A useful future bridge must control the
vanishing-diffusion error without presupposing the sought modulus.
