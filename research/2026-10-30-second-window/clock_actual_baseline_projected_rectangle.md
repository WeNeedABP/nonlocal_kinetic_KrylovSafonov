# Actual stable evolution repairs the projected rectangle at quadratic order

Date: 2026-10-30. Author: `/root/same_law_clock`.
Status: complete uniform quadratic-form estimate at the translation-invariant
kinetic stable reference law, with exact smooth finite-shell perturbation
interpretation. Nonlinear transfer to arbitrary rows is not proved.

This continues the frozen-prior obstruction in
`clock_projected_hardy_and_telescope_obstruction.md`. The point is to use
ACTUAL prior evolution, rather than suppressing velocity mixing as that
diagnostic deliberately did. The terminal-independent coefficient labels
are retained throughout.

## ABR1. The actual reference law and its conditional clock distributions

Work on `T^d_x x R^d_v`, with normalized Haar initial X_0 and `V_0=0`.
Use the fixed clock `nu(dq)=c q^(-1-alpha)dq`, `alpha=sigma/2`, and
Gaussian endpoint law `N(0,q I)` at every clock mark. This is exactly
the translation-invariant kinetic stable process.

Conditionally on the clock through a physical time s, with total size
S_s, its velocity is `N(0,S_s I)`. Its position is Haar and independent
of the entire velocity history: conditional on that history, it is just
the independent Haar initial position plus a fixed translation. The
same product statement holds conditionally on the complete clock.

Insert a current clock atom of size q at s by Palm. At an interior point
with remaining operational length `a in (0,q)`, the reference law is

    X uniform Haar,
    M ~ N(0,tau I),       tau=S_s+q-a,
    X independent of M.                                   (ABR1)

Here S_s denotes the strict pre-insertion clock total. The future clock
on `(s,s+h]` is independent of the history through that interior point.
Write

    R_h=sum_(r in (s,s+h]) q_r(1-(r-s)/h)^2,
    C_h=h^2(a+R_h).

Its Laplace transform is PHR3. In particular, for every z>0,

    E S_s^(-z)=C_z s^(-z/alpha),       s>0.                 (ABR2)

## ABR2. Arbitrary bounded current labels and the exact quadratic form

Let B be a scalar bounded coefficient label available at the current
operational point. It may depend on the whole own past, the current
clock size, and the revealed interior bridge. It must be independent
of the future terminal parameter h: it is one fixed current coefficient,
not a family chosen separately for each terminal observation. Assume
`|B|<=1`; matrix labels follow by summing their components.

Condition on the past clock, current q and a. Let

    b(x,v)=E[B | X=x,M=v, past clock,current q,a],
    b_n(v)=integral_(T^d) b(x,v)exp(-i n.x)dx,
    F_n(eta)=integral_(R^d) b_n(v)g_tau(v)exp(-i eta.v)dv.

Normalized Haar measure is used in the spatial integral. Parseval gives

    sum_n |b_n(v)|^2<=1                                   (ABR3)

for almost every v. Observe `Y=X+hM`, then add a Gaussian of covariance
`theta C_h I`. The reference observation density is exactly one. Its
B-weighted density has Fourier coefficients

    F_n(h n) exp[-theta |n|^2 h^2(a+R_h)/2].                (ABR4)

Consequently the amplitude loss of the squared coefficient potential is

    D_(q,a,s,h)
      =sum_(n!=0)|F_n(h n)|^2
          {exp[-theta_0 |n|^2 h^2(a+R_h)]
           -exp[-theta_1 |n|^2 h^2(a+R_h)]},               (ABR5)

where `0<theta_0<theta_1` are fixed. This is nonnegative.

The full quadratic projected rectangle is

    R_T(B)=integral_0^T ds integral nu(dq) integral_0^q da
       integral_0^(T-s) dh E[D_(q,a,s,h)/(a+R_h)].           (ABR6)

