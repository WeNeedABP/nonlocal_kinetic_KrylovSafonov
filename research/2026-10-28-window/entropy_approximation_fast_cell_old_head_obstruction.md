# A fine shell can change a rapidly oscillating old head at macroscopic order

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: complete actual-law auxiliary candidate; independent audit requested.
This is NOT a counterexample to the classical Holder target. It proves that
the coefficient-dependent OLD-head modulus in LAR cannot be replaced by a
uniform modulus depending only on ellipticity and annulus separation.
The old coefficient in this test varies with the fine frequency.

## FCO1. Two actual finite-shell families

Work in d=1 with x on the 2pi torus and v on R. Fix 0<sigma<2 and an
isotropic stable generator

    L_0 f(v)=int [f(v+w)-f(v)-1_(|w|<=1)w f'(v)]
                                      |w|^(-1-sigma)dw,

with the usual symmetric interpretation. Write
a0 L_0 exp(i eta v)=-a |eta|^sigma exp(i eta v), a>0.
Let E={1/2<=|w|<1} and L_E be the same generator restricted to E.
Choose fixed nonzero small amplitudes delta and epsilon, within a fixed
strict ellipticity margin around a0. For integers m>=8 define

    k_m^old(x,v,w)=a0+delta cos(x)cos(mv)1_E(w),
    k_m^new(x,v,w)=k_m^old(x,v,w)
                           +epsilon cos(mv)1_(1/m<=|w|<2/m). (FCO1.1)

These are smooth in the base variables, even in w, and uniformly stable
comparable with one common lambda,Lambda. The two annuli have arbitrarily
large separation as m grows. Each law is an actual finite-proposal law:
retain a constant stable lower density on the finite exceptional annuli
and add their bounded finite positive residual kernels, with the constant
baseline outside them. No infinite Borel-coefficient identification is used.
Start both families from uniform x and the same smooth velocity probability
pi(v)=c(1+v^2)^(-(1+sigma/2)/2).

The OLD laws converge weakly on every finite time interval to the free
kinetic law with multiplier a0. The NEW laws converge instead to the
actual kinetic law with multiplier

    k_eff(x,v,w)=a0+delta c_epsilon cos(x)1_E(w),          (FCO1.2)

where c_epsilon is nonzero for sufficiently small nonzero epsilon. In fact

    c_epsilon=-epsilon Q(1)/(2a)+O(epsilon^2),
    Q(1)=int_(1<=|z|<2)(1-cos z)|z|^(-1-sigma)dz>0.      (FCO1.3)

For delta sufficiently small and nonzero, the two limiting spatial
occupations differ. Thus adding one arbitrarily fine bounded shell does
NOT tend uniformly to zero in spatial occupation when the old bounded
coefficient is allowed to vary with m as in (FCO1.1).

## FCO2. A bounded smooth periodic fast-cell corrector

On the velocity circle let

    A_epsilon psi=a0 L_0 psi
             +epsilon cos(y)L_[1,2] psi,
    L_[1,2] psi=int_(1<=|z|<2)[psi(y+z)-psi(y)]
                                          |z|^(-1-sigma)dz.

For small epsilon there are a periodic C2 function psi_epsilon of mean
zero and a scalar c_epsilon such that

    A_epsilon psi_epsilon=cos(y)-c_epsilon,              (FCO2.1)

with uniformly bounded C2 norm. Here is an elementary construction. On
mean-zero periodic C2 functions the inverse of a0 L_0 is bounded in C2: its
negative semigroup integral converges because the stable circle semigroup
has exponentially decaying sup norm on mean-zero functions, and derivatives
commute with it. The exponential bound follows directly by summing the
nonzero Fourier modes of the transition density after time one. The finite
annulus operator and multiplication by cos are bounded in C2. Therefore

    psi=(a0 L_0)^(-1) Pi[cos-epsilon cos L_[1,2]psi]

where Pi subtracts the Haar mean, is a contraction for sufficiently small
|epsilon|. Its fixed point satisfies (FCO2.1) with

    c_epsilon=-epsilon average[cos L_[1,2]psi_epsilon].

At epsilon=0, psi_0=-cos/a. Consequently
L_[1,2]psi_0=Q(1)cos/a, and the displayed formula gives (FCO1.3).
This proves nonvanishing without assuming any smooth dependence of an
invariant law. The scalar is also the invariant cell average of cos, if
one uses the uniquely ergodic finite-perturbation circle process, but that
interpretation is not needed below. For epsilon=0 the same construction
gives c_0=0 exactly.

## FCO3. Actual averaging with a vanishing corrector

Let (X^m,V^m) be either actual family, using the corresponding epsilon
(zero for the old family). For a smooth compactly supported phase-time
test F(t,x,v), apply the jump formula to

    F(t,X^m_t,V^m_t) m^(-sigma)psi_epsilon(m V^m_t).

The constant stable part plus the fine shell, acting on psi_epsilon(mv),
is EXACTLY m^sigma A_epsilon psi_epsilon(mv), by z=mw.
The old annulus contributes only O(1) before the prefactor m^(-sigma).
The product formula has the remaining cross integral

    m^(-sigma)int Delta_w F Delta_w[psi_epsilon(mv)] K_m(dw).

Its absolute value is bounded uniformly in t,x,v by

    C m^(-sigma)int min(1,|w|)min(1,m|w|)
                                          |w|^(-1-sigma)dw
       <= C times { m^(-sigma),           sigma<1,
                    m^(-1)log m,         sigma=1,
                    m^(-1),              sigma>1 }.     (FCO3.1)

The transport and the remaining generator terms carry m^(-sigma) and
are uniformly bounded: v partial_x F has compact velocity support, and
the stable generator of F is bounded. Endpoint correctors are also
O(m^(-sigma)). The compensated martingale's expected quadratic variation
is at most C_T m^(-sigma), since

    int min(1,m|w|)^2 |w|^(-1-sigma)dw=C_sigma m^sigma.

Thus the jump formula proves the actual averaging statement

    int_0^T F(t,X^m_t,V^m_t)[cos(mV^m_t)-c_epsilon]dt
                                              ->0 in L2. (FCO3.2)

The deterministic remainder bounds and the bracket estimate justify the
claimed L2 convergence, including after multiplication by bounded past
cylinder variables in a martingale identity. Localization may first be
used in the jump formula; all displayed estimates are uniform under it.
No derivative of an adapted solution with respect to a jump mark and no
independence of an adaptive residual path is used.

## FCO4. Identification of the two weak path limits

Stable upper bounds give uniform velocity-supremum beta moments for
0<beta<min(sigma/2,1), Aldous increment tightness, and no fixed-time jumps.
The kinetic positions are continuous integrals of velocity, hence the
path laws are tight. These are the same stable-law tightness facts used
in LAR2 and do not use a coefficient regularity estimate.

On a smooth compact phase test f the new fine-shell part obeys

    ||epsilon cos(mv)L_(1/m,2/m)f||infinity
                                <=C ||D_v^2 f||infinity m^(sigma-2).

It therefore vanishes in the limiting martingale equation. The old part
is delta cos(x)cos(mv)L_E f. Use (FCO3.2) with
F=cos(x)L_E f (and a smooth physical-time factor). Because E is bounded,
L_E f has compact velocity support. The old part then converges to
delta c_epsilon cos(x)L_E f.

The remaining limiting generator is continuous on smooth compact tests.
Passing bounded cylinder martingale tests at deterministic continuity
times identifies exactly (FCO1.2). This finite-annulus perturbation of
the constant kinetic stable law is well posed by the ordinary bounded
perturbation/interlacing argument, so every subsequential limit is the
same law. With epsilon=0 its coefficient is the free baseline a0.
With epsilon nonzero its coefficient differs by the fixed nonzero
parameter theta=delta c_epsilon.

## FCO5. The limiting difference is visible in spatial occupation

The distinction is not merely a hidden velocity effect. For the effective
family k_theta=a0+theta cos(x)1_E(w), finite-annulus Duhamel iteration
is analytic in theta on every finite time interval, in total variation.
The perturbation operator has bounded measure norm at most 2nu_sigma(E),
so the quadratic remainder is bounded by C_T theta^2.

Let C_theta(t)=E_theta exp(iX_t). Its derivative at theta=0 is

    dC_theta(t)/dtheta at 0
      =-(1/2)int_0^t Q_E(s) pihat(s)
          exp[-a(t-s)s^sigma-a s^(sigma+1)/(sigma+1)]ds, (FCO5.1)

where Q_E(s)=int_E(1-cos(sw))|w|^(-1-sigma)dw. This is the projected
free Duhamel formula: the spatial cos coefficient supplies mode one
with factor 1/2, the old collision contributes -Q_E(s), and the free
velocity density at time t-s has characteristic function
pihat(s)exp[-a(t-s)s^sigma].

For this pi, pihat(s)>0 for every real s: the identity
(1+v^2)^(-q)=Gamma(q)^(-1)int_0^infinity u^(q-1)e^(-u)e^(-u v^2)du
expresses it as a positive Gaussian mixture. Also Q_E(s)>0 for s>0.
Thus (FCO5.1) is strictly negative for each t>0. Its integral over any
prescribed interval (0,T) is strictly negative. For sufficiently small
nonzero theta, the actual spatial occupation observable

    int_0^T E_theta cos(X_t)dt

is therefore nonzero, whereas it is zero for the free law. Choose fixed
nonzero small epsilon first and then sufficiently small delta so that
theta=delta c_epsilon meets this condition. This proves the claimed
nonvanishing macroscopic occupation difference between the two limits.

## FCO6. What this obstructs, and what it does not

LAR's statement fixes every old coefficient before sending the new shell
to small increments. This example deliberately changes the old coefficient
cos(mv) at the same time. It therefore does not contradict LAR. It proves
that its old-head modulus cannot be uniformly bounded using only the
ellipticity constants, the number of old shells, and their radial locations:
here those data are fixed, while arbitrarily large new-shell separation
still produces a definite occupation change.

The mechanism is an actual nonlinear correlation: the fine shell changes
the fast velocity-cell average, and the coarse coefficient reads that
same fast variable. It survives even though the new shell's action on
every fixed C2 test tends uniformly to zero. A finite old-head generator
with rapidly changing coefficients cannot be passed to a limit merely
by quoting that C2 smallness.

Both families have only TWO exceptional annuli and hence fall within
the repository's already proved finite square-Dini class, with uniform
critical budget. No failure of Holder regularity follows. The precise
new limitation is on promoting a coefficient-dependent diagonal recursion
to a scale-only uniform sparse-annulus theorem. Any such promotion needs
a new argument controlling these fast old/new correlations, or an explicit
uniform old-coefficient approximation modulus in the class definition.
