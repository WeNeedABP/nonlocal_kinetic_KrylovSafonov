# Native posterior spread for general smooth observation kernels

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **GOP**, version 1.
Status: proved refinement; independent exact-hash audit requested.

This note preserves the audited FGP v1 file. It strengthens FGP by
splitting actual jumps at the physical velocity scale rho, instead
of at the fixed radius one. The finite-channel hazard then costs
only a structural constant over the final physical interval of
length rho^sigma. As a result, the spatial observation kernel need
not have stable polynomial tails.

## GOP1. Exact theorem and inputs

Read in full:

- FGP v1, notes/native_fast_ground_preserves_posterior_velocity_spread.md,
  3902f9d13064fc96e82a8d493ba1ed3606bb388b; independent audit
  6fc44cb08da87a014bfa76db65feee64e286b217.
- SPV v1, notes/stable_spatial_observation_has_uniform_posterior_velocity_spread.md,
  a65d5e874a3511d4ceb96be96a482a99716c3874.
- PTC, b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, and NLA v2,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, as cited in FGP.

Use the exact actual natural law and native ground of FGP:

    g(v)=<v>^(-d-sigma),     Q(t,z,w)=q(t,z,w)g(v+w)/g(v),

with the canonical drift in FGP2. The all-mark smooth native q_j
is sufficient; constants are independent of its derivative norms.
Fix

    0<h<=min(t-s_0,1),     rho=h^(1/sigma),
    ell=c h rho,          c>=c_0>0,
    0<=tau<=C_*h.                                         (GOP1)

Let k be any strictly positive C^2 probability density on R^d with

    |D k(z)|+|D^2 k(z)|<=A k(z)  for every z.              (GOP2)

The derivative norms are Euclidean/operator norms. This implies

    e^(-A|e|)k(z)<=k(z+e)<=e^(A|e|)k(z).                 (GOP3)

Let Z have density k independently of the whole actual path, and
observe Y=X_t+tau V_t+ell Z. Then the posterior pi_y of V_t
under the full natural law satisfies

    sup_(|e|=1,b) pi_y{|e.v-b|<epsilon rho}
             <=C epsilon^eta,     0<epsilon<=1,           (GOP4)

where C may also depend on A, and

    eta=beta sigma/[sigma+beta(1+sigma)]>0.                (GOP5)

Here beta is a structural small-natural concentration exponent,
chosen independently of h. The estimate is uniform in y, source
histories at t-h, and an upper bound for c.

It also holds for the original-law endpoint-g measure by the exact
bounded native Feynman--Kac conversion in FGP22. The same theorem,
with no ground transform and with an original PTC exponent beta,
holds for the original increment-even law itself: take g identically
one throughout the proof.

Examples covered by GOP2 include every fixed Student density
c_delta<z>^(-d-delta), delta>0, and the soft exponential density
c exp(-<z>). The Gaussian and compactly supported kernels are
not asserted to satisfy the theorem by this argument.

## GOP2. Exact scale-dependent small/large decomposition

Write beta_v(w)=g(v+w)/g(v). Split the ACTUAL generator at
|w|=rho, a deterministic positive radius fixed during this proof.
The small generator is

    L_(small,rho)^g phi
      =b_rho^g.grad phi
         +int_(|w|<=rho)[phi(v+w)-phi(v)-w.grad phi]
                                      q(w)beta_v(w)nu(dw),

    b_rho^g=int_(|w|<=rho)w q(w)[beta_v(w)-1]nu(dw).       (GOP6)

The complementary finite channel is

    J_rho(t,x,v,du)
       =q(t,x,v,u-v)g(u)/g(v)
          |u-v|^(-d-sigma)1_(|u-v|>rho)du.                (GOP7)

This is an EXACT decomposition, including drift. Indeed

    int_(rho<|w|<=1)w q(w)beta_v(w)nu(dw)
       =int_(rho<|w|<=1)w q(w)[beta_v(w)-1]nu(dw),

because the original even q has zero annular first moment.
Thus the first moment of the annular part of the genuine finite
channel recovers b_1^g-b_rho^g. Keeping b_1^g in the small
generator as well would double-count that term.

The rate of J_rho obeys

    kappa_rho(t,x,v)<=C rho^(-sigma)=C/h.                 (GOP8)

On rho<|w|<=1 use the uniform bound for beta_v(w); on |w|>1
use FGP8's full-tail convolution estimate. Consequently, on every
age a<=h, the killed-small path multiplier lies between e^(-C)
and one. This lower bound is uniform as h decreases.

The original-law case g=1 has b_rho=0 and the same rate bound
directly from the stable upper bound.

## GOP3. The two small-law estimates are uniform in rho

First, the conditional PTC estimate transfers to the even row
truncated at rho. Add an independent symmetric compound Poisson
process with compensator lambda nu1_(|w|>rho). Its total rate is
C/h. On an interval of age a<=h, its no-jump probability is at
least e^(-C), and the completed process is an actual full
increment-even stable-comparable process. PTC therefore gives

    sup_(e,b)P_small{|e.V_(s+a)-b|<r | F_s}
                     <=C min(1,(r/a^(1/sigma))^beta_0).   (GOP9)

Adding this independent process is only an argument for the
uncolored marginal estimate; it is not a replacement of the
native path in a fidelity integral.

For the natural small row, the same jump likelihood as FGP10
has moment exponent bounded by

    C_p int_(|w|<=rho)|w|^2 nu(dw)
                              <=C_p rho^(2-sigma).

