# HHD36 — Decay of the hard-cap logarithmic Hessian and Holder scores

21 November 2026. Author: `/root/height_particles`, with the
Hessian-normalized Fourier-moment step suggested by
`/root/contact_current` during this derivation.
**Auxiliary kernel theorem; independent audit requested.**

HLC32 already proves a globally bounded logarithmic Hessian for the
hard-cap observer. This note strengthens it to decay at infinity,
and hence to a global Holder bound of EVERY positive order below
one for its logarithmic score. The constants are uniform in the
observation age after the exact kinetic scaling. No native current
closure is asserted.

## 1. Exact kernels and statement

Use the normalized symmetric hard-cap phase Levy measures

    mu_h=integral_0^h integral_(|w|<=s^(1/sigma))
              delta_((s-h)w,w) |w|^(-d-sigma)dw ds,
    n=2d.                                                      (H1)

As in NQF32/HLS32, eta is either mu_1, or the signed measure
mu_L-kappa mu_1 for the fixed L,kappa satisfying NQF32. Put

    C(z)=integral [cosh(z.e)-1] eta(de),
    H(theta)=D^2 C(theta),
    p_t=Fourier_inverse exp[t C(i k)].                           (H2)

All jumps are bounded and the absolute second moment is finite.
For the signed choice p_t is positive only in the proved range
t>=T_0; no signed small-time positivity is used. Enlarge this
fixed threshold to cover both choices. The exact sources and
matching audits are listed at the end.

For every 0<delta<1 there is a finite structural C_delta such that

    ||D^2 log p_t(x)||
       <=(C_delta/t)(1+|x|/t)^(-1+delta),
       x in R^n, t>=T_0.                                     (H3)

Consequently, for every x,a,

    |grad log p_t(x+a)-grad log p_t(x)|
       <=C_delta (|a|/t)^delta,                               (H4)

and

    |log p_t(x+a)-log p_t(x)-grad log p_t(x).a|
       <=C_delta t^(-delta)|a|^(1+delta).                      (H5)

These are bounds for the logarithm. Individual density ratios
remain unbounded at remote outputs. A convolution mixture inherits
the LOWER inequality in H5 by Jensen, not a two-sided bound for
its logarithmic Hessian.

## 2. The normalized Fourier moments retain the whole Hessian

Write

    E_theta(k)=C(theta+i k)-C(theta)-i grad C(theta).k,
    I_t(theta)=integral exp[t E_theta(k)]dk.

The exact NQF/HLS estimates give, uniformly in theta and t>=T_0,

    H(theta)>=m_0 Id,
    I_t(theta)>=c t^(-n/2)det H(theta)^(-1/2)>0,                  (H6)

and, on one fixed ball |k|<=r_0,

    |exp[t E_theta(k)]|<=exp[-t k^T H(theta)k/4].                (H7)

For the positive choice these estimates follow by the same local
Gaussian argument directly. For the signed choice they are the
proved NQF tilted comparison and positive centered integral.

The new moment form, retaining H rather than replacing it by m_0,
is for every fixed integer j>=0,

    integral |H(theta)^(1/2)k|^j |exp[t E_theta(k)]|dk
       <=C_j t^(-(n+j)/2)det H(theta)^(-1/2).                  (H8)

