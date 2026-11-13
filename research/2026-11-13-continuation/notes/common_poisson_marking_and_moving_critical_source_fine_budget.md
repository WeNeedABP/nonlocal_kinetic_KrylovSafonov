# A common Poisson marking supplies the moving critical-source fine budget

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: MCS. Version 1, frozen candidate; independent audit requested.
The common-core/Poisson maximal route was proposed by /root; the estimates
and same-prior classifier argument below were reconstructed here.
Status: a moving-prior integrated fine-face theorem, not a current bound.

## MCS1. Exact setting and conclusion

Use NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 and its SAME
unchanged full natural baseline Q, with the genuine first product birth S,
observed S, immutable I in {0,1}, and initial receiver r0=r. All original
true exits and continued full tails have NLA's conventions. Its natural
ground state is g(v)=epsilon <v>^(-m) up to normalization, m=d+sigma.

Use SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df for the actual
additive channels, PCB v1 baf9ee27beb960309a751597b31b319747d9d51a,
and LCT v1 78fe9efaf48416da618348d26535321e1beffd5a for the SAME
Bellman limit F and harmonic U. The final fine-face transfer to F/U
uses LCT; the immutable fine-face theorem uses only the ordinary
native spatial fidelity and the count construction below.

For z>=0 set

    tau_z=h_z=exp(-z),     l_z=exp(-z/sigma),
    kappa_z=c_* exp(z),    kappa_z h_z=c_*.               (MCS1)

Here c_*>0 is the fixed small SAC prefactor. The actual seeded recent
population has path weight

    L_z(c)=exp(-c/h_z)
       +(kappa_z h_z)^(-1)
          sum_(S<R<=S+c, marked at l_z)
                         exp[-(S+c-R)/h_z].              (MCS2)

Every future after a selected mark is the unchanged physical future.
The later mark timestamp is not exposed to the observation.

For the moving family nu_z=L_z mu and ballistic observation

    O_(L,z)=X_(S+L-tau_z)+tau_z V_(S+L-tau_z)+W_(tau_z),

write B^I_(L,z) for the homogeneous binary Brier risk of I conditional
on (S,O). If z0 is a fixed sufficiently large constant and
0<c_f<1+sigma, then, after the prescribed native classical/exit passage,

    int_(z0)^(c_f/alpha) int_(L0)^(2L0) B^I_(L,z) dL dz <=C. (MCS3)

This is a genuinely MOVING critical source prior. It is not obtained by
applying LFB's fixed-prior layer cake separately at each z.

For the same F or U, the difference between its true conditional
variance and B^I, integrated up to any Z_alpha<=c_f/alpha, is bounded by

    C d_j Z_alpha,       d_j=C(alpha+e_j+e_theta).          (MCS4)

Thus their integrated fine budgets are bounded on the full displayed
range. The integrated difference tends to zero if alpha Z_alpha->0,
after the fixed-alpha classical/smoothing passage. No vanishing
difference is asserted at Z_alpha comparable to 1/alpha.

## MCS2. Reserve one constant natural Poisson core

Write the full natural jump-density row as Q(t,x,v,w)nu(dw), where
nu(dw)=|w|^(-d-sigma)dw. A Peetre bound gives uniformly in v

    g(v+w)/g(v)>=c <w>^(-m).

The original even row has a fixed positive lower bound, including
the reserved old product channel and the native control margin.
Allocate a further small fraction of that lower bound and set

    k0(w)=c0 |w|^(-m)<w>^(-m).                            (MCS5)

Then k0(w)dw is below the remaining natural physical row everywhere.
It has finite mass away from w=0 and its full tail is retained.

The actual natural process may therefore be marked with a Poisson
random measure N(ds,dw,du), of deterministic intensity

    ds k0(w)dw du,          0<u<1,

for the constant additive subkernel. The complementary physical marks
remain. For example, mark physical jumps by predictable thinning with
probability k0/(Q dnu/dw), then attach independent uniform u. The
resulting deterministic compensator has the Poisson Laplace functional.
Equivalently one may interlace this constant core with the complementary
actual row. This does not change the physical law.

After the genuine first source S, the future core has this same
conditional Poisson law. The first-source restrictions are measurable
at S, so the positive normalization of that family does not change
the conditional post-S Poisson calculation.

Let Gamma_l(w)=c_G l^(-d)<w/l>^(-2m). Choose c_* sufficiently small
relative to c0 and define

    p_z(w)=kappa_z Gamma_(l_z)(w)/k0(w).                  (MCS6)

