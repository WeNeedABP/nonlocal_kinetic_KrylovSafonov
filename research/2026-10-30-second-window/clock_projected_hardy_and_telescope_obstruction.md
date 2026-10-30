# Projected clock rectangles: an exact Hardy weight and a frozen-prior obstruction

Date: 2026-10-30. Author: `/root/same_law_clock`.
Status: complete auxiliary calculation and counterexample. The counterexample
has a genuine uniformly stable-comparable row and exact Gaussian bridges,
but its common frozen pre-jump prior is NOT an actual evolving kinetic law.
It is not a counterexample to the target.

Use `alpha=sigma/2 in (0,1)` and `nu(dq)=c q^(-1-alpha)dq`.
The operational representation and terminal projection are OBC3--5 in
`clock_operational_bridge_and_endpoint_bounds.md`.

## PHR1. The exact projected leverage at an interior bridge point

Suppose the current physical clock atom is at s, has size q, and the
current operational point has remaining length `a in (0,q)`. For a
physical terminal `s+h`, the scalar covariance of the future Gaussian
observation of `X+(s+h-tau)V` is

    C=h^2(a+R_h),
    R_h=sum_(r in (s,s+h]) q_r(1-(r-s)/h)^2.                 (PHR1)

The instantaneous martingale direction is h, so its exact scalar
leverage is

    h^2/C=1/(a+R_h).                                       (PHR2)

In particular it is bounded at a fixed interior bridge point as h
decreases to zero. Replacing it immediately by a deterministic `1/h`
would discard the current jump geometry.

Let `b=c Gamma(1-alpha)/alpha`. Independence and the Poisson Laplace
functional give

    E exp(-theta R_h)
       =exp[-b h theta^alpha/(1+2alpha)].                  (PHR3)

Nevertheless the full clock/Palm average of the leverage is EXACTLY
critical:

    E integral_0^infinity nu(dq) integral_0^q da/(a+R_h)
       =(1+2alpha)/(alpha h).                              (PHR4)

Indeed, the inner integral is `log(1+q/R_h)`, and integration by parts
gives

    integral_0^infinity q^(-1-alpha)log(1+q/R)dq
       =pi R^(-alpha)/(alpha sin(pi alpha)).

Also PHR3 gives

    E R_h^(-alpha)
       =(1+2alpha)/(Gamma(1+alpha)b h).

Use `Gamma(1+alpha)Gamma(1-alpha)=alpha pi/sin(pi alpha)` to obtain
PHR4. Thus the exact constant is `(2+2/sigma)/h`, independently of the
clock normalization c. Clock averaging does not remove the logarithmic
scale measure; a potential difference really must be used.

## PHR2. A genuine class of Gaussian-clock stable rows

In one velocity dimension, let `a_q(x)` be any measurable function with

    0<a_-<=a_q(x)<=a_+<infinity.

Use the fixed clock nu and endpoint kernel

    P_(x,q)=N(0,a_q(x)q).

Its physical jump kernel is

    K_x(w)=integral_0^infinity g_(a_q(x)q)(w)nu(dq).          (PHR5)

It is even. Pointwise Gaussian comparisons give

    sqrt(a_-/a_+) g_(a_- q)(w)
       <=g_(a_q(x)q)(w)
       <=sqrt(a_+/a_-) g_(a_+ q)(w).

After integration, the exact Gaussian-mixture identity gives

    sqrt(a_-/a_+) a_-^alpha |w|^(-1-sigma)
       <=K_x(w)
       <=sqrt(a_+/a_-) a_+^alpha |w|^(-1-sigma),             (PHR6)

with the normalization c chosen as in GTC. Thus these are admissible
full stable rows, not finite-activity surrogates. At a frozen state their
operational bridge is simply Brownian motion with covariance `a_q(x)`.

The same-law clock-marking argument applies to this representation as
well: at an actual jump w, mark q with posterior probability proportional
to `g_(a_q(x)q)(w)nu(dq)`. Its projected compensator is the fixed nu,
and the endpoint conditional kernel is exactly the displayed Gaussian.
This need not be the canonical GTC tail-map representation; it is an
exact uniformly elliptic Gaussian-clock representation of an admissible
row, with simpler explicit bridges.

## PHR3. Lacunary scale labels independent of the terminal time

Work on the spatial circle of length `2pi`, with normalized Haar measure.
Choose rapidly increasing integers n_j, and put

    q_j=n_j^(-1/(alpha+1/2)),
    h_j=q_j^alpha,
    n_j h_j sqrt(q_j)=1.

Choose a fixed small eta>0 so the bands
`I_j=[q_j,(1+eta)q_j]` and `J_j=[h_j,(1+eta)h_j]` are disjoint.
Set

    a_q(x)=1+epsilon cos(n_j x) for q in I_j,
    a_q(x)=1 otherwise,                                    (PHR7)

with one fixed sufficiently small `0<epsilon<1/4`. PHR6 gives one
fixed ellipticity tuple for all these bands. The coefficient label
inside a given bridge is `a_q(x)` and is independent of h.