Expectation includes the reference past clock, the current history,
and future clock. The bounded label can vary with s,q,a and the current
history. The theorem proved below is

    R_T(B)<=C(d,sigma,theta_0,theta_1,T).                    (ABR7)

It is uniform in all such labels and in arbitrarily many clock-size
bands. This is precisely the information absent from the static-prior
diagnostic.

## ABR3. Removing the amplitude denominator and averaging the future

The elementary mean-value bound

    [exp(-theta_0 zD)-exp(-theta_1 zD)]/D
       <=(theta_1-theta_0)z exp(-theta_0 zD)

applies with `z=|n|^2h^2`, `D=a+R_h`. Future-clock independence and PHR3
therefore bound the h-integrand in ABR6 by a constant times

    sum_(n!=0) |F_n(h n)|^2 |n|^2 h^2
        exp[-c a |n|^2 h^2-c |n|^sigma h^(1+sigma)].        (ABR8)

This step uses the label's independence of h and of the future clock.
It does not replace a random covariance by its mean, which is generally
infinite for this clock.

## ABR4. A mass estimate, uniform even before mixing

Jensen and ABR3 give, at every h,

    sum_n |F_n(h n)|^2
       <=integral g_tau(v)sum_n |b_n(v)|^2dv<=1.            (ABR9)

Putting `xi=|n|h`, the multiplier in ABR8 is at most

    C min(a^(-1),h^(-2/sigma)).                            (ABR10)

Indeed one can separately maximize `xi^2 exp(-c a xi^2)` and
`xi^2 exp(-c h xi^sigma)`. Since sigma<2,

    integral_0^infinity min(a^(-1),h^(-2/sigma))dh
       <=C a^(alpha-1).                                   (ABR11)

Integrating a from zero to q gives `C q^alpha`. Thus a dyadic clock band
`q in [Q,2Q]` has a bound C per unit physical time s. This alone would
leave the logarithmic divergence over the small clock bands.

## ABR5. A directional Plancherel estimate using actual velocity mixing

For `n!=0`, put `e=n/|n|` and define the velocity projection

    phi_n(z)=integral_(e-perp) b_n(z e+w)g_tau(z e+w)dw.

Its Fourier transform at `|n|h` is exactly `F_n(hn)`. Gaussian
factorization and Cauchy--Schwarz in the transverse variables give

    integral |phi_n(z)|^2 dz
       <=C tau^(-1/2) integral |b_n(v)|^2g_tau(v)dv.        (ABR12)

This is why only a one-dimensional velocity mixing factor is needed,
even in dimension d. Summing the right side in n costs at most
`C tau^(-1/2)` by ABR3.

Let

    W_(n,a)(h)=|n|^2h^2
        exp[-c a |n|^2h^2-c |n|^sigma h^(1+sigma)].

Plancherel along the line in direction n gives

    integral_0^infinity W_(n,a)(h)|F_n(hn)|^2dh
       <=C [sup_h W_(n,a)(h)/|n|]
                                      integral |phi_n|^2. (ABR13)

The two exponential factors yield

    sup_h W_(n,a)(h)/|n|
       <=C min(1/(a|n|), |n|^((1-sigma)/(1+sigma))).        (ABR14)

On the torus `|n|>=1`. For `0<a<=1`, maximizing the right side gives

    sup_(n!=0) sup_h W_(n,a)(h)/|n|
       <=C a^(alpha-1/2),           0<sigma<=1,
       <=C,                         1<sigma<2.             (ABR15)

For sigma<=1 the crossover is at
`|n|=a^(-(1+sigma)/2)`; for sigma>1 both factors are bounded by one at
the relevant maximum. Combining ABR12--15 and `tau>=S_s` proves

    integral_0^infinity (ABR8)dh
       <=C S_s^(-1/2) a^(alpha-1/2),  sigma<=1,
       <=C S_s^(-1/2),                sigma>1.              (ABR16)

