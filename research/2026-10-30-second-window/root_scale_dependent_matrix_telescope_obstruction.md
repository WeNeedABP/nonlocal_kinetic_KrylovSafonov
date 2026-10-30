# Scale-dependent small-mark matrices need not satisfy the HZS telescope

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary counterdiagnostic; independent reconstruction
requested. The prior below is static, not an actual positive-time
occupation. This is NOT a counterexample to the kinetic target.

The purpose is narrower: even a normalized covariance matrix obtained
from one admissible full stable row, with its bounded logarithmic-scale
derivative, need not obey the coefficient-potential telescope in HZS.
Keeping a fixed coarse velocity observation does not restore that purely
auxiliary statement. A closing proof must use further actual dynamics.

## SMT1. One full elliptic row and its genuine small-mark matrix

Work with periodic position `x in T=R/(2pi Z)` and real velocity v.
Fix `0<sigma<2` and `a>e>0`. Choose distinct positive integers n_j
growing sufficiently fast, and put

    rho_j=n_j^(-1/(1+sigma)),
    k(x,v,w)=a+e sum_j cos(n_j x)
                            1_[rho_j/2,rho_j](|w|).          (SMT1)

Choose the n_j so these annuli are disjoint and their successive radius
ratios are as small as needed below. Since at most one summand is active
at each w, the actual row multiplier is even and lies between `a-e`
and `a+e`. In particular this diagnostic DOES retain the full stable
lower and upper bounds. The kernel is `k |w|^(-1-sigma) dw`.

Its normalized small-mark second moment is the scalar matrix

    B_R(x)=R^(sigma-2) (1/2) integral_(|w|<=R)
                              w^2 k(x,w)|w|^(-1-sigma)dw.    (SMT2)

It lies between `(a-e)/(2-sigma)` and `(a+e)/(2-sigma)`. At almost
every R its exact radial derivative is

    R partial_R B_R=(sigma-2)B_R+k(x,R),                       (SMT3)

so `||R partial_R B_R||_infinity` is bounded uniformly. This is the
same normalized radial control available to the small-mark reduction.

For R between rho_j and a fixed small multiple of rho_j, with no larger
annulus reached, all included annuli are complete and

    B_R(x)=b0+sum_(k>=j) c_k(R) cos(n_k x),
    b0=a/(2-sigma),
    c_k(R)=e [1-2^(-(2-sigma))]/(2-sigma)
                                  (rho_k/R)^(2-sigma).      (SMT4)

The series is absolutely convergent. The j-th coefficient is bounded
below by a positive constant times e on this radius band.

## SMT2. A fixed coarse velocity observation and a fine kinetic Gaussian

Let the latent prior be

    mu=(dx/(2pi)) tensor delta_0(dv).

Fix any coarse velocity standard deviation R0>0. Set

    q=2/sigma-1>0,
    Sigma_tau=integral_0^tau u^q (-u,1) tensor (-u,1) du,
    R=tau^(1/sigma).

For amplitude `theta in [1,2]`, independently observe the prior by

    Y_x=X-tau Z+G_x  (mod 2pi),
    Y_v=Z+G_v,

where `Z~N(0,R0^2)` and `(G_x,G_v)~N(0,2theta Sigma_tau)`. This is
one freely propagated coarse velocity observation plus a fine positive
kinetic Gaussian. The fine velocity radius is of order R, and its
position radius is of order tau R.

Use the invertible output coordinates

    U=Y_x+tau Y_v  (mod 2pi),       W=Y_v.

The coarse variable Z cancels EXACTLY from U. Write

    c=1/(q+1),
    b=1/[(q+1)(q+2)],
    A=2/[(q+1)(q+2)(q+3)].

Then the Gaussian conditional law of the U-noise given W has variance

    s_theta(tau)^2
      =2theta A tau^(q+3)
          -(2theta b tau^(q+2))^2
                         /(R0^2+2theta c tau^(q+1)),         (SMT5)

and conditional mean `beta_theta W`, where

    beta_theta=2theta b tau^(q+2)
                         /(R0^2+2theta c tau^(q+1)).

These formulas follow by integrating `u^q(tau-u)^2`,
`u^q(tau-u)`, and `u^q` on [0,tau], respectively.
In particular, as tau tends to zero, uniformly for theta in [1,2],

    s_theta(tau)^2=2theta A tau^(q+3)[1+O(tau^(q+1))].         (SMT6)

The observed old density is exactly

    m_(theta,tau)(U,W)
       =(1/(2pi)) g_(R0^2+2theta c tau^(q+1))(W),              (SMT7)

