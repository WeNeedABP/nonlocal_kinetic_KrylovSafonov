# A direct multiscale spatial energy bound from two bounded pair tests

Date: 2026-10-25. Author: `/root/uniform_switching`, with the high-pass
reciprocal-test idea supplied by `/root/fresh_projected_mechanism`.

**Complete auxiliary candidate, author checked; whole independent review
requested.** This proves a critical positive-order spatial Riesz energy for
actual one-dimensional kinetic laws with the full increment-even stable
bounds. It uses no moving center, posterior root, spatial reference-law chain
rule, or branch multiplicity theorem. It does not establish projected
spacetime uniform integrability or the target Holder estimate.

## MSE1. Actual-pair setting and the inverse-velocity input

Fix `d=1`, `0<sigma<2`, and `0<lambda<=Lambda`. Let `(X,V)` and `(Y,W)` be
independent existing nonexplosive actual kinetic processes, with `dX=Vdt`,
`dY=Wdt`. Before a common stopping time tau<=T, their cadlag pure-jump
velocities have zero symmetric compensated drift, no continuous martingale
part, and predictable increment-even jump densities between
`lambda |w|^(-1-sigma)` and `Lambda |w|^(-1-sigma)`. Initial velocities are
bounded by R_0. Arbitrary additional stopping, including domain exit, is
allowed. Stopping overshoots remain in endpoint formulas.

Write `D=X-Y`, `A=V-W`. The difference velocity has predictable even
compensator between2lambda and2Lambda. Independence and absolutely continuous
time compensators exclude simultaneous jumps. The processes need not be
Markov for the argument below.

There exist structural `beta in (0,sigma)` and `kappa=sigma-beta>0` such that

    E int_0^tau |A_t|^(-kappa)dt<=C(1+T).              (MSE1.1)

The value at A=0 is infinity, so the estimate also excludes time occupation
there. Here is the exact input and endpoint convention. VS1–VS3 in
`velocity_slab.md`, blob `3f65b913c359299715b94c7002dc9d2f8d9a5619`, give
a power beta<sigma with

    L (epsilon^2+A^2)^(beta/2)
       >=c(epsilon+|A|)^(-(sigma-beta)).

Its stopped Dynkin estimate is uniform in epsilon, using an endpoint moment
of some order strictly between beta and sigma. Monotone convergence as
epsilon decreases proves (MSE1.1) at this exact exponent, without losing it
through a weaker layer-cake estimate. This is valid at arbitrary common stops.

Optionally, for sigma>1 the independently checked sublinear barrier SVB
(`sublinear_velocity_barrier_20261025.md`, blob
`151c350cd656a8dbadee88bc50f1bc9d625b7c50`) permits beta<1 and
kappa>sigma-1. The proof below only needs (MSE1.1), beta>0 and beta<sigma;
it also works with beta>1. Set

    p=1+beta,       alpha=1-p/(1+sigma)=kappa/(1+sigma)>0.

## MSE2. An N-uniform high-pass pair budget

Fix `r_j=4^(-j)r_0`, j=0,...,N-1, with r_0<=1. Let delta_j>0 be arbitrary
for this subsection. Fix a>1/2 and put

    phi_delta(z)=delta^(-1)(1+z^2/delta^2)^(-a),
    Theta_delta(z)=int_0^z phi_delta(y)dy.

The primitives are bounded by a constant depending only on a. Let chi be a
fixed smooth even function with `0<=chi<=1`, zero on a neighborhood of zero,
and equal to1 outside a slightly larger neighborhood. Its precise thresholds
will be fixed in MSE3. Define

    g_r(A)=chi(A/r)/A,       smoothly zero near A=0,
    H_N(D,A)=sum_(j<N) r_j^p Theta_(delta_j)(D) g_(r_j)(A). (MSE2.1)