At EVERY hypothetical pre-jump point use the same frozen prior

    X uniform on the circle,       V=0.                     (PHR8)

This is the deliberately static auxiliary input. It is not asserted to
be preserved by the actual kinetic dynamics.

At bridge fraction `r in [1/4,1/2]`, let the actual interior velocity
be `sqrt(a_q(X)q r)G`. The terminal projection is

    Y=X+h sqrt(a_q(X)q r)G,

and add an independent Gaussian of variance
`theta h^2(q(1-r)+R_h)`. Let m_theta be the resulting density and
Q_theta the corresponding coefficient-weighted density, with weight
`a_q(X)`. Define the HZS coefficient potential

    V_p(theta)=integral Q_theta^2/m_theta^(2-p),    p>=1.    (PHR9)

All densities m_theta are bounded above and below by structural positive
constants, uniformly in q,h,r,R_h and theta in a fixed compact positive
interval. Indeed their conditional Gaussian variances differ from the
fixed variance

    h^2(q r+theta(q(1-r)+R_h))

by a uniformly bounded multiplicative factor. Compare with that fixed
periodized Gaussian and integrate the uniform X prior. In particular

    integral m_theta^p <=C_p                               (PHR10)

at every scale. Thus there is no hidden divergence in the fine entropy
edges of this auxiliary example.

## PHR4. Uniform positive amplitude loss on every matched band

Fix `0<theta_0<theta_1<3/4`, for example `theta_0=1/4`,
`theta_1=1/2`. On q in I_j, h in J_j, and `R_h/q_j in [1,2]`, all
dimensionless variances `n_j^2 h^2 q` and `n_j^2 h^2 R_h` lie in one
fixed compact positive interval.

At epsilon zero, `m_theta=Q_theta=1`. The first variation of their
difference is

    Q_theta-m_theta
      =epsilon exp[-n_j^2 h^2(q r+theta(q(1-r)+R_h))/2]
                    cos(n_j y)+O(epsilon^2).               (PHR11)

The variation of the Gaussian variance cancels from this difference:
the first-order term comes just from the coefficient weight. The
remainder is uniform on the displayed compact dimensionless set,
with all needed derivatives, by the explicit periodized Gaussian
formula. Both densities have mass one after coefficient weighting,
since the spatial mean of a_q is one. Therefore

    V_1(theta)
      =1+(epsilon^2/2)
         exp[-n_j^2 h^2(q r+theta(q(1-r)+R_h))]
         +O(epsilon^3).                                   (PHR12)

It follows, for sufficiently small fixed epsilon, that

    V_1(theta_0)-V_1(theta_1)>=c epsilon^2                  (PHR13)

uniformly on these parameter bands. The same lower bound, with a smaller
c, holds for all p in a fixed interval `[1,1+delta_p]`. One can see this
directly by expanding `Q^2 m^(p-2)`: its quadratic coefficient at p=1
is the one in PHR12, and the additional quadratic coefficients are
`O(p-1)`. The uniform Gaussian derivative bounds control the cubic
remainder. Choose delta_p and then epsilon sufficiently small.

By PHR3 and stable scaling, the event `R_h/q_j in [1,2]` has probability
bounded below uniformly for `h in J_j`, after decreasing eta if needed.
This needs no density theorem: require one clock atom in a compact time
subinterval and a compact positive size interval that puts its weighted
contribution strictly between 1 and 2; require no other atoms above a
small cutoff; and bound the total of the remaining small atoms by Markov's
inequality. The cutoff can make their expectation arbitrarily small.
These independent Poisson events have positive probability, uniformly
over the compact range `h/h_j in [1,1+eta]`.

## PHR5. The full auxiliary projected rectangle diverges

The projected HZS amplitude-loss integrand contains

    [V_p(theta_0)-V_p(theta_1)]/[q(1-r)+R_h].

On the events and bands above, its denominator is at most `C q_j`.
Its integral over the current bridge fraction includes the operational
factor `q dr`. Thus the contribution of band j to

    integral dh E integral nu(dq) integral_0^1 q dr
      [V_p(theta_0)-V_p(theta_1)]/[q(1-r)+R_h]               (PHR14)

is at least a positive constant times epsilon squared, because

    |J_j| ~ q_j^alpha,
    nu(I_j) ~ q_j^(-alpha),
    q/[q(1-r)+R_h] ~ 1.

Summing the disjoint bands proves that PHR14 is infinite, even though
every fine power entropy is bounded by PHR10 and every frozen bridge
is a genuine uniformly elliptic Gaussian bridge of the same admissible
stable row. The coefficient labels are fixed while the terminal lag
is varied. Hence terminal-time independence of those labels alone
does not restore an amplitude telescope after the spatial projection.

The exact missing input is actual evolution of the pre-jump priors.
PHR8 suppresses that evolution. In an actual law, velocity mixing may
attenuate the high spatial-frequency labels before they reach the
terminal projection. The next note investigates that effect at the
translation-invariant kinetic stable law, rather than treating PHR14
as a target counterexample.