where g_s is the one-dimensional centered Gaussian density of variance s.
Thus for every fixed `1<p<2`, the absolute power

    F_(theta,tau)=integral m_(theta,tau)^p

is bounded above and below by positive constants as tau decreases,
uniformly in theta. The fine power edge in this diagnostic does NOT
diverge.

## SMT3. The exact coefficient potential

Pass the coefficient numerator `B_R mu` through that same observation,
write its posterior as `Bbar_(theta,tau)`, and use the HZS-type potential

    V_tau(theta)=integral m_(theta,tau)^p
                                  |Bbar_(theta,tau)|^2.      (SMT8)

For any Fourier mode on the latent position circle, Gaussian regression
and the uniform position prior give

    E[cos(n X)|U,W]
       =exp[-n^2 s_theta(tau)^2/2]
                           cos[n(U-beta_theta W)].           (SMT9)

Integrating the square over the uniform U coordinate makes every pair
of distinct integer frequencies orthogonal, and also kills its cross
term with the constant b0. Equations SMT4 and SMT7 therefore give the
EXACT expression

    V_tau(theta)=Z_p(theta,tau)
       [b0^2+(1/2)sum_(k>=j)c_k(R)^2
                                  exp(-n_k^2 s_theta(tau)^2)], (SMT10)

on the j-th radius band. Here

    Z_p(theta,tau)=(2pi)^(1-p) p^(-1/2)
          [2pi(R0^2+2theta c tau^(q+1))]^(-(p-1)/2).

It is decreasing in theta and remains bounded above and below.
For small tau the conditional variance `s_theta(tau)^2` is also
strictly increasing in theta; this follows either by differentiating
SMT5 or by its uniform expansion and its derivative. Hence every
nonconstant term in SMT10 has the expected nonnegative amplitude
difference. No cancellation between distinct modes is being assumed.

## SMT4. A positive amplitude loss on infinitely many logarithmic bands

Fix a small constant gamma>0 and put

    tau_j=rho_j^sigma,
    I_j=[tau_j,(1+gamma)tau_j].

Choose the radius lacunarity so these intervals are disjoint and so
SMT4 applies throughout each I_j. Since `q+3=2+2/sigma` and
`n_j rho_j^(1+sigma)=1`, throughout I_j

    n_j^2 tau^(q+3)

lies between two fixed positive constants. For all sufficiently large
j, SMT5--6 consequently give constants c1,C1,c2>0 such that

    c1<=n_j^2 s_1(tau)^2<=C1,
    n_j^2[s_2(tau)^2-s_1(tau)^2]>=c2.             (SMT11)

Therefore

    exp[-n_j^2 s_1(tau)^2]-exp[-n_j^2 s_2(tau)^2]
                                  >=exp(-C1)(1-exp(-c2))>0.

The j-th coefficient in SMT4 is uniformly at least c e on I_j.
Since `Z_p(1,tau)>=Z_p(2,tau)>=c>0`, retaining this single positive
term in SMT10 proves

    V_tau(1)-V_tau(2)>=c_* e^2,        tau in I_j, j large.    (SMT12)

As each I_j has logarithmic length `log(1+gamma)`,

    integral_0^(tau_*) [V_tau(1)-V_tau(2)] d tau/tau
                                             =+infinity.    (SMT13)

By contrast, `sup_(theta,tau) F_(theta,tau)<infinity`, and the pointwise
coefficient bound also gives `sup_tau V_tau(1)<infinity`.
Thus this amplitude-difference integral cannot be bounded by a fixed
multiple of its fine entropy or coefficient-potential edge.

## SMT5. What this excludes, and what it leaves open

HZS telescopes amplitude differences because the latent coefficient
numerator is fixed while its covariance changes. Here the latent label
is the GENUINE small-mark covariance B_R from one full elliptic row;
changing tau also changes R. Its bounded logarithmic derivative does
not restore that telescope. A fixed coarse velocity observation does
not erase the effect: the monokinetic latent prior makes the combination
U cancel the coarse velocity noise, leaving precisely the fine spatial
scale on which the coefficient shell can oscillate.

The diagnostic retains finite matrix dimension, bounded ellipticity,
bounded normalized scale derivative, a finite prior, and uniformly
bounded observed absolute power. It is not merely the abstract
unboundedness of point evaluation in an infinite mark Hilbert space.

It does NOT supply an actual kinetic occupation with this static prior
over a positive physical interval. Indeed the positive original jump
activity would immediately evolve the monokinetic velocity prior. It
therefore does not refute a bound using that evolution, the immutable
spatial label, the fresh-source identities, or other actual dynamics.
No admissible classical counterexample or unrestricted theorem follows.