No spatial regularity of B is assumed. Its Fourier energy is summed
by Parseval rather than bounded mode by mode and then summed.

## ABR6. Summation of all clock scales and the initial physical edge

For a small dyadic band `q in [Q,2Q] subset (0,1]`, integrate ABR16 in
`a in (0,q)` and in nu(dq). Together with the mass bound from ABR11,
the result per unit physical time is

    C min(1,Q^beta S_s^(-1/2)),
    beta=1/2 if sigma<=1,
    beta=1-alpha if sigma>1.                               (ABR17)

Average the past clock using ABR2. The two separate bounds imply

    C min(1,Q^beta s^(-1/sigma)).                           (ABR18)

Its physical time integral on `[0,T]` is bounded, respectively, by

    C Q^alpha,                                  sigma<1,
    C Q^(1/2)[1+log_+(T/Q^(1/2))],              sigma=1,
    C Q^(1-alpha) T^(1-1/sigma),                 sigma>1,   (ABR19)

with the trivial bound CT available when T is below the crossover.
Each displayed expression is summable over `Q=2^(-j)`, `j>=1`.
In particular the initial layer at s=0 is paid, rather than removed by
assuming that a positive time has already elapsed.

Large q is also harmless, but one must retain the finite terminal
horizon. From ABR10,

    integral_0^q da integral_0^T dh
            min(a^(-1),h^(-2/sigma))
       <=C_T(1+log q),       q>=1.                         (ABR20)

To see this, split a at `T^(1/alpha)`: below that value use ABR11;
above it use `T/a`. Since
`integral_1^infinity(1+log q)nu(dq)<infinity`, the large-clock contribution
is finite. This proves ABR7.

## ABR7. Exact quadratic interpretation for actual perturbations

At the reference law, the coefficient matrix is I and every projected
observation density is one. Suppose a smooth finite-shell perturbation
has coefficient `A_epsilon=I+epsilon B+O(epsilon^2)` in the relevant
coefficient measures. Let m_epsilon,theta be its projected density and
Q_epsilon,theta its scalar coefficient-weighted density. For a scalar
component with reference coefficient one, write

    Q_epsilon,theta-m_epsilon,theta
       =epsilon b_theta+O(epsilon^2).

Then the p=1 potential obeys the exact algebraic decomposition

    integral Q_epsilon,theta^2/m_epsilon,theta
      =integral m_epsilon,theta
       +2 integral(Q_epsilon,theta-m_epsilon,theta)
       +integral (Q_epsilon,theta-m_epsilon,theta)^2
                                      /m_epsilon,theta.    (ABR21)

The first two terms are independent of the Gaussian observation
amplitude theta. Since `m_0,theta=1`, their amplitude difference at
quadratic order is exactly

    epsilon^2[integral |b_theta0|^2-integral |b_theta1|^2].  (ABR22)

Thus the first variation of the ACTUAL EVOLVING prior cancels from
this quadratic amplitude loss. The loss is precisely ABR5. This is
not the same as replacing that prior by a static one at nonlinear order.

For finitely many Gaussian-clock bands with smooth state-dependent
variance perturbations, this interpretation is rigorous: outside those
bands the process is the constant stable kinetic process; the modified
bands have finite total clock rate and Gaussian endpoint densities
smooth in epsilon. The usual finite-event conditioning or bounded
generator perturbation gives the needed differentiated finite-dimensional
densities after the positive Gaussian observation. The bound ABR7 for
the quadratic coefficient is uniform in the number and depths of those
bands. No uniform nonlinear remainder as the number tends to infinity
is asserted.

For matrix coefficient perturbations, apply the same calculation
componentwise, subtracting each reference constant component. The
finite sum changes only the dimensional constant.

## ABR8. The lacunary x-only mode: its actual damping factor

