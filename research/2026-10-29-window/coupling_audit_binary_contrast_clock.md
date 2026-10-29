# Independent reconstruction of the original-law contrast clock

Date: 2026-10-29. Reviewer: /root/coupling, a distinct live agent from
/root/binary_current. This is written LLM mathematical scrutiny, not formal
verification or external expert certification.

CANDIDATE_VERSION: `binary_original_law_contrast_clock.md`, Git blob
fb2e20dbd91e1c47bc583e757cc92b622ba3a33c.

SCOPE_CHECKED_AND_NOT_CHECKED: OCC2--4, including the mark-resolved bound,
the small-contrast exponent, the original-law receiver classifier, its
explicit exponential scale, the positive-h diagonal inequality and Jensen
lower bound. The displayed OCC1 sharp-family bounds are treated as supplied
inputs from MRP; this review does not re-audit MRP's entire original
construction. SAC2--3 and the SFC identities were read and reconstructed as
needed for the current calculation. NAD's use of the LSP limit is not needed
for OCC3 and is not imported here. No upper bound closing the new normalized
clock, and no exact-target resolution, is certified.

VERDICT: NO_GAP_FOUND in the reviewed scope.

## 1. The centered current and coefficient normalization

Let d_+=b(o+w)-b(o), d_-=b(o-w)-b(o), v=b(1-b), and
c=v delta k. Symmetric mark pairing gives

    j=c(d_++d_-)-(a/2)(d_+^2+d_-^2).

The small-mark Hessian estimate gives j<=C_s v^2 |delta k| |w|^2/rho^2.
For every mark, write j as one half of the sum of
2c d_±-a d_±^2 and complete each square. The result is
j<=c^2/a=v^2 |delta k|^2/a, with no missing factor two.
Taking the minimum of these two valid upper bounds yields OCC2.3 after
integration. The actual residual coefficient is k-A, whose lower bound is
at least lambda/2, while the between-tag contrast is unchanged by subtracting
the deterministic A.

The scale change w=h^(1/sigma)z makes h nu(dw) dimensionless. The quadratic
small-mark estimate is integrable because sigma<2; the large-mark estimate
is integrable because sigma>0. Thus Gamma is bounded structurally. Since
v<=1/4, A2<=D/4 and N<=C A2/D<=C/4 follow exactly. Finiteness of the
signed current comes separately from the ordinary score estimates, not
from its one-sided bound.

For omega<=ell:=lambda/2 and C_s>=1, the crossover
r0=sqrt(omega/(C_s ell)) lies below one. Radial integration gives

    C_s omega r0^(2-sigma)/(2-sigma)
       +(omega^2/ell) r0^(-sigma)/sigma
       =C_(sigma,C_s) ell^(sigma/2-1) omega^(2-sigma/2).

The angular surface factor is structural. This confirms OCC2.5 and its
conditional nature.

## 2. The classifier genuinely uses the original jump energy

Jensen bounds |m_alpha-I|^2 by the absolute receiver average of
|b_alpha(t,X_t,a)-I|^2. Splitting through the departure value costs only
a factor two. On |V_t|<=R and a in B1, the exact original jump density
is at least lambda(1+R)^(-d-sigma). Changing variables w=a-V_t therefore
bounds the receiving part by C(1+R)^(d+sigma) times the supplied ORIGINAL
jump energy. The departure part is O(alpha), since b_alpha and I lie in
[0,1] and the squared error is no larger than the absolute error.
No finite channel is suppressed and no changed-law occupation estimate is
used.

The lower and upper level sets are separated by
exp(-p C1)(3/4)^(p/alpha). If the clean position lies in its tag's level
set and the spatial noise is smaller than one third of that separation,
the nearest-set classifier returns the correct tag. If one level set is
empty, choosing the other set's tag is the appropriate constant rule; if
both are empty, the clean-error event already occurs. These choices make
the empty-set convention explicit without changing any estimate.

For h_alpha=exp(-L/alpha), L=sigma[1+log(4/3)], the moment/error exponent
is exactly

    h_alpha^[beta p/sigma] delta_alpha^(-beta)
          =exp(beta p C1) exp(-beta p/alpha).

Thus the claimed exponential noise error has the correct sign and constants.
The clean classifier error integrated in time is at most
C alpha(1+R)^(d+sigma)+C R^(-beta). Taking
R=alpha^(-1/(d+sigma+beta)) gives exponent
theta=beta/(d+sigma+beta), as stated. Full-phase conditioning can only
reduce the risk relative to this position-only estimator; dependence
between the reference copy's spatial and velocity components is irrelevant.

## 3. The positive-h overlap and the diagonal budget

The uniform phase moment and tag masses choose one fixed latent compact
ball carrying at least p_*/2 of each tag. Strict positivity and continuity
of the same g_H give a positive lower bound on each tagged observation
density on one fixed observation ball. Its total density is bounded by
||g_H||_infinity. Integrating p0 p1/(p0+p1) proves the structural c_H>0
uniformly in alpha and physical time.

For the immutable tag, its tag-weighted measure follows the same physical
transport/jump flux with the tag carried as a latent constant. There is no
live-field cross term or clipped-field source. The actual SFC residual
identity is therefore (partial_t-partial_h)D=-T_res. On
z(h)=D(t0-h,h), the chain rule has the sign

    z'(h)=T_res(t0-h,h)<=z(h)N(t0-h,h)/h.

Positive-h continuity of D and the locally integrable directional derivative
justify the absolutely continuous representative on almost every diagonal.
On each compact h interval it is strictly positive, so division by z is
legitimate. The resulting logarithmic endpoint inequality has the direction
used in OCC4.

Finally, J=[a,b] with 0<H<a and b<=T ensures all shifted times
t0-h_alpha and t0-H remain in [0,T]. Jensen gives

    integral_J log D(t0-h_alpha,h_alpha) dt0
      <= |J|log[(1/|J|)integral_J D(t0-h_alpha,h_alpha)dt0]
      <= theta |J|log alpha+C_J.

Combining with D(t0-H,H)>=c_H proves OCC4.3. The bound
N<=C A2/D then gives OCC4.4 with a positive structural factor. No moving-time
pointwise risk estimate, alpha/h limit exchange, or unproved killing
identity is used.

ISSUES: none in this reviewed scope. The unresolved obligation is an upper
bound on the SAME normalized coefficient-reveal clock (or another actual-law
communication mechanism); raw Dini risk does not supply that upper bound.
