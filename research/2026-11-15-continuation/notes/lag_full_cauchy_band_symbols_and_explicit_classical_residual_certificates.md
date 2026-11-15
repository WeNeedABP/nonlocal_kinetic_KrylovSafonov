# Full Cauchy band symbols and explicit classical residual certificates

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **FRC**, version 1.
Status: exact continuum spectral identity and an implementable a posteriori
certificate for explicit classical target examples. This is finite-scale
calibration, not a target proof or counterexample sequence.

Root supplied the candidate band identity and the direct bounded-source
certificate idea. The lag worker independently derived the full identity,
the physical-transport remainder, and the exact-integer certificate below.
This complements PCE,
`periodic_common_row_semigroup_test_has_an_exact_classical_target_embedding.md`.
The present construction does not require a semigroup/classical-existence
bridge because its function and source are explicit.

## 1. The complete periodized physical mark operator

Fix d=sigma=1, velocity period 2R with R>2, and spatial period L_x>0.
Write pi_R w for the representative of w modulo 2R in [-R,R). Let

    0=a_0<a_1<...<a_B=R

be a fixed finite partition. Assign its endpoints consistently and evenly;
their assignment does not affect any integral. Let q_b(t,x,v) be smooth,
periodic in x,v, and satisfy ONE common pair of positive bounds

    0<lambda_0<=q_b<=Lambda_0.                       (FRC1)

Define the physical kernel, for every w!=0, by

    K(t,x,v,v+w)=(1/pi) q_b(t,x,v) |w|^(-2)
                  when |pi_R w| belongs to [a_(b-1),a_b].       (FRC2)

This retains EVERY physical mark in R, including all receiving tails
and arbitrarily small marks. It is increment-even at its actual sender
and satisfies the target bounds lambda=lambda_0/pi,
Lambda=Lambda_0/pi. No source-receiver symmetry is required. Smoothness
in w is unnecessary: the target permits this measurable band dependence.

For a 2R-periodic test f, partitioning R into translated cells gives the
folded density

    J_R(w)=sum_(j in Z) |w+2Rj|^(-2)
            =pi^2/(4R^2) csc^2(pi w/(2R)),       -R<w<R, w!=0. (FRC3)

The principal value at zero is preserved by this operation. The sum is
absolutely convergent away from zero. One direct proof of the identity
is to compare sum_(j in Z)(z+j)^(-2) with pi^2 csc^2(pi z). Their
principal parts at every integer agree; their difference is entire,
periodic, and bounded on a vertical fundamental strip after removal
of the poles. Both tend to zero as |Im z| tends to infinity (the sum
is O(1/|Im z|)). Liouville's theorem gives equality. Rescaling gives
FRC3. Thus no tail truncation or asymptotic approximation occurs here.

For the mode exp(i pi m v/R), let S_b(m) be the normalized full-mark
band multiplier. It is real, nonpositive, and S_b(0)=0. For m>=1,
put theta_a=pi a_(b-1)/R and theta_b=pi a_b/R. Then EXACTLY

    S_b(m)=-(1/R)[m(theta_b-theta_a)
             +2 sum_(k=1)^(m-1) (m-k)
                         (sin(k theta_b)-sin(k theta_a))/k],   (FRC4)
    S_b(-m)=S_b(m).

Indeed evenness and FRC3 reduce the integral to

    S_b(m)=-(1/R) int_(theta_a)^(theta_b)
                     [sin(m theta/2)/sin(theta/2)]^2 dtheta.

The squared geometric sum equals
m+2 sum_(k=1)^(m-1)(m-k)cos(k theta), including its continuous value
m^2 at theta=0. Integration gives FRC4. Summing ALL bands gives

    sum_b S_b(m)=-pi |m|/R.                          (FRC5)

This is the complete normalized Cauchy symbol -|xi_v|. In particular
the smallest band is not replaced by zero, a grid holding probability,
or a finite-rate approximation.

If f is a finite Fourier series in x,v, then

    L_q f=sum_b q_b(t,x,v) L_b f,
    Fourier_(k,m)(L_b f)=S_b(m) Fourier_(k,m)(f).     (FRC6)

Multiplication by q_b is at the genuine sending (t,x,v). In Fourier
coefficients it is ordinary, unaliased index convolution. It is not
the adjoint convolution of q_b f, and is not a Fourier multiplier
obtained by averaging q_b over its state variables.

