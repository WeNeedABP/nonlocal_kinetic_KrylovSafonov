# A finite-activity row perturbation pays the actual harmonic receiving trace

Date: 2026-11-16 UTC. Author: `/root/native_information`.
Identifier: **FNT26**, version 3.
Status: complete proper-class candidate; independent audit requested.
Every dimension d>=1 and every 0<sigma<2.
Version 1 is preserved in versions/ at exact blob
0c1c46dc1dd1b63c21fe780f75d33a5ee41aed2e. Section 1a now identifies
the bounded-perturbation kernels pointwise at every initial state,
including the actual natural backward leg for bounded Borel tests.
Version 2 is preserved in versions/ at exact blob
e235e3e2f88ebf5590aee935db4fbb969e66197b. Version 3 records the
raw native Levy-measure normalization explicitly in the Gaussian proof;
the estimates and their scopes are unchanged.

This is an ACTUAL same-natural-law theorem, not a reference substitution.
It pays the instantaneous genuine product-source energy of the common
harmonic U, and then the actual propagated cross term against bounded
full phase tests. The additional hypothesis is a uniformly finite
absolute residual activity relative to ONE constant stable row. It is
not supplied by the unrestricted target hypotheses.

## 1. Exact additional hypothesis and native data

At one native classical stage write the original even row as

    q(t,x,v,w)=a0+b(t,x,v,w),        a0>0,
    lambda<=q<=Lambda,
    K:=sup_(t,x,v) int |b(t,x,v,w)|nu_sigma(dw)<infinity.   (FNT1)

The residual b may be signed. Its finite absolute activity, rather
than a common deterministic mark envelope, is the hypothesis. Since
b is even, its finite small-mark compensation drift is zero. Thus
the exact original generator is A_q=A0+L_b, where

    A0=v dot grad_x+a0 L0,
    L_b F=int b(t,x,v,w)[F(x,v+w)-F(x,v)]nu_sigma(dw).

Keep the native Student ground and genuine constant reset receiver:

    r(v)=c< v >^(-d-sigma),       g(v)=epsilon0 r(v),
    eta_g(v)=g(v)^2/Z,           Z=int g(v)^2dv,
    Q_g(v,w)=q(v,w)g(v+w)/g(v).

The natural generator includes its exact canonical drift and obeys

    A^g F=g^(-1)A_q(gF)-V_g F,
    V_g=L_qg/g,       |V_g|<=C.                           (FNT2)

Let 0<=U<=1 be the SAME bounded classical natural harmonic reward
adjoint, (partial_t+A^g)U=0, before the fixed future reward. Every
source time considered below has at least a fixed gap Delta>0
before the end of this harmonic strip.

Let dS=ds E_parent alpha_s be the actual finite source measure,
retaining its immutable bit I, birth history and positions X_s.
The gate alpha_s is nonnegative, bounded and independent of the
fresh receiver. Write M_S=int dS and

    delta=int dS int eta_g(v)|U(s,X_s,v)-I|dv.             (FNT3)

The exact receiving work is

    E_src=int dS int eta_g(v)Q_g(s,X_s,v,w)
                                  |Delta_w U|^2dv nu(dw). (FNT4)

For every fixed 0<p<1/2,

    BOX:
    E_src<=C_p(1+K+Delta^(-1)) M_S^(1-p) delta^p.         (FNT5)

An explicit convenient choice is p=1/3. A quantitative endpoint
optimization also gives, for 0<delta<=M_S,

    E_src<=C(1+K+Delta^(-1)) sqrt(M_S delta)
                                  log(e^2 M_S/delta).    (FNT6)

If delta=0, E_src=0. All constants are independent of individual
coefficient/field derivatives and of the parent spatial law. The
full physical receiving tails are retained.

## 1a. Pointwise actual kernels under a bounded signed residual

This paragraph also covers a Borel row in FNT1; it does not rely on
an almost-everywhere spatial realization of a backward solution.
On bounded Borel phase functions, B_t=L_(b_t) is a bounded kernel
operator with ||B_t||<=2K. The time-ordered Dyson series around S
has its n-th term bounded in operator norm by

    (2K)^n(t-s)^n/n!.

Its sum is a jointly measurable finite kernel and satisfies BOTH
pointwise Volterra identities

    P_(s,t)=S_(t-s)+int_s^t S_(r-s) B_r P_(r,t)dr,
    P_(s,t)=S_(t-s)+int_s^t P_(s,r) B_r S_(t-r)dr.        (FNT1a)