On an age a<=h its moment cost is at most
exp(C_p a rho^(2-sigma))<=exp(C_p rho^2)<=exp(C_p).
The drift removed by the likelihood is exactly b_rho^g.
Hölder with one fixed likelihood exponent therefore gives
GOP9 with a structural beta>0 under the natural small law.

Second, use the ballistic increment M in FGP12 and scale
w=rho z. All remaining normalized marks satisfy |z|<=1.
Their coefficient in M is the bounded scalar
B_r=(t+tau-r)/(c h). The principal original-even part is
estimated by a paired second difference. GOP2--3 give its
relative derivative and finite-shift bounds. The multiplier
error beta_v(rho z)-1 is bounded by C rho|z| and multiplies
a first difference. Therefore

    |L_(small,rho)^g k(z_0-M)|<=C h^(-1)k(z_0-M),

    |L_(small,rho)^g[chi(M)k(z_0-M)]|
                                      <=C h^(-1)k(z_0-M),

    |L_(small,rho)^g[chi_R(V-U)k(z_0-M)]|
                                 <=C h^(-1)R^(-sigma)k(z_0-M)
                                                               (GOP10)

for 0<R<=1 and the same cutoffs as FGP13. For the last estimate
split only at |z|=R. On |z|<=R the integrals of the paired
R^(-2)|z|^2 principal term and the rho R^(-1)|z|^2 multiplier
term are at most C R^(-sigma). On R<|z|<=1 the finite-shift
bound GOP3 pays both receiving and sending terms. There is
NO normalized full tail to estimate here.

Conditional Dynkin consequently yields all three estimates
FGP14 with the same u=a/h clock. In particular the old-cohort
posterior bound is still

    C[epsilon^beta u^(-beta/sigma)+u].                    (GOP11)

The canonical drift is retained inside the paired formula,
including when sigma<1. No standalone estimate of that drift
at the normalized spatial scale is used.

## GOP4. Genuine receiving and the young/old split

The frozen receiving measure now has the exact density

    g(U)|U-v|^(-d-sigma)1_(|U-v|>rho)
                    k((y-x-(a+tau)U)/ell),               (GOP12)

up to the bounded two-sided factor q/g(v). The FGP line
argument works at radius rho. From every supported point
on a line in direction e, move outward from e.v for a
distance rho. The segment remains in |U-v|>rho. Along it:

- g varies by a bounded factor since rho<=1;
- |U-v|^(-d-sigma) varies by at most a fixed factor because
  the initial distance exceeds rho;
- the observation argument changes by at most
  (a+tau)rho/ell<=(1+C_*)/c_0, so GOP3 applies.

Thus the line density is at most C/rho times its line
integral, and its relative epsilon-rho slab mass is at most
C epsilon. The cutoff boundary creates no loss.

For a cohort whose genuine J_rho jump has age u h, integrate
GOP10's weighted velocity-increment estimate against GOP12.
As in FGP18, its posterior slab mass is at most

    C[epsilon+R+u R^(-sigma)].                           (GOP13)

For ages u<=u_* choose R=u_*^(1/(1+sigma)). For ages
u>=u_* apply GOP11 on the final age u_*h. The same choice

    u_*=epsilon^[beta sigma(1+sigma)/
                                  (sigma+beta(1+sigma))]

gives C epsilon^eta with eta in GOP5, simultaneously for
all last-event ages. In particular no minimum post-jump age
has been silently imposed.

## GOP5. Full law, native fidelity, and exact limits

Use the positive last-event expansion FGP21, now with
J_rho and the small process killed at kappa_rho. Although
the channel rate grows like h^(-1), its integrated hazard
over the chosen final window of length h is bounded.
Every killed-small cohort therefore differs from its
unkilled version by a positive path factor in [e^(-C),1].
The no-event cohort has age h; every other cohort has the
genuine density GOP12 followed by an actual killed-small
continuation. Adding their common relative bound proves
GOP4 for the complete natural law.

This construction neither conditions directly on a random
last-event time as if it were a stopping time nor changes
the actual dynamics in the final assertion. It is an exact
finite-channel decomposition at a fixed positive rho. The
channel may depend on the chosen observation scale because
it is used to prove an uncolored distributional inequality,
not to transfer a native field by a new controlled law.

FGP22 applies unchanged. Hence the native endpoint-g
original population and its exact natural transform both
have GOP4, and any existing nonnegative native error
budget C alpha+o_j(1) retains this linear power under the
bounded Feynman--Kac factor. The first-source birth time
and immutable bit remain in the initial history.

All pointwise pair-energy and bounded-dispersion
consequences of FGP7 follow with this kernel. A finite
posterior covariance still has the lower scale
c h^(2/sigma)I. Finite second moments are a separate
assumption; the exponentially decaying observation alone
has not been used to assert them for arbitrary initial
phase laws.

The refinement broadens the observation kernels. It does
not remove the matching relation ell>=c_0 h^(1+1/sigma),
make the covariance lower bound independent of h, identify
an instantaneous source value with a descendant value, or
prove the desired unblurred communication estimate.

## GOP6. Derivation provenance

The scale-dependent actual-channel refinement was proposed
and derived by /root/independent_route after the exact FGP
audit. /root/repo_setup was asked separately to stress the
canonical annular drift, the C/h hazard, the truncated PTC
constant, and the receiving line lemma. Any later saved-file
audit should identify that shared discussion explicitly.