## 2. An explicit finite function is already a classical target example

Let f and q_b be finite Fourier series in x,v with coefficients that
are polynomials in t on [0,1]. Assume f is real and FRC1 is certified.
Extend f periodically to every receiving velocity and every x. Define

    h(t,x,v)=partial_t f+v partial_x f-sum_b q_b L_b f,
                                  (t,x,v) in (0,1]x(-1,1)x(-1,1). (FRC7)

Every principal value in this formula exists classically: pairing the
original even marks yields the bounded second difference of f near
zero, and its bounded periodic tail is integrable. The finite symbol
formula shows that L_b f is smooth in the base variables. Thus f is
a bounded classical solution of the EXACT target equation with the
bounded, explicitly defined source h. The global-in-velocity norm is
the actual periodic function norm, not a norm on a truncated tail.

There is no approximation error between FRC7 and a hypothetical
evolution. Whatever errors were present in a numerical profile are
now included in h. The remaining task is to prove useful bounds for
THIS explicit f and THIS exact residual. A numerical grid payoff or
discrimination value cannot be reused after changing the profile
without recomputing the explicit function's own oscillation.

## 3. Bernstein time coefficients and positive coefficient definitions

Use the Bernstein basis B_(j,n)(t)=binomial(n,j)t^j(1-t)^(n-j):

    f(t,x,v)=sum_(j=0)^n B_(j,n)(t)
                 sum_(k,m) f_(j,k,m)
                      exp(i[2pi k x/L_x+pi m v/R]).             (FRC8)

Conjugate symmetry makes f real. Each q_b has the same form, possibly
with its own time degree. Bernstein coefficients are nonnegative
weights summing to one on [0,1]. Their derivative and product rules are

    partial_t sum_j B_(j,n) f_j
                   =n sum_(j=0)^(n-1)B_(j,n-1)(f_(j+1)-f_j),
    B_(j,n)B_(l,m)
       =[binomial(n,j)binomial(m,l)/binomial(n+m,j+l)] B_(j+l,n+m).
                                                               (FRC9)

Exact degree elevation uses
binomial(n,l)binomial(N-n,j-l)/binomial(N,j). These identities allow
all time derivatives, q_b L_b f products, and cancellations in FRC7
to be collected BEFORE taking absolute values.

For a tensor positive definition from bounded grid data, set

    F_n(theta)=(1/n)|sum_(r=0)^(n-1) exp(i r theta)|^2,
    W_(j,n)(theta)=F_n(theta-2pi j/n)/n.

Then W_j>=0, sum_j W_j=1, and W_j(2pi l/n)=1_(j=l). The finite
Fourier coefficients of F_n are 1-|k|/n for |k|<n. Consequently the
tensor interpolant

    q(x,v)=sum_(j,l) q_(j,l)
               W_(j,n_x)(2pi x/L_x) W_(l,n_v)(pi v/R)           (FRC10)

is a smooth finite Fourier function with exactly the grid values and
with min q_(j,l)<=q<=max q_(j,l) EVERYWHERE. Its coefficients are
the discrete Fourier coefficients of the data multiplied by
(1-|k|/n_x)(1-|m|/n_v), for |k|<n_x, |m|<n_v. Tensoring this with
the Bernstein time weights preserves the same bounds. No clipping
of a Fourier interpolant or unproved overshoot assertion is needed.

The additional frequencies in this positive cardinal interpolant are
part of its explicitly defined continuum function. They are retained
in the residual; they are not silently aliased onto a smaller grid.
This positive definition is convenient for q, and also gives
||f||_infinity<=max|f_nodes| if used for f. It need not be the sharpest
approximation of a given numerical profile.

Alternatively, for explicit Fourier coefficients define

    N(P)=max_j sum_(k,m)|P_(j,k,m)|.

Then ||P||_infinity<=N(P). The lower and upper bounds
P_(j,0,0) minus/plus the sum of its nonconstant coefficient moduli,
uniform over j, certify the range of a real q_b. The code accepts
either this direct coefficient definition or the positive nodal one.

## 4. Certify physical v transport without changing the equation