Then 0<=p_z<=1. Retain a core mark for scale z exactly when
u<=p_z(w). For EACH fixed z this is precisely SAC's constant-rate
additive channel, of intensity kappa_z and receiver Gamma_(l_z).

These are OVERLAPPING markings of one actual core, not disjoint
channels whose rates are incorrectly added. Every individual
scale still admits SAC's original-even completion and its retained
companion branch when the native estimates are invoked. Neither that
completion nor an uncountable independent collection of extra physical
jumps is being inserted into the law.

## MCS3. Exponential localization of the common thinning probabilities

Put r=|w| and

    b(w)=max(0,-sigma log r),       a=m/sigma>1.

The ratio in MCS6 is a constant times

    (r/l_z)^m <r/l_z>^(-2m)<r>^m.

For r<=1 use t^m<t>^(-2m)<=min(t^m,t^(-m)).
For r>=1 use l_z<=1 and <r>/r<=sqrt(2).
After decreasing c_* once, both cases give

    p_z(w)<=P exp[-a|z-b(w)|],       0<P<=1.              (MCS7)

For r>=1 the right side means P exp(-az), since b=0.

Choose 0<epsilon<d/m. Then a(1-epsilon)>1, and

    int k0(w) p_z(w)^(1-epsilon)dw <=C_epsilon exp(z).   (MCS8)

Here is a direct full-tail check. On r<1 the radial measure k0(w)dw
is at most a constant times r^(-1-sigma)dr. Setting b=-sigma log r
reduces that part to

    C int_0^infinity exp(b)
                   exp[-a(1-epsilon)|z-b|] db <=C exp(z),

because a(1-epsilon)>1. The r>=1 part has finite k0 mass and is
at most C exp[-a(1-epsilon)z]. No tail is deleted.

## MCS4. A Poisson exponential estimate uniform in the observation age

Fix elapsed physical age c and set

    A_Z(c)=int_0^Z L_z(c)dz,       Z>=0.                  (MCS9)

The seed contributes at most Z. By Tonelli, the random contribution is
a positive Poisson integral over 0<s<=c with weight

    W_Z(c-s,w,u)
       =c_*^(-1) int_0^Z exp[-(c-s)exp(z)]
                              1_(u<=p_z(w)) dz.          (MCS10)

MCS7 implies the uniform pointwise bound

    0<=W_Z<= [2/(a c_*)] log(1/u).                        (MCS11)

Indeed the possible z lie in an interval of length at most
2a^(-1)log(P/u), and the exponential age factor is at most one.
When u>P the weight is zero.

Choose theta>0 small enough that theta*2/(a c_*)<=epsilon.
Then

    exp(theta W_Z)-1 <=theta W_Z exp(theta W_Z)
                              <=theta W_Z u^(-epsilon).

The exact Poisson exponential formula, first on finite mark/time
truncations, gives

    log E exp(theta A_Z(c))
      <=theta Z
       +int_0^c int k0(w)dw int_0^1
                           [exp(theta W_Z)-1]du da
      <=theta Z
       + C theta int_0^Z exp(-z)
                          int k0(w)p_z(w)^(1-epsilon)dw dz
      <=C0 theta Z.                                     (MCS12)

The middle inequality used

    int_0^1 1_(u<=p)u^(-epsilon)du=p^(1-epsilon)/(1-epsilon),
    int_0^c exp[-a exp(z)]da<=exp(-z),

and MCS8. Positive monotone passage removes all truncations.
The estimate is uniform in c, in the classical index, and conditionally
on the first-source data. It uses no independence of different scales.

## MCS5. A pathwise linear envelope with an integrable random remainder

Choose K>C0+2/theta. Chernoff at positive integers n gives

    P(A_n(c)>K n+r)<=exp(-2n-theta r),       r>=0.

A union bound over n>=1 therefore gives an exponentially integrable
random variable R_c, with constants independent of c, such that

    A_Z(c)<=K Z+R_c for EVERY Z>=0,                      (MCS13)
    sup_c E R_c<=C,       sup_c E exp(theta R_c/2)<=C.     (MCS14)

One explicit choice is

    R_c=K+max(0,sup_(n>=1)[A_n(c)-K n]).

For arbitrary Z use A_Z<=A_(ceil Z). The countable supremum makes
R_c jointly measurable; the Poisson-integral version of A_n supplies
a jointly measurable version in c. Consequently E int R_c dc is
bounded on every fixed physical strip.

MCS13 is PATHWISE. It may be evaluated at a random threshold correlated
in any way with the counts, the label, and the physical state. There
is no optional-stopping or independence inference at that step.

## MCS6. Apply the envelope to the one ordinary spatial decoder

