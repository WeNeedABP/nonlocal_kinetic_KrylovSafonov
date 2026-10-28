# Sharpening the saved slab-to-Fourier estimate by an exact Poisson corrector

Date: 2026-10-28. Author: `/root/entropy_approximation`; the full absolute
second-difference route was proposed by `/root` after the paired-shell probe.
Status: new auxiliary sharpening; independent reconstruction requested.
It does not prove projected absolute continuity, Borel label mixing, or the
saved Holder target.

IMPORTANT PRIOR RESULT: `velocity_slab.md`, Git blob
`3f65b913c359299715b94c7002dc9d2f8d9a5619`, VS1--VS5, was read in full.
It already proves all-order positive-power velocity barriers and a
slab-to-oscillatory-source estimate, with exponent
`epsilon/(1+sigma+epsilon)`, and explicitly warns that weak Fourier decay
alone does not give absolute continuity. The present note reuses its exact
barrier and improves the Fourier transfer to `epsilon/(1+sigma)` for the
actual unweighted projected occupation. It also removes bounded slab-center
and initial-velocity assumptions in the actual-law estimate below. These
are sharpenings of that saved route, not a newly discovered route.

## POF1. Parameters and actual-law conclusions

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. Choose p and epsilon as follows.
For 0<sigma<=1 use the p in [sigma/2,sigma) supplied by VS1--VS2, and put
epsilon=sigma-p. Thus 0<p<1. For 1<sigma<2 one may use p=1 and
epsilon=sigma-1, with the convex barrier proved in POF3. More generally
any saved positive-power barrier with p<=1 is admissible.

Let (X,V) be any existing conservative kinetic law, or its restriction up
to a stopping time S<=T, with X'=V, no continuous velocity martingale,
zero symmetric-truncation drift, and predictable even jump density between
lambda and Lambda times |w|^(-d-sigma). Coefficients may depend on the full
past. No initial position or velocity moment is required.

For every omega in R and every xi in R^d with n=|xi|>=1,

    |E int_0^S exp[i(omega t+xi.dot X_t)]dt|
       <=C [n^(-sigma/(sigma+1))
               +T^(p/sigma)n^(-epsilon/(sigma+1))].        (POF1.1)

Constants depend only on d,sigma,lambda,Lambda and the chosen barrier.
The bound is uniform in omega, in the initial law, and in the stopping
rule. It concerns the UNWEIGHTED projected occupation with its actual
physical clock; no velocity cutoff or changed-law comparison is used.

There is a stationary confined corollary. If an actual stationary kinetic
law on T^d x R^d has the same stable characteristics plus the OU drift
-gamma V, gamma>0, then its spatial marginal mu_x satisfies

    |muhat_x(k)|<=C_gamma |k|^(-epsilon/(sigma+1)),
                                  k in Z^d, |k|>=1.       (POF1.2)

This uses the entire measurable kernel class: no finite-rank or shell
factorization is needed. It in particular prevents a uniform nonzero
spatial Fourier bias at frequencies tending to infinity in the proposed
confined paired-Riesz construction. It does not preclude all singular
spatial measures. The OU drift is an explicit extra model assumption.

## POF2. Uniform moments of velocity increments, with no initial moment

Projection onto any unit vector e gives a real even stable-comparable
increment density with constants multiplied by the explicit positive
c_(d,sigma) in VS2. Denote W=e.dot V. For every 0<p<=1 with p<sigma,

    E|W_S-W_0|^p<=C T^(p/sigma).                         (POF2.1)

Indeed choose R=T^(1/sigma). Symmetric truncation writes the stopped
increment as the compensated martingale from |w|<=R and the raw sum of
jumps with |w|>R. Changing the truncation radius adds no drift because
the finite-annulus first moment is zero. The small-jump second moment is
at most C T R^(2-sigma), so its p-moment is at most that quantity to p/2.
Subadditivity of |.|^p and compensation bound the large-jump p-moment by
C T R^(p-sigma). These are both C T^(p/sigma). This also applies to p=1
when sigma>1. Nothing depends on W_0.

## POF3. The saved power barrier now has a uniform-center budget