For every fixed D and A!=0, geometric summation gives, uniformly in N and
all delta_j,

    |H_N(D,A)|<=C|A|^beta,
    |partial_A^k H_N(D,A)|<=C|A|^(beta-k), k=1,2.      (MSE2.2)

Indeed only scales `r_j<=C|A|` contribute. Derivatives of the cutoff occur
only at `r_j` comparable to |A|; derivatives of1/A cost |A|^(-1-k).
The remaining sum of r_j^p is at most C|A|^p. The same calculation also gives

    ||H_N||_infinity<=C sum_(j<N) r_j^(p-1)<=C r_0^beta. (MSE2.3)

At fixed D, the velocity generator therefore has the uniform bound

    |L_A H_N(D,A)|<=C|A|^(beta-sigma),  A!=0.          (MSE2.4)

For clarity, split its centered jump integral at |w|=|A|/2. On the inner
part, MSE2.2 and Taylor's formula give
`C|A|^(beta-2)|w|^2`, whose stable integral is C|A|^(beta-sigma). On the
outer part, use the amplitude bound
`C(|A|^beta+|w|^beta)`; its stable integral has the same bound because
beta<sigma. The coefficient is held at the actual pair base and bounded by
2Lambda. No derivative or comparison of coefficients is made. At A=0 the
generator is exactly zero by oddness of H_N and increment evenness.

The transport derivative is nonnegative and exact:

    A partial_D H_N
       =sum_(j<N) r_j^p phi_(delta_j)(D) chi(A/r_j).   (MSE2.5)

For finite N, H_N is smooth and bounded; its transport derivative and jump
generator are bounded as well, although those individual bounds may depend
on the smallest scale. Thus stopped Dynkin is legitimate. Rearrange it,
use the uniform endpoint bound MSE2.3, and then MSE2.4/MSE1.1. The result is

    E int_0^tau sum_(j<N) r_j^p phi_(delta_j)(D_t)
                                  chi(A_t/r_j)dt <=C(1+T).   (MSE2.6)

No endpoint p-th velocity moment is used. In fact the new pair tests are
bounded uniformly in N; the velocity moment appears only in the already
proved inverse-occupation input.

## MSE3. A compact relative-velocity bump pays the complementary pairs

Choose a fixed smooth even bump psi, with `0<=psi<=1`, supported in (-2,2),
maximized at zero, and equal to `1-c_*A^2` near zero. There are structural
gamma,c,C>0 such that, for every actual even pair kernel,

    L_A[psi(A/r)]
       <=r^(-sigma)[-2c+C chi(A/r)],                  (MSE3.1)

where chi may be chosen zero on `|A/r|<=gamma/2` and one on
`|A/r|>=gamma` in MSE2.

Here is a direct verification of the negative part. At |A/r|<=gamma,
small increments staying in a fixed concavity ball have nonpositive second
difference. For all other increments the positive second difference is at
most `2[psi(0)-psi(A/r)]<=Cgamma^2`. A fixed annulus, for example4<|w|/r<5,
lands both receiving values outside the bump and gives a fixed negative
multiple of the lower bound. Choosing gamma small makes that contribution
dominate the positive one. Globally, the C2/stable-tail split bounds
|L psi(A/r)| by C r^(-sigma). Enlarging the far constant C proves MSE3.1
also outside the core, including its transition collar.

Now impose the kinetic spatial scale

    delta_j=L r_j^(1+sigma),

with one sufficiently large structural L, and define a nonnegative test

    F_N(D,A)=sum_(j<N) r_j^(p+sigma)
                        phi_(delta_j)(D) psi(A/r_j).  (MSE3.2)

Its uniform bound is

    0<=F_N<=sum_j r_j^(p+sigma)/delta_j
             =L^(-1)sum_j r_j^(p-1)<=C r_0^beta.     (MSE3.3)

Because `|phi_delta'|<=C_a phi_delta/delta` and psi is supported where
|A|<=2r_j, the absolute transport term of the j-th summand is at most

    C r_j^(p+sigma+1) phi_(delta_j)/delta_j
       =(C/L)r_j^p phi_(delta_j).