Absolute convergence justifies the two orders. Either identity has
a unique uniformly bounded kernel solution on every finite interval,
by iteration or Gronwall. Positivity is not inferred merely from
the signed series. It follows from the actual jump construction:

- Split b=b_+-b_-. Since q=a0+b>=0, b_-<=a0.
- Start with the additive a0-stable driver. Remove its marks by
  predictable thinning probability b_-(t,z,w)/a0, and add a finite
  state-dependent kernel b_+(t,z,w)nu(dw). Each modification has
  total predictable rate at most K. Added marks can be sampled at
  proposals of rate K with a Borel conditional mark kernel; no
  deterministic finite mark envelope is required.
- Between modifications the state follows the additive driver.
  The next deleted base point is found on that base continuation;
  its thinned count has rate at most K. After any addition or
  deletion, restart with the retained state and independent future
  base increments. Localizing the modification count at n gives
  expectation at most 2K(t-s), uniformly in n, so it cannot explode.

This constructs a conservative Markov family with exactly the
physical row q and its even-row drift convention, from EVERY point.
Any existing actual family with that generator has FNT1a's second
identity: apply Dynkin to S_(t-r)f for f in C_c^infinity, localize,
and use the bounded residual. The additive semigroup generator
identity controls its transport term. Let the positive terminal
cutoff decrease to zero, then extend the resulting equality of
finite kernels from C_c^infinity to bounded Borel f. Consequently
the actual family equals the Dyson family pointwise, and is unique.
This also identifies the preexisting native classical family.

For the ground transformation include the bounded multiplication
operator -V_g in the same Dyson construction. Its pointwise kernel
is exactly

    R_(s,t)F(z)=E^q_(s,z)[exp(-int_s^t V_g(r,Z_r)dr)F(Z_t)].

The bounded martingale identity for g gives R_(s,t)g=g. Thus

    Q^g_(s,t)f(z)=g(v)^(-1) R_(s,t)(g f)(z)             (FNT1b)

is a positive conservative Markov kernel at every initial z. Its
generator is precisely FNT2, with the canonical natural drift.

There is no alternative actual conservative natural law hidden in
this identification. To justify inverse change of law, choose a
small epsilon>0 with epsilon(d+sigma)<sigma and put
W=g^(-(1+epsilon)). The even stable upper bound and polynomial
Lyapunov estimate for g^(-epsilon) give

    A^g W/W=L_q(g^(-epsilon))/g^(-epsilon)-V_g<=C.

All its physical tails are finite because their polynomial order
is epsilon(d+sigma)<sigma. Localization yields a uniform
(1+epsilon)-moment bound for the inverse density

    exp(int_s^t V_g(r,Z_r)dr)g(v)/g(V_t).

Its stopped local martingales are therefore uniformly integrable.
The inverse transformation sends any conservative actual A^g law
back to the unique original q law, since the transformed generator
is A_q. This proves pointwise identification of FNT1b also in the
Borel finite-residual class.

In particular g Q^g_(s,t)f_t satisfies the first bounded-perturbation
identity in FNT1a with operator B_r-V_g, for every bounded Borel
terminal f_t and every initial state. It is bounded by
g||f_t||_infinity by the conservative natural law. Its forcing has
the g envelope established in Section 3. FNT14--15 consequently
apply to it directly as a Bochner/Sobolev estimate, without assuming
classical derivatives of Q^g f or a spatial density of the parent.

## 2. An additive kinetic smoothing estimate with a velocity envelope

Let S_h be the constant kinetic a0-stable semigroup. If a measurable
phase function F satisfies |F(x,v)|<=A g(v), then for every integer
m>=0 and every coordinate direction e_j,

    sup_x ||partial_(v_j)^m S_hF(x,.)||_2
                  <=C_m A h^(-m/sigma)||g||_2,           (FNT7)

with the m=0 factor read as one. Consequently, for 0<=beta<=2,

    sup_x || |D_v|^beta S_hF(x,.)||_2
                  <=C_beta A h^(-beta/sigma)||g||_2.     (FNT8)

The derivative is at fixed INITIAL x. It includes the kinetic
x-v shear; the proof below does not differentiate only terminal v.

### Exact Gaussian-mixture proof

Put alpha=sigma/2 in (0,1). Realize the additive stable velocity
as L_t=B_(S_t), where B is Brownian motion of covariance 2t I_d
and S is an independent alpha-stable subordinator. With the raw
native measure nu_sigma(dw)=|w|^(-d-sigma)dw, write

    int (1-cos(xi dot w))nu_sigma(dw)=c_(d,sigma)|xi|^sigma,
    kappa0=c_(d,sigma) a0.