Write F_r(y)=(r^2+y^2)^(p/2). For p<=1,

    |F_r(y+h)-F_r(y)|<=|h|^p                              (POF3.1)

uniformly in r,y,h: sqrt(r^2+y^2) is one-Lipschitz and the p-power is
p-Holder with constant one. VS1--VS2 give

    L_t F_r(W-a)>=c(r+|W-a|)^(-epsilon)                    (POF3.2)

for their chosen p, uniformly in every deterministic real center a.
For sigma>1 and p=1 the same conclusion holds with epsilon=sigma-1:
convexity makes every centered second difference nonnegative, and the
increments |w|>=L(r+|y|) contribute at least c(r+|y|)^(1-sigma).
The matching absolute generator bound is C r^(-epsilon), by scaling.

Ito's formula for F_r(W-a), subtracting its initial value, is integrable
even if those two values separately have infinite expectations. Its small
jumps have bounded derivative for fixed r and a square-integrable compensated
integral; its large jump increments are bounded by |w|^p and have integrable
absolute sum. The generator is uniformly bounded for each r. Therefore
(POF2.1), (POF3.1) and the nonnegative lower bound imply

    E int_0^S (r+|W_t-a|)^(-epsilon)dt
       <=C E|W_S-W_0|^p<=C T^(p/sigma).                   (POF3.3)

In particular the stopped slab bound is C T^(p/sigma)r^epsilon, uniformly
for ALL centers a and initial laws. This is the precise new initial-data
interface relative to the bounded-center, bounded-start VS3 statement.

## POF4. A free exact Poisson corrector and its absolute jump action

Choose any fixed a0>0 and let a=a0 c_sigma for the one-dimensional stable
operator L0. Define, for real y,

    h(y)=int_0^infinity exp[i y z-a z^(sigma+1)/(sigma+1)]dz,
    m=n^(1/(sigma+1)),
    H_n(y)=-m^(-sigma) h(my).                             (POF4.1)

The exact identity is

    i n y H_n(y)+a0 L0 H_n(y)=1.                          (POF4.2)

To check it, write H_n as minus the time integral of
exp[i n t y-a n^sigma t^(sigma+1)/(sigma+1)]. Its time derivative is
(i n y+a0 L0) applied to itself, and its endpoint values are 1 and 0.
All required derivatives and generator integrals are absolutely controlled
for each n.

For j=0,1,2,

    |h^(j)(y)|<=C_j(1+|y|)^(-j-1).                       (POF4.3)

One direct proof integrates by parts j+1 times in the Fourier transform
of z^j exp[-a z^(sigma+1)/(sigma+1)]. At infinity all derivatives decay
rapidly. At zero its derivatives below order j vanish, its order-j trace
is j!, and its order-(j+1) derivative is locally integrable: after the
polynomial term is differentiated away, the first remaining order is
z^sigma. This argument works for every sigma>0, including noninteger
sigma and sigma<=1. Bounded y are handled by direct integration.

These estimates give the stronger absolute centered-difference bound

    D_sigma h(y):=(1/2)int |h(y+w)+h(y-w)-2h(y)|nu(dw)
       <=C log(2+|y|)/(1+|y|)^(1+sigma).                 (POF4.4)

For |y|=R>=2 and |w|<=R/2 use |h''|<=C R^-3 and integrate w^2 nu,
giving C R^(-1-sigma). For |w|>R/2 the two base values have the same
bound. For a receiving value put u=y+w. On |u|<=2R, bound the increment
kernel by C R^(-1-sigma) and integrate (1+|u|)^(-1), producing log(2+R).
On |u|>2R the integrand is bounded by C|u|^(-2-sigma). Small y use the
bounded h and h''. This proves (POF4.4) without cancelling a measurable
coefficient inside the jump integral.

Scaling exactly cancels the prefactor m^(-sigma):

    D_sigma H_n(y)=D_sigma h(my)
       <=C (1+m|y|)^(-epsilon),                         (POF4.5)

because 0<epsilon<sigma and hence epsilon<1+sigma. This is the full
absolute-jump estimate; it is not restricted to a single convolution shell.