A finite periodic Fourier polynomial cannot equal v on an open
velocity interval. It would be incorrect to declare an arbitrary
periodic Fourier transport to be the target transport. Instead use
the following explicit algebraic approximation only to COMPUTE a
residual bound.

For J>=0 define

    beta_n=binomial(2n,n)/[4^n(2n+1)],
    b_J(v)=(R/pi) sum_(n=0)^J beta_n sin(pi v/R)^(2n+1).        (FRC11)

This is a finite trigonometric polynomial of velocity degree 2J+1.
It is a truncated POWER SERIES for arcsin, not a Fourier partial sum
of the globally nonsmooth function arcsin(sin(theta)). For |v|<=1,
|pi v/R|<pi/2, so arcsin(sin(pi v/R))=pi v/R. The positive beta_n
decrease, and eta=sin(pi/R)<1. Therefore

    sup_(|v|<=1)|v-b_J(v)|
       <=epsilon_J:=(R/pi) beta_(J+1)
                            eta^(2J+3)/(1-eta^2).               (FRC12)

This is exponentially small in J for the fixed R>2. Its Fourier
coefficients can be formed exactly from

    coefficient_(2n+1-2l)[sin(theta)^(2n+1)]
       =i (-1)^(l+n+1) binomial(2n+1,l)/2^(2n+1).

Now form the finite Fourier/Bernstein residual

    h_bar=partial_t f+b_J partial_x f-sum_b q_b L_b f.

The ACTUAL target source is h=h_bar+(v-b_J)partial_x f, so

    ||h||_(L_infinity(Q))
                   <=N(h_bar)+epsilon_J N(partial_x f).        (FRC13)

All cancellations in h_bar are retained exactly at coefficient level.
The transport error is then added with its correct physical-domain
norm. For a spatial frequency of size K it suffices to increase J
like log K to keep this particular error small. This statement does
not say that the OTHER residual terms are small.

## 5. A localized grid can sharpen a certified coefficient bound

The coefficient norm in FRC13 is rigorous but can be conservative.
There is a simple certified improvement requiring no time sampling.
Write h_bar=sum_j B_(j,N)(t)H_j(x,v). On a uniform grid of n_x points
covering one spatial period and n_v midpoint points covering [-1,1],
let G be the maximum of |H_j| over ALL coefficients j and grid points.
Let

    D_x=max_j sum_(k,m)|2pi k/L_x| |(H_j)_(k,m)|,
    D_v=max_j sum_(k,m)|pi m/R| |(H_j)_(k,m)|.

The mean-value theorem and Bernstein positivity give

    ||h_bar||_(L_infinity(Q))
             <=G+[L_x/(2n_x)]D_x+(1/n_v)D_v.                 (FRC14)

Here L_x is the same fixed spatial period as before, while D_x and D_v
are the two displayed derivative bounds. The code names them
period_x, x_derivative_upper, and v_derivative_upper.
The entire spatial torus is covered, while only the actual equation
velocity interval is needed. Its output takes the smaller of FRC14
and the coefficient bound. Raw sampled values without the displayed
derivative remainder would NOT be a certificate.

## 6. The exact norms needed for a target inference

Suppose the calculations give proved numbers M,H and Delta>0 with

    ||f||_(L_infinity(D))<=M,
    ||h||_(L_infinity(Q))<=H,
    |f(z_1)-f(z_0)|>=Delta,

where both z_i lie in (1/2,1)x(-1/2,1/2)x(-1/2,1/2). Let delta be
their Euclidean distance. Any target estimate with exponent alpha
and constant C MUST satisfy

    C>=Delta/[(M+H)delta^alpha].                     (FRC15)

Thus the useful certified quantity is the normalized oscillation
rho=Delta/(M+H), together with the point distance. The source need
not vanish or be a perturbative error. It is part of the target
right-hand side and must be included even for a highly accurate
numerical evolution.

A full refutation would require a sequence with ONE fixed physical
ellipticity tuple and delta_n tending to zero such that

    sup_n rho_n/delta_n^alpha=infinity
                                  for EVERY alpha in (0,1).    (FRC16)

For example rho_n>=delta_n^(epsilon_n), epsilon_n tending to zero,
is sufficient. A residual growing like a fixed positive inverse
power of delta generally prevents this conclusion from a bounded
oscillation; it does not suffice to rule out larger exponents only.
Every single certificate below is finite-scale evidence, not FRC16.