Choose L so this is smaller than c r_j^p phi_(delta_j). Combining with
MSE3.1 gives the pointwise pair-generator inequality

    (A partial_D+L_A)F_N
       <=-c sum_(j<N) r_j^p phi_(delta_j)(D)
            +C sum_(j<N) r_j^p phi_(delta_j)(D)chi(A/r_j). (MSE3.4)

Again both the test and its transport/collision expressions are bounded for
finite N. Stopped Dynkin, the nonnegativity of the terminal F_N, and the
high-pass budget MSE2.6 now prove

    E int_0^tau sum_(j<N) r_j^p phi_(delta_j)(X_t-Y_t)dt
       <=C(1+T),                                    (MSE3.5)

uniformly in N. There is no final-time collar, because the whole calculation
is a stopped pair identity. No future extension of the time interval is used.

## MSE4. Critical spatial Riesz energy and surviving laws

Fix r_0=1 for the normalized Riesz estimate in this subsection; MSE3.5
is available for that choice. Keeping a variable r_0 would add a
delta_0^(-alpha)T bound on the complementary spatial region below.

Let N increase. The integrands in MSE3.5 are nonnegative and increase, so
monotone convergence yields the same bound for the infinite scale sum.
For `0<|D|<=delta_0`, choose j with `delta_(j+1)<|D|<=delta_j`. Then

    r_j^p phi_(delta_j)(D)
       >=c r_j^p/delta_j
       =c L^(-p/(1+sigma))delta_j^(-alpha)
       >=c_L |D|^(-alpha).                           (MSE4.1)

The factor of L in the middle equality can equivalently be absorbed in c_L;
indeed `r_j^p/delta_j=L^(-p/(1+sigma))delta_j^(p/(1+sigma)-1)`.
At D=0 the infinite sum diverges because p<1+sigma. For |D|>delta_0, the
bounded contribution to a truncated Riesz kernel costs at most C T. Hence

    E int_0^tau min(1,|X_t-Y_t|)^(-alpha)dt<=C(1+T),
    alpha=(sigma-beta)/(1+sigma)>0.                  (MSE4.2)

The value at coincidence is infinity; the inequality includes its exclusion
from product time occupation. This is the critical exponent associated with
the chosen velocity inverse moment, rather than only every exponent below it.

If mu_t is the surviving law of one actual process under any additional
stopping rule, take independent copies and stop the pair at the first of
their stops. Then MSE3.5 becomes

    sum_(j>=0) r_j^p int_0^T int int
             phi_(delta_j)(x-y)dmu_t(x,v)dmu_t(y,w)dt <=C(1+T),  (MSE4.3)

and MSE4.2 is the corresponding integrated spatial Riesz energy of mu_t.
This includes boundary stopping: no field built from the stopped law is
differentiated. The bounded pair tests use only the actual compensators before
the stop and retain all stopping endpoints. The underlying actual-process
existence assumption remains material.

## Provenance and exact limit

The starting point was the receiver charge in WES and the idea of localizing
relative velocities into dyadic shells. The fresh-project worker supplied
the high-pass reciprocal sum that pays the complementary source pairs. The
present author then replaced the root/emission portion by the direct compact
pair bump F_N. This gives the complete two-test proof above and avoids the
moving-root and reference-law restrictions of that intermediate route.

MB1 in `moment_bridge.md` already gave positive correlation dimension and
non-atomicity; WES gave a stronger one-scale spatial pair estimate from its
dispersion input. MSE supplies the direct multiscale sum and its critical
Riesz endpoint. None of these statements implies projected spacetime UI:
singular continuous spatial measures can have finite positive-order Riesz
energy. No bootstrap to arbitrary measurable receiving sets, no backward
oscillation theorem, and no resolution of the exact target is claimed.
