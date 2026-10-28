# A whole frequency block still loses spatial mass at first order

Date: 2026-10-28. Author: /root/counterexample_probe. Status: complete
finite-response estimate; fresh audit requested. This probes many spatial
and velocity frequencies in one increment shell. It does not construct an
invariant law or assert a uniform nonlinear perturbation expansion.

Inputs read: exact OU mode equations PKM1 in
`entropy_approximation_paired_kinetic_modes.md`; the full-kernel actual-law
Fourier restriction POF; and the established Hilbert-factor/square-Dini
classical closures HHC and EDH. The new point here is an operator norm for
the ENTIRE first spatial response, independent of frequency multiplicity.

## MFR1. Exact forced-response setting

Work in one position dimension, x on the 2pi torus and v on R. Fix
0<sigma<2, a0>0, gamma>0, and the stable OU baseline from PKM1. Write
a=a0 c_sigma>0 and

    phat0(eta)=exp[-a|eta|^sigma/(gamma sigma)].

Use the fixed increment shell 1/m<=|w|<2/m, m>=2, with multiplier

    Q_m(eta)=m^sigma Q(eta/m),
    0<=Q(z)<=C min(|z|^2,1).

Let b(x,v) be a finite trigonometric polynomial, 2pi-periodic in each
variable, with Fourier coefficients b_(n,k). A real bounded b gives the
admissible coefficient a0+epsilon b(x,v) on that shell when epsilon is
sufficiently small; all other increments retain a0. The additional OU
drift is explicitly outside the original zero-drift target.

The first forced equation is

    A_n r_n=L_m[p0 b_n],
    A_n=i n v-gamma partial_v(v .)-a0 L0.

If a differentiable normalized stationary perturbation exists, this is
necessarily its first derivative equation. Here we only use the exact
bounded Fourier resolvent, which defines its zero-velocity-frequency
response. The spatial zero mode has zero first marginal mass by
normalization. For n!=0 write

    rhat_n(0)=sum_k T_(n,k,m) b_(n,k).

Define R_m b(x)=sum_(n!=0) rhat_n(0) exp(i n x).
All spatial/velocity torus L2 norms below use normalized Haar measure.

There is a constant depending only on the fixed OU/stable parameters such
that, uniformly over ALL finite sets of frequencies,

    ||R_m b||_(L2_x)<=C e_sigma(m)||b||_(L2_(x,v)),       (MFR1.1)

where, for m>=2,

    e_sigma(m)=m^(-1/2),                         sigma<3/2,
               m^(-1/2) sqrt(log m),             sigma=3/2,
               m^(sigma-2),                     sigma>3/2. (MFR1.2)

Every one of these tends to zero. For the more restricted carrier
b(x,v)=c(x)cos(mv), with integer m and c any trigonometric polynomial,
the stronger bound is

    ||R_m b||_(L2_x)<=C m^(-1)||c||_(L2_x).             (MFR1.3)

Thus simply increasing the number of spatial frequencies cannot restore
a constant first-order spatial response for a bounded coefficient.

## MFR2. Fourier characteristics as a probability measure

It suffices to treat n>0; reflection gives T_(-n,k,m)=T_(n,-k,m).
Along the OU Fourier characteristic starting at eta=0,

    eta_s=(n/gamma)(1-exp(-gamma s)).

Changing variables u=eta_s in PKM1.5 gives

    T_(n,k,m)
      =-int_0^(n/gamma) Q_m(u) phat0(u-k)
          exp[-a int_0^u z^sigma/(n-gamma z)dz]
                                      du/(n-gamma u).   (MFR2.1)

Put

    q_n(u)=a u^sigma/(n-gamma u),
    S_n(u)=exp[-int_0^u q_n(z)dz],
    mu_n(du)=q_n(u)S_n(u)du,    0<u<n/gamma.

The integral of q_n diverges at n/gamma, so S_n decreases from one to
zero and mu_n is a probability measure. Formula (MFR2.1) becomes

    T_(n,k,m)=-int [Q_m(u)/(a u^sigma)]
                                  phat0(u-k) mu_n(du).  (MFR2.2)

The ratio has its continuous zero limit at u=0 and satisfies

    Q_m(u)/(a u^sigma)
       <=C min(m^(sigma-2)u^(2-sigma),m^sigma u^(-sigma)).
                                                               (MFR2.3)

## MFR3. Uniform density bound along all characteristics

There are fixed U>=1 and C such that, for EVERY n>0,

    dmu_n/du<=C/u  on u>=U.                             (MFR3.1)

Only points u<n/gamma need consideration. Put D=n-gamma u>0 and
B=gamma u/2. The last half of the hazard integral gives

    int_0^u q_n(z)dz
      >=(a/gamma)(u/2)^sigma log[(D+B)/D].