On the ball, substitute u=sqrt(t)H^(1/2)k in H7; this gives H8
without any loss of H. On its complement NQF supplies

    |exp[t E_theta(k)]|
       <=exp[-c t exp(beta|theta|)] exp[-c' t F(k)],
    F(k)>=c'' min(|k|^2,|k|^sigma),                           (H9)

where F is the appropriate positive reference symbol. Bounded
jumps give ||H(theta)||<=C exp(M|theta|) and
det H(theta)^(1/2)<=C exp(nM|theta|/2). Also, for t>=1,

    integral |k|^j exp[-c't F(k)]dk<=C_j t^(-(n+j)/2).

The latter follows by a Gaussian integral on |k|<=1 and a
stable-order exponentially damped integral on |k|>1. Multiplying
by ||H||^(j/2) and dividing by the normalization in H8 leaves
at most

    C_j exp[(n+j)M|theta|/2-c t exp(beta|theta|)],

which is uniformly bounded. This proves H8 on the whole frequency
space. The new factor ||H||^(j/2) is explicitly paid; scalar
Fourier moments alone would not give the next matrix estimate.

## 3. Fixed-tilt logarithmic cumulants give a matrix Hessian bound

At a specified x choose the unique real theta with

    grad C(theta)=x/t.                                        (H10)

Keep this theta FIXED while differentiating the exact shifted
Fourier representation in a neighborhood of x. Normalize its
complex moments by I_t(theta). For any real vector xi, H6--H8
give

    |E_complex (xi.k)|
       <=C t^(-1/2)(xi^T H^(-1)xi)^(1/2),
    |E_complex (xi.k)^2|
       <=C t^(-1) xi^T H^(-1)xi.                            (H11)

Here E_complex is only the normalized integral; it is not a
probability expectation. The logarithmic second derivative is
the second complex cumulant, exactly as in HLC32. The affine
factor exp(-theta.x) contributes no Hessian. Therefore

    |D^2 log p_t(x)[xi,xi]|
       <=(C/t) xi^T H(theta)^(-1)xi.                         (H12)

The squared first moment in the cumulant is paid by the first
bound in H11. This proof never differentiates the optimizer
theta(x,t), and uses only fixed-tilt Fourier derivatives already
justified by H8. Positivity of p_t makes its real logarithm
well-defined despite the intermediate complex moments.

## 4. Near-maximal exposed packets strengthen the Hessian lower bound

Let mu_+ be mu_1 for the positive case and mu_L for the signed
case, and let

    h(theta)=sup_{e in supp mu_+} theta.e.

The support is compact and symmetric, and its linear span is
R^n. Hence

    c_0|theta|<=h(theta)<=C_0|theta|.                         (H13)

For every fixed 0<epsilon<1 we claim

    H(theta)>=c_epsilon exp[(1-epsilon)h(theta)] Id.           (H14)

Here the constants may deteriorate as epsilon decreases, but
are independent of theta. Fix a unit direction omega. Since
the interior parameter points in H1 are dense in its support,
choose a nonzero interior point whose projection onto omega
is greater than (1-epsilon/2)h(omega). A sufficiently small
open slope interval times a velocity ball, away from the cap
and origin, stays above this threshold after a small adjustment.
Choose a nonzero smooth positive packet rho supported there
and dominated by mu_+.

The matrix integral ee^T rho(de) is positive definite. A linear
form vanishing on every ((s-h)w,w) in the open parameter box
would have eta+(s-h)xi=0 for all s in an interval, forcing both
phase components to vanish. This argument works also for d>1,
when the individual jump measure is singular in ambient phase
space.

Continuity of h and of the projection makes the packet inequality
rho-a.e. omega'.e>=(1-epsilon)h(omega') valid for every omega'
in a neighborhood of omega. Take a finite cover of the unit
sphere and the minimum of the packets' positive covariance
eigenvalues. Since cosh(theta.e)>=(1/2)exp(theta.e) on these
positive packets, their contribution proves H14 for the positive
measure. In the signed case NQF gives H>=H_+/2, so the same
argument applies without changing the signed measure.

This is stronger than the earlier fixed-positive-projection
packet bound. The packets approach each support maximum to a
FIXED relative accuracy chosen by epsilon; they do not shrink
as |theta| grows.

The absolute measure |eta| is bounded by a structural multiple
of mu_+ on its support, and has finite second moment. Thus

    |grad C(theta)|
       <=C |theta| exp[h(theta)].                            (H15)

One can see H15 directly from |sinh a|<=|a|exp(|a|), using
|theta.e|<=h(theta) by symmetry. Combining H13 with the
elementary bound |theta|<=C_epsilon exp[epsilon h(theta)]
and H10 yields

    1+|x|/t<=C_epsilon exp[(1+epsilon)h(theta)].                (H16)

Equations H14 and H16 imply

    H(theta)^(-1)
       <=C_epsilon(1+|x|/t)^(-(1-epsilon)/(1+epsilon)) Id.
                                                               (H17)

Given delta>0, choose epsilon small enough that
(1-epsilon)/(1+epsilon)>=1-delta. Insert H17 into H12.
This proves H3.

## 5. Integrating the decaying Hessian gives the global remainder

Let a=R e with |e|=1. Along the segment from x to x+a,
|x+s e|>=|s+x.e|. A decreasing even one-dimensional function
has its largest integral over an interval of length R when
the interval is centered at zero. Thus H3 gives

    |grad log p_t(x+a)-grad log p_t(x)|
       <=(C_delta/t) integral_0^R
                         (1+|x+s e|/t)^(-1+delta)ds
       <=C_delta [(1+R/t)^delta-1]
       <=C_delta (R/t)^delta.                               (H18)

This proves H4 simultaneously for small and arbitrarily large
translations. Integrating H4 once more over the segment proves
the two-sided first-order remainder H5. In particular, the
global exponent r=1+delta can be chosen anywhere in (1,2).

## 6. Exact age scaling and compatibility with WNC36

For the actual positive hard-cap observer, fix a,c>0 with
t=a c^(-sigma)>=T_0 and use

    S_h=diag(c h^(1+1/sigma)Id_x,c h^(1/sigma)Id_v),
    K_h(z)=|det S_h|^(-1)p_t(S_h^(-1)z).                       (H19)

Then H5 becomes

    log K_h(z+e)-log K_h(z)-grad log K_h(z).e
       >=-C_delta t^(-delta)|S_h^(-1)e|^(1+delta).             (H20)

For physical vertical increments e=(0,w), or forecast increments
e=(h w,w), put r=1+delta. The right-hand coefficient is bounded
by

    c_h=C_r t^(1-r)c^(-r)h^(-r/sigma).                        (H21)

Convolving K_h against a frozen nonnegative bounded Brier loss
preserves this SAME lower log remainder by WNC36's conditional
Jensen argument. Therefore WNC's original-row conjugate bound
has a negative cost at most

    C_r t^(-(r-1)sigma/r)c^(-sigma)
          h^(-1)u^(p(1-sigma/r)).                            (H22)

For every fixed WTA exponent p=1/q, one can choose

    max(1,sigma)<r<min(2,sigma p),

because q<min(1,sigma). Then p>r/sigma. All constants in H22
are fixed structurally once the observer and r are fixed; the
age power is exactly h^(-1), without an extra age-dependent
amplitude loss.

H22 is a kernel/conjugate compatibility estimate. Applying it
after subtracting the causal copy row requires the exact actual
height bookkeeping. In particular, splitting full original k
into residual k-b and copy b leaves the copied height term

    b {D_g(H,H')B + [g(H')-g(H)][B'-B]}.                      (H23)

The second term is an actual height/physical cross. It is not
automatically a favorable residual-row height drift. HCA's
square-root reserve is a possible payment only with its exact
retained concavity square and source/age ledger. This theorem
does not claim that H23 or the complete native rectangle closes.

## Exact provenance and novelty

- NQF32: `research/2026-11-19-morning-continuation/notes/alternative_nonstable_causal_exact_convolution_factor.md`,
  blob `25eef00f7e38a093d58ed686a7d24bec6afdd986`; matching audits
  `6b48c9cec1c7ad7e96d0db59697733f9356059bc` and
  `1fc7d13b593a42fbb70728f798305c1857c2ea85`. All read in full.
- HLS32: `research/2026-11-19-morning-continuation/notes/alternative_hardcap_logarithmic_relative_derivatives.md`,
  blob `45888cc3a772c172f21c440acb256128158c01d1`; root audit
  `52d51177428f17a43746b9a846de363e280cc32c`. Both read in full.
- HLC32: `research/2026-11-19-morning-continuation/notes/alternative_hardcap_logarithmic_hessian_and_translation_entropy.md`,
  blob `1ebd563ca1b228bb7b1c50e4796836dd92aada3a`; root audit
  `e1c8b3cf07f772f02ad68426c8ff3353fef76d80`. Both read in full.
- WNC36: `particle_weibull_nonaffine_original_row_cost.md`, blob
  `6a6f7d885c48c8fb4185272a5f4b9380f4d5afb9`.

The fixed-tilt cumulant method and uniform logarithmic Hessian are
inherited from HLC32. The additional claims here are the complete
Hessian-normalized Fourier moments H8, near-support lower bound
H14, decaying matrix estimate H3, and global subquadratic
remainder H5. `/root/contact_current` suggested retaining the
full H in the Fourier moments, which removes an unnecessary
theta-differentiation argument. A reviewer independent of that
derivation is requested.