There is a further known scope restriction. HHC,
`../../legacy-root/notes/2026-10-27a/hilbert_factorization_holder_corollary_20261027a.md`,
blob `91d0e17d7e2a61655f7f81243d59059d028f830a`, proves the FULL
classical target with an additional bounded Hilbert factor norm.
The independent HHC audit is blob
`d90945d607b1d944bc9883cee3c8f211d4e1cc13`. For FRC2 take the finite
vector b=(q_1,...,q_B)/pi and the mark vector with one active unit
coordinate. Then

    R_H<=Lambda_0 sqrt(B)/pi.                        (FRC17)

Consequently a family with a bounded number of bands is already in
that proved class, regardless of its spatial/velocity Fourier degree
or time complexity. HHC also allows time-dependent mark factors, so
arbitrarily many sequential updates of a bounded number of templates
do not by themselves escape it. An unrestricted counterexample
sequence through this architecture must lose the uniform Hilbert
factor bound; an increasing band count is necessary here, but is
not sufficient since its minimal factor norm could still stay bounded.

## 7. Exact-integer implementation and material calibrations

Implementation:
`../code/lag_full_cauchy_fourier_residual_certificate.py`.
Its JSON input explicitly defines R, L_x, all bands, all f/q coefficient
or positive-nodal time levels, the transport order, and the two interior
points. Rational strings and decimal strings are interpreted exactly.
No binary floating-point number is used in the certificate arithmetic.

Intervals have integer endpoints divided by 2^bits. Every arithmetic
operation rounds outwards with integer floor/ceiling. Pi is enclosed
using Machin's identity 16 arctan(1/5)-4 arctan(1/239), with rational
alternating remainders. For sin(pi r), rational r is reduced exactly
to a first-quadrant argument, and an interval Taylor sum with an
explicit next-term remainder is used. Fourier coefficient moduli use
integer square-root ceilings. Bernstein products, degree elevation,
and frequency convolutions have no modular wrap or floating FFT.
The printed decimal fields are directed displays of the exact dyadic
bounds; the integer endpoints and bit count are the certificate data.
Each run also records the input and certifier SHA-256 hashes.

The consistency run
`../results/lag_full_cauchy_certificate_self_test.json` checks the
complete band sum through |m|=24, exact positive cardinal interpolation,
reality, and the local arcsin remainder calibration. The analytical
arguments above, rather than sample tests, prove the global bounds.

Two explicit independent calibrations are retained with their complete
input definitions and certificate outputs:

1. `../results/lag_cauchy_eigenmode_profile_input.json` and
   `../results/lag_cauchy_eigenmode_profile_certificate.json` use R=4,
   q_b=1 on four full bands, and

       f(t,x,v)=P_8(t) cos(pi v/4),
       P_8(t)=sum_(k=0)^8(-11t/14)^k/k!.

   The exact identity is h=(P_8'+(pi/4)P_8)cos(pi v/4). The certificate
   gives M<=1 and

       H<=0.000316122316837404670054.

   At t=3/4, x=0, velocities 0 and 1/4, it gives Delta greater than
   0.010658854518135103705321 and distance exactly 1/4. This is a
   finite polynomial classical profile with a small CERTIFIED source,
   without any time-discretized evolution premise.

2. `../results/lag_cauchy_two_band_profile_input.json` and
   `../results/lag_cauchy_two_band_profile_certificate.json` use f=cos(pi v/4),
   bands [0,1] and [1,4], and q_1=2+cos(2pi x), q_2=2-cos(2pi x).
   These are different state-dependent band coefficients in [1,3].
   Direct calculation gives

       h=[pi/2-(pi/8)cos(2pi x)]cos(pi v/4),
       ||h||_(L_infinity(Q))=5pi/8.

   The interval certificate recovers the matching upper value
   1.96349540849362077403916. This checks the genuine sender product
   and the independent full-band multipliers, not just a constant
   reference symbol.

Both calibrations lie within HHC and are not claimed as anomalous
regularity examples. The new usable deliverable is the exact
full-mark residual test: a promising smooth profile from the common-row
experiment can now be made into a completely specified classical
target example, with every norm and oscillation needed for FRC15
verified independently of its numerical construction.