Let theta_alpha be the original deterministic spatial decoder in
LFB, c70dd6a3dca90da8b3718f11048982872a779bbe. Its sharp modulus is

    |theta_alpha(t,x)-theta_alpha(t,y)|
       <=exp(C1 alpha)|x-y|^(alpha/(1+sigma)).

On the ONE ordinary population set

    D(c)=|theta_alpha(S+c,X_(S+c))-I|.

The native first-source and endpoint-g argument gives

    E int_(L0/2)^(2L0) D(c)dc<=C(alpha+e_j).              (MCS15)

Choose z0 so tau_z<=L0/2 for z>=z0. For z<=c_f/alpha use the separated
level sets at epsilon_z=alpha z/[16(1+sigma)]. Their spatial separation
is at least C exp(-z/4). The same nearest-level classifier used in LFB
therefore gives, on the ACTUAL moving population,

    B^I_(L,z)
       <=C E L_z(c) 1_(D(c)>b0 alpha z)
         +C E L_z(c) 1_(|tau_z V+W_(tau_z)|
                                      >c1 exp(-z/4)),
    c=L-tau_z,       b0=1/[16(1+sigma)].                  (MCS16)

All original birth coordinates remain observed. Empty level sets are
handled as in LFB: the affected color is already in the bad-level term.

Integrate the first term over L and z, change variables c=L-tau_z,
and extend the nonnegative c integral to [L0/2,2L0]. MCS13 gives

    int_(z0)^Z E int L_z(c)1_(D(c)>b0 alpha z)dc dz
       <=E int A_(D(c)/(b0 alpha))(c)dc
       <=C alpha^(-1) E int D(c)dc +E int R_c dc
       <=C[1+e_j/alpha].                                (MCS17)

This is the missing moving-prior layer cake. It uses the SAME ordinary
decoder D, not a separate fidelity bound on each recent population.
The random threshold is permitted by the pathwise envelope.

## MCS7. The displacement term and the full immutable fine budget

For each fixed z the retained count is a constant-rate Poisson count.
Its exact second-moment formula is

    E L_z(c)=1,
    Var L_z(c)=[1-exp(-2c/h_z)]/(2 kappa_z h_z)
                                      <=1/(2c_*).        (MCS18)

Choose a small beta>0 with 2beta below an available natural velocity
moment and beta<sigma. NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758,
or the earlier small structural natural moment estimate suffices.
Cauchy--Schwarz and MCS18 yield

    E L_z(c)|V_(S+c)|^beta<=C.

The TBC copy f23d3bc7796fb18dc49b423d1a43ad40fd456cfc is independent of
the physical marking and has its usual beta-moment at scale
tau^(1+1/sigma). Thus, for tau_z<=1,

    E L_z(c)|tau_z V+W_(tau_z)|^beta<=C tau_z^beta.

Markov's inequality bounds the second term of MCS16 by
C exp(-3beta z/4), uniformly in c. It is integrable in z.
Combining this with MCS17 and then removing e_j at fixed alpha proves
MCS3. No dependence of V on the label or on the count was excluded.

## MCS8. Same-field transfer and exact scope

Choose the physical strip before the reward support, so A(t)=1.
LCT gives, pointwise in elapsed c and uniformly in z,

    E L_z(c)(|F-I|+|U-I|)<=C d_j,                       (MCS19)

because kappa_z h_z=c_*>0. The fields F and U do not change with z.

For any bounded field G in [0,1], the true conditional-variance risks
satisfy

    |Risk(G|S,O)-Risk(I|S,O)|<=2 E_nu|G-I|,

by comparing the same predictors in [0,1] in the two squared losses.
The homogeneous functional E u_G(1-u_G) instead differs from the binary
Brier risk by at most E_nu|G-I|. Apply these inequalities to F and U,
integrate in L and z, and use MCS19 to obtain MCS4.

At c=0 every seeded weight is exactly one, so the genuine product-born
coarse population is unchanged by this family. All parameters and the
positive minimum copy floor are fixed before the classical/true-exit
passage. For each fixed alpha, the needed z interval is finite.

Fixed structural rescalings l_z=a0 exp(-z/sigma),
h_z=b1 exp(-z) admit the same proof after increasing z0 to ensure l_z<=1.
The constants then depend on those fixed a0,b1. No uniform limit as
a0 or b1 changes with alpha is claimed.

MCS supplies a moving critical-source FINE FACE. It does not differentiate
the moving population. An actual reverse-age current must still include
the h(z) and l(z) parameter derivatives, the full physical square, the
literal receiving source, and SMD's dilation bookkeeping where applicable.
No posterior-score refit, current sign, spatial density, or target
regularity is inferred.