Its exact Laplace normalization is

    E exp(-u S_t)=exp(-kappa0 t u^alpha).

Its phase increment is

    Y_h=(J_h,L_h),       J_h=int_0^h(h-r)dL_r.

Conditional on S, this is centered Gaussian with covariance

    C_h(S)=2 int_0^h
       [(h-r)I_d; I_d][(h-r)I_d; I_d]^T dS_r.           (FNT9)

The semigroup evaluates F at (x+h v+J_h,v+L_h). Differentiating
initial v_j therefore translates its Gaussian variable in direction

    a_j=(h e_j,e_j),

not merely (0,e_j). Let D_h=diag(h I_d,I_d). The rescaled covariance
D_h^(-1)C_h D_h^(-1) has a lower bound

    D_h^(-1)C_h D_h^(-1)
       >=c min(S(I_1),S(I_2)) I_(2d),
    I_1=[h/8,h/4],       I_2=[3h/4,7h/8].                (FNT10)

To prove it, normalize the subordinator restrictions to probability
measures on these two intervals. For any two numbers u_1 in [3/4,7/8]
and u_2 in [1/8,1/4], the map (a,b)->(u_1 a+b,u_2 a+b) has a uniformly
bounded inverse. Hence

    |u_1 a+b|^2+|u_2 a+b|^2>=c(|a|^2+|b|^2)

for vectors a,b in R^d. Integrating over the two normalized measures
and multiplying by their smaller mass gives FNT10. Their masses are
strictly positive almost surely.

For p>0, the elementary Mellin/Laplace calculation gives

    E S_t^(-p)=Gamma(p/alpha)/(alpha Gamma(p))
                                      (kappa0 t)^(-p/alpha).

Thus all negative moments of the minimum in FNT10 are finite, with
the same h^(-p/alpha) scaling. In particular the squared L2 norm of
the order-m Gaussian translation score H_m in direction a_j satisfies

    E H_m^2
      =m! E[(a_j^T C_h^(-1)a_j)^m]
                         <=C_m h^(-2m/sigma).           (FNT11)

The score formula follows by Gaussian integration by parts; H_m is
the corresponding Hermite polynomial. It is valid first for smooth
F, then for bounded measurable F by Gaussian convolution.

Jensen with respect to the COMPLETE Gaussian/subordinator probability
measure gives

    |partial_(v_j)^m S_hF(x,v)|^2
       <=E[H_m^2 |F(x+h v+J_h,v+L_h)|^2]
       <=A^2 E[H_m^2 g(v+L_h)^2].

Integrating v removes the possibly correlated terminal velocity:

    int g(v+L_h)^2dv=||g||_2^2

for every noise realization. FNT11 proves FNT7. No independence of
the score and L_h was used. Pure second-coordinate derivatives
control the homogeneous H_v^2 seminorm by Fourier comparison;
interpolation between m=0 and m=2 gives FNT8, uniformly for beta
in a compact subinterval of [0,2]. This also proves the estimate
when F depends arbitrarily on its spatial argument.

## 3. Apply the smoothing to the actual natural harmonic field

For each FIXED bit i=0 or 1, put

    F_i=g |U-i|.

Because |U-i| is affine in U for a fixed bit, FNT2 gives the EXACT
same-law equation

    (partial_t+A_q-V_g)F_i=0,      0<=F_i<=g.             (FNT12)

It is not a harmonic field for an independently selected law.

The finite residual forcing has the uniform velocity envelope

    |L_b F_i|+|V_g F_i|<=C(1+K)g.                      (FNT13)

For |w|<=1, g(v+w)<=C g(v), and the absolute residual rate is at
most K. For |w|>1, |b|<=Lambda+a0 and the complete Student
convolution estimate gives int_(|w|>1)g(v+w)nu(dw)<=C g(v).
The sender term is bounded by K g(v). These prove FNT13 with
every receiving tail included. The bound for V_g is the existing
even-row Student potential estimate, not a derivative of q.

Let ell=min(Delta,(1+K)^(-1),1). Exact backward Duhamel around A0 is

    F_i(s)=S_ell F_i(s+ell)
        +int_0^ell S_h[(L_b F_i-V_g F_i)(s+h)]dh.         (FNT14)

This is an identity for the ACTUAL solution. The reference is used
to estimate that solution's velocity norm, not substituted for its
law, its reward or its source. At the classical stage the formula
follows by variation of constants; bounds below justify its full
integral independently of individual smooth norms.