For the explicit row `a_q(x)=1+epsilon cos(n_j x)` on the band near q_j
from PHR, the coefficient label is independent of the private current
bridge increment. At the reference process its first-order projected
signal contains

    exp[-S_s n_j^2 h^2/2]
       exp[-(q-a)n_j^2h^2/2].                             (ABR23)

Squaring and averaging the past clock replaces the first factor by

    E exp[-S_s n_j^2h^2]
       =exp[-b s |n_j h|^sigma].                          (ABR24)

At the offending matched scale `h~h_j`, this is `exp(-c s/h_j)`.
Thus the static positive loss survives only in an actual initial layer
of width comparable with h_j.

The entire h-range, not just the matched band, gives the same conclusion.
After the mean-value estimate and future-clock average, its quadratic
rectangle contribution is bounded by

    C integral_(q~q_j)nu(dq) q integral_0^T ds
       integral_0^(T-s) dh n_j^2 h^2
        exp[-c n_j^2 h^2 q-c |n_j|^sigma h^(1+sigma)
                         -b s |n_jh|^sigma].              (ABR25)

Rescale `h=h_j z`, `s=h_j u`, using
`n_j h_j sqrt(q_j)=1`, `h_j=q_j^alpha`. The prefactor is h_j, and the
remaining integral is bounded by

    C integral_0^infinity z^(2-sigma)
                            exp(-c z^2-c z^(1+sigma))dz,

after integrating u. This is finite for all sigma<2. Hence the actual
quadratic contribution is at most `C h_j`, summable over the lacunary
family. It contrasts directly with the constant contribution per band
under the static prior PHR8.

## ABR9. An exact Fourier linear response for one smooth x-only shell

For additional verification, let `I_j` be one finite clock band. The
first variation of its velocity generator has symbol

    b_j(eta)=-(|eta|^2/2) integral_(I_j)q exp(-q|eta|^2/2)nu(dq).

The reference stable generator has symbol `-kappa_sigma|eta|^sigma`,
where `kappa_sigma=b/2^alpha`. In one spatial dimension the n_j Fourier
mode of the first variation of the actual forward law satisfies

    partial_t rhohat - n_j partial_eta rhohat
       =-kappa_sigma|eta|^sigma rhohat
         +(1/2)b_j(eta)exp(-kappa_sigma t|eta|^sigma).

Its exact zero-initial-data solution is

    rhohat(t,eta)=(1/2)integral_0^t
       b_j(eta+n_j(t-r))
       exp[-kappa_sigma integral_r^t
                         |eta+n_j(t-u)|^sigma du]
       exp[-kappa_sigma r|eta+n_j(t-r)|^sigma]dr.           (ABR26)

At the future projection frequency `eta=n_j h`, every velocity
frequency along this backward characteristic has the same sign and
magnitude at least `|n_jh|`; the damping scale in ABR24 is therefore
consistent with the actual forward response. The time/velocity
rescaling `t=h_j tbar`, `eta=q_j^(-1/2) etabar` makes ABR26 dimensionless.
This is an exact linear response for a genuine actual process, not a
frozen-prior approximation.

## ABR10. Scope of the gain and the nonlinear obligation

The static projected amplitude telescope fails even for genuine stable
rows and exact Gaussian bridges. Actual stable prior evolution repairs
the full projected rectangle at QUADRATIC ORDER around the constant row,
for arbitrary bounded terminal-independent coefficient labels. The
repair is a directional Fourier/Plancherel estimate, and its initial
physical time and all clock scales have been paid explicitly.

The key reference property is the product law ABR1. For an unrestricted
row, neither Haar independence of X and M nor a comparable conditional
Gaussian velocity density at a fixed X is available. Global velocity
nonconcentration alone does not replace ABR12 together with spatial
Parseval. A nonlinear weighted version that uses only actual source or
curvature information remains unproved. In particular, the uniform
quadratic bound cannot be promoted to a finite-contrast theorem by
silently discarding higher-order terms or by assuming full phase
density, which is false in the known inherited examples.