## POF5. Ito with the actual full kernel proves the Fourier bound

Let e=xi/n and b=omega/n. Use the bounded smooth time-dependent test

    Phi(t,x,v)=exp[i(omega t+xi.dot x)] H_n(e.dot v+b).

Projection of the actual kernel and (POF4.2) show exactly

    (partial_t+v.dot grad_x+L_K)Phi
       =exp[i(omega t+xi.dot x)] [1+E_t(x,v)],
    |E_t(x,v)|<=C(1+m|e.dot v+b|)^(-epsilon).             (POF5.1)

Here E_t is (L_(k_e)-a0 L0)H_n. Its bound follows from the FULL stable
upper bound and (POF4.5), so arbitrary dependence on the increment and
base point is allowed. No coefficient derivative or endpoint density is
used. The potentially large transport and time terms cancel before any
expectation is taken.

Localize Ito's formula up to S. Phi is bounded by C m^(-sigma), and its
full drift in (POF5.1) is bounded for each n. Conservativity and bounded
convergence therefore remove the localization; the resulting martingale
is a true integrable martingale. The endpoint contribution is at most
C m^(-sigma). Apply (POF3.3) with r=1/m and center -b:

    E int_0^S (1+m|e.dot V_t+b|)^(-epsilon)dt
                                  <=C T^(p/sigma)m^(-epsilon).

This proves (POF1.1), including its uniformity in omega and the stopping rule.

## POF6. The full-kernel stationary OU consequence

For a stationary law with drift -gamma V, choose any q with p<q<sigma.
The smooth Lyapunov function (1+|v|^2)^(q/2) has stable generator bounded
above by a structural constant, as proved in VS3, while its OU drift is
at most C-c gamma(1+|v|^2)^(q/2). Smooth bounded concave truncations, as
in SSB2, therefore give a uniform invariant q-moment, with no moment
assumed beforehand.

For W=e.dot V, the stationary F_r identity and (POF3.2) imply

    E(r+|W|)^(-epsilon)
       <=C gamma E[W F_r'(W)]
       <=C gamma p E|W|^p<=C_gamma,                     (POF6.1)

where W F_r'(W)=pW^2(r^2+W^2)^(p/2-1) is nonnegative and at most p|W|^p.
The unbounded test is justified by the proved moment and the same jump
integrability as in POF3.

Use the FREE corrector exp(i k.dot x)H_|k|(e.dot v), not an OU resolvent.
The extra drift has the simple pointwise bound

    |gamma W H_n'(W)|
       <=C gamma m^(-sigma) sup_y |y h'(y)|
       <=C gamma m^(-sigma).                            (POF6.2)

Its full generator is therefore bounded after the free Poisson cancellation.
Taking stationary expectations and using (POF4.5), (POF6.1) proves

    |muhat_x(k)|<=C_gamma[m^(-epsilon)+m^(-sigma)],

which is (POF1.2). This argument applies in every dimension through the
one-dimensional velocity projection and imposes no shell structure.

## POF7. Comparison and exact limitation

For a given admissible power barrier, the Poisson corrector replaces the
saved denominator 1+sigma+epsilon by 1+sigma in the Fourier transfer.
For sigma>1 the explicit convex p=1 choice gives exponent
(sigma-1)/(sigma+1); using that same barrier in the earlier cutoff-corrector
argument would give (sigma-1)/(2sigma). For sigma<=1 the structural epsilon
from VS supplies the all-order version here.

The actual-law estimate also permits arbitrary deterministic slab centers,
no initial moment, no velocity cutoff, and a bounded stopping time with its
real overshoot. It does not claim the earlier deterministic PDE boundary
estimate in a different norm, nor manufacture an actual process where none
has been constructed.

Weak Fourier decay, even at this sharper exponent and uniformly in the time
frequency, does not imply a projected L1 density or overlap of Borel colors.
Likewise the stationary OU consequence defeats the proposed persistent
Fourier-bias witness, but singular Rajchman measures are not excluded by
Fourier decay. No conditional-field localization or reset likelihood trace
has been supplied. The original all-time Borel-label/Holder bottleneck
therefore remains unchanged in logical status.