For every 0<beta<sigma, FNT8 and Minkowski give

    sup_x || |D_v|^beta F_i(s,x,.)||_2
       <=C ||g||_2 {ell^(-beta/sigma)
         +(1+K)ell^(1-beta/sigma)/(1-beta/sigma)}
       <=C ||g||_2 ell^(-beta/sigma)/(1-beta/sigma).       (FNT15)

The h integral is finite exactly because beta<sigma. Its constant
is uniform over source time and the fixed source/reward buffer.

## 4. Interpolation and the complete ground-state energy identity

At a fixed source point and bit define

    epsilon_i(s,x)=int eta_g(v)|U(s,x,v)-i|dv in [0,1].

Then ||F_i(s,x,.)||_2^2<=Z epsilon_i. Choose sigma/2<beta<sigma
and put theta=sigma/(2beta), p=1-theta in (0,1/2). Homogeneous
Fourier interpolation and FNT15 give

    || |D_v|^(sigma/2) F_i||_2^2
       <=||F_i||_2^(2(1-theta))
                    || |D_v|^beta F_i||_2^(2theta)
       <=C Z ell^(-1)(1-beta/sigma)^(-sigma/beta)
                                             epsilon_i^p. (FNT16)

Let V_(0,g)=L0 g/g. The exact ground-state identity is

    int g(v)g(v+w)[e(v+w)-e(v)]^2dv nu(dw)
       =int[F(v+w)-F(v)]^2dv nu(dw)
                             +2int V_(0,g)(v)F(v)^2dv,
    F=g e.                                              (FNT17)

At finite symmetric mark annuli this follows by expansion and
the change (v,w)->(v+w,-w). The potential sign is PLUS on the
right side. Its truncated ratios L0,annulus g/g are uniformly
bounded by the Student second-difference/convolution estimates.
FNT16 makes the unweighted F energy finite, so monotone convergence
of the positive left side and dominated convergence of the potential
prove FNT17 for every physical mark.

Since eta_g Q_g=Z^(-1)g(v)g(v+w)q(v,w) and q<=Lambda,
FNT17 with e=|U-i| gives

    int eta_g(v)Q_g(v,w)|Delta U|^2dv nu(dw)
       <=C ell^(-1)(1-beta/sigma)^(-sigma/beta)
                                              epsilon_i^p. (FNT18)

Here |V_(0,g)|<=C and epsilon_i<=epsilon_i^p have been used.
Original-evenness is NOT mistaken for sender/receiver symmetry:
only the constant reference form in FNT17 is symmetrized. The
actual row is bounded above before that identity is invoked.

Integrating the SAME actual source points and bits and applying
Holder/Jensen yields FNT5, since ell^(-1)<=C(1+K+Delta^(-1)).

For FNT6, set epsilon=delta/M_S and
L=2+log(1/epsilon)=2+log(M_S/delta)>=2.
Choose beta=sigma(1-1/L). Then

    p=1-1/[2(1-1/L)],
    epsilon^p<=exp(1/2)sqrt(epsilon),
    (1-beta/sigma)^(-sigma/beta)=L^(L/(L-1))<=C L.

For L=2 this gives p=0; the same endpoint bound follows directly
from the uniform FNT18 energy estimate at beta=sigma/2, or by a
limit from larger beta. For L>2 the preceding interpolation applies.
These estimates prove FNT6. The zero-error case follows directly
from FNT5 or monotone exhaustion.

## 5. The actual propagated cross is a small full-phase measure

This additional consequence addresses the actual backward test leg.
On a fixed output interval (0,H), let f(t,x,v) be a smooth compact
full-phase test, and define the ACTUAL backward potential

    psi_f(s,z)=int_s^H Q^g_(s,t)[f(t,.)](z)dt.             (FNT19)

For each fixed terminal t, the field Q^g_(s,t)f_t is bounded by
||f||_infinity. Section 1a supplies its pointwise bounded-perturbation
identity from EVERY initial state, even for a Borel row/test. Apply
FNT14--15 with beta=sigma/2 and ell=t-s (without the minimizing
choice); the velocity-envelope argument does not require positivity
or classical derivatives of this backward field.

    sup_x || |D_v|^(sigma/2)[g Q^g_(s,t)f_t](x,.)||_2
       <=C ||g||_2||f||_infinity
                      [(t-s)^(-1/2)+(1+K)(t-s)^(1/2)].