Write A=(a/gamma)(u/2)^sigma, and choose U so A>=2. Then

    q_n(u)S_n(u)
       <=a u^sigma D^(-1) [D/(D+B)]^A.

For A>1, direct differentiation in x=D/B shows

    sup_(D>0) D^(-1)[D/(D+B)]^A
       =B^(-1)(A-1)^(A-1)/A^A <=1/(AB).

Consequently q_n(u)S_n(u)<=2^(sigma+1)/u. This proves (MFR3.1),
including spatial frequencies whose characteristic endpoint approaches
the receiving frequency. No fixed-n asymptotic is used.

On 0<u<U it is enough that mu_n is a probability. In particular no
false uniform density bound is asserted at a small characteristic
endpoint, where that density can be unbounded.

## MFR4. The complete row has a small square-sum

Take m>=2U; the bounded range 2<=m<2U is absorbed in the constant by
the same estimates with the fixed splitting point 2U.
On 0<u<U, (MFR2.3) and the exponential decay of phat0 give

    |low-frequency contribution to T_(n,k,m)|
       <=C m^(sigma-2) exp(-c|k|^sigma).                 (MFR4.1)

On u>=U, (MFR3.1) gives

    |remaining contribution|
       <=C int_U^infinity f_m(u) exp(-c|u-k|^sigma)du,

    f_m(u)=min(m^(sigma-2)u^(1-sigma),
                                      m^sigma u^(-1-sigma)).

Partition the integral into unit intervals. On each such interval with
u>=1, the powers of u are comparable to the corresponding integer
powers, uniformly in m; the minimum retains that comparison. Hence
the integer sequence of these bounds is at most a discrete convolution
of an absolutely summable sequence exp(-c'|j|^sigma) with

    a_j=min(m^(sigma-2)(1+j)^(1-sigma),
                       m^sigma(1+j)^(-1-sigma)),  j>=0,
    a_j=0,                                              j<0.

Young's discrete convolution inequality, together with (MFR4.1), yields

    sum_k |T_(n,k,m)|^2
       <=C[m^(2sigma-4)+sum_(j>=0) a_j^2].              (MFR4.2)

The bound is uniform in n. Splitting at j comparable to m gives

    sum_j a_j^2
       <=C[m^(2sigma-4)sum_(1<=j<=m)j^(2-2sigma)
                                  +m^(2sigma)sum_(j>m)j^(-2-2sigma)].

The second term is O(m^-1). The first is O(m^-1) below sigma=3/2,
O(m^-1 log m) at sigma=3/2, and O(m^(2sigma-4)) above it. This proves

    sup_(n!=0) sum_k |T_(n,k,m)|^2<=C e_sigma(m)^2.      (MFR4.3)

Cauchy--Schwarz separately for each spatial mode, then Parseval in
both torus variables, proves (MFR1.1). This calculation pays frequency
multiplicity through the coefficient's actual L2 budget rather than
through an unsupported bound on each coefficient separately.

If k=m or k=-m, (MFR2.2)--(MFR3.1) give the sharper pointwise bound
|T_(n,k,m)|<=C/m: on u in [m/2,2m] the integrand density factor is
O(1/m), whose convolution with phat0 has bounded integral; outside
that interval the exponential factor is exponentially small in m,
and the bounded ratio in (MFR2.3) plus the probability mass controls
the remainder. The low-u part is covered by the same exponential
bound. Reflection treats n<0 and proves (MFR1.3).

## MFR5. What this excludes, and what is not yet controlled

A bounded b has ||b||_L2<=||b||_infinity, so adding arbitrarily many
spatial and velocity Fourier modes in ONE finite shell does not defeat
the vanishing first-order output. The response operator even extends
boundedly to all L2 periodic b by (MFR1.1); this extension is an
operator statement, not a claim about nonlinear stationary laws.

There is a separate already-established coefficient-class obstruction:
any bounded even correction supported in an annulus of bounded total
logarithmic width has a bounded square-Dini remainder norm, regardless
of how many spatial modes or increment subchannels it contains. EDH
therefore gives a uniform classical Holder estimate for that family.
Multiple annuli remain in that proper class whenever the sum of squared
amplitudes times logarithmic widths is uniformly finite. A proposed
multiscale counterexample must escape that cumulative budget as well.

The unresolved nonlinear issue is precise. No estimate here controls
the second and higher responses uniformly in the roughness of an
already-built invariant density, nor the product of response operators
from an increasing number of shells. A kernel with fixed contrast on
infinitely many positive-width shells can escape the square-Dini
budget. POF still forces uniform Fourier decay of an actual stationary
OU spatial marginal, but does not exclude singular Rajchman/Salem-type
carriers. To pursue that possibility one must construct actual finite-
shell laws, control their nonlinear spatial transfer and tight limits,
and then remove or localize the OU confinement before making any claim
about the original zero-drift classical target.