The same field's ordinary g-weighted L2 norm is at most
||g||_2||f||_infinity. Minkowski in t and FNT17 therefore show

    sup_(s,x) int eta_g(v)Q_g(s,x,v,w)
                       |Delta_w psi_f(s,x,v)|^2dv nu(dw)
         <=C_H [1+(1+K)H]^2 ||f||_infinity^2.            (FNT20)

The time singularity h^(-1/2) is integrable. No derivative of the
terminal test f is present in this estimate.

For the literal native cross source C_B^U in HRC4, with the declared
source gate and intensity, let

    Z_U(t)=int_0^t (Q^g_(s,t))^* (C_B^U)_s ds.

Duality with f and one Cauchy--Schwarz in the full source/mark measure
give

    |int_0^H <Z_U(t),f_t>dt|
       <=sqrt(E_src)
          {int dS int eta_g Q_g |Delta psi_f|^2}^{1/2}
       <=C_H[1+(1+K)H]sqrt(M_S E_src)||f||_infinity.       (FNT21)

Thus the ACTUAL propagated cross is a finite signed measure on
time and FULL phase, with total variation bounded by the right side.
First use finite mark annuli. For their difference, the same estimate
uses only the omitted E_src, which tends to zero by FNT5. The measures
therefore converge STRONGLY in total variation. Riesz representation
on continuous compact tests gives the full object, and the bound then
applies to all bounded measurable phase tests. This is stronger than
a reference spatial-output bound and permits a bounded HVR loss test
for THIS declared cross term in the proper class.

## 6. Killed actual legs retain an integrable short-age gain

If the actual backward potential in FNT19 contains exp[-k(t-s)],
k>=1, its weighted velocity half-energy norm is at most

    C||f||_infinity
       [k^(-1/2)+(1+K)k^(-3/2)].

The same ground-state argument includes its bounded zero-order term.
Consequently the actual killed cross measure satisfies

    ||Z_(U,k)||_TV
       <=C sqrt(M_S E_src) k^(-1/2)[1+(1+K)/k],

    ||k Z_(U,k)||_TV
       <=C sqrt(k M_S E_src)[1+(1+K)/k].                 (FNT22)

Thus the recent-rate prefactor costs only sqrt(k) in this cross
estimate. For fixed K and Delta, FNT6 supplies a vanishing native
power for h=1/k chosen polynomially in d as in PRS26. This statement
does not pay the remaining immutable-bit main reset source merely
by replacing U with I; HBT/HRC retain that distinct term.

## 7. Exact scope and the unrestricted obstruction

The conclusions use the SAME U, the SAME natural row and actual
future propagator, the genuine source receiver and the fixed reward
gap. They require no spatial density or parent Frostman premise.
They keep canonical drift via ground conjugation and every physical
tail via the displayed Student estimates and full energy limits.

What is extra is FNT1. For a general stable-comparable row, the
absolute residual activity against any constant a0 can be infinite.
A cutoff residual typically has K_rho of order rho^(-sigma).
FNT5--6 record that K cost; they do not compare the cutoff harmonic
field with the original U or pay the unremoved fine residual.
At each classical stage the inequalities are uniform in derivative
norms, but passage along a native sequence needs a UNIFORM K. The
repository's unrestricted smooth approximations do not supply one.

This is therefore an actual positive test of the receiving-energy
and full-backward-leg mechanisms on a precise proper class. It is
not an unrestricted target theorem or a contradiction to the source
trace warnings in NLA/BAT.

## Source and provenance bindings

- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  actual natural harmonic field, full ground identity, fixed reward,
  genuine sources and native fidelity.
- BAT26 v1, 8d6da52bcd740099d1f77f54789e406553136dbf:
  the exact instantaneous receiving trace versus its age measure.
- GPE/GWT26 and HRC26 v2, 0a12c595b610ba8856590a6c7d8e90faf0b50009:
  source-energy and actual backward-test interfaces motivating this
  proper-class theorem. No reference-law transfer is used here.
- FAM26 v1, 91081589bc39ed754e8308ef7312c6d90eb25d1a:
  earlier finite-feedback actual communication mechanism. FNT1 is
  a uniform total absolute activity premise, not its stronger fixed
  deterministic residual-mark envelope.
- PRS26 v1, f795b041744fb99fed787de03aaf71b4697ff87d:
  compatible polynomial recent-width schedule, with its actual
  measure/current and clock premises retained.

The Gaussian-mixture smoothing with kinetic shear, pointwise actual
bounded-perturbation and ground kernels, exact harmonic Duhamel,
ground-state sign, entropy-free interpolation and actual full-phase
duality all require independent written audit before checked status.
