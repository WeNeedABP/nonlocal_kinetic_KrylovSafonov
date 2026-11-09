# The live native field with a finite Bessel transport debit

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: NBR.
Status: **auxiliary actual-law construction and integrated native entropy
identity; independent audit requested.** The remaining original collision
current is not bounded here.

BYR pays its Bessel transport commutator by a true Yukawa source, but at
a fixed critical ratio H/tau^(1/sigma) it leaves a small multiple of
1/tau. Taking that ratio logarithmically to zero makes the remaining
transport debit integrable. This note also carries out the calculation
for the ACTUAL live clipped field. Its true source jump square costs
the native bracket, rather than the old field error multiplied by an
infinite source rate.

The original-row jump cross is absorbed using one fixed constant piece
of the negative stable square. The surviving collision term is therefore
still a full-action current to which HAR applies. This is more precise
than replacing an arbitrary fraction of a variable-row square.

## NBR1. One native law with a logarithmically narrower observation

Use the original TSC law, its immutable bit I, its fixed continuous
sharp field U_alpha, and its predictable even row k in

    lambda_* <= k <= Lambda_*.

Let F_t=clip_[0,1]U_alpha(t,Z_t). Keep its actual semimartingale
decomposition, including a possible continuous martingale part,

    F=F_0+M^F+B^F.                                       (NBR1)

The predictable finite-variation part is continuous. The direct
TSC/AHB estimates on the new law below give, with
D_alpha(3)=O(alpha),

    sup_(t<=L) E|F_t-I|<=C D_alpha(3),
    E([M^F]_L+TV(B^F;[0,L]))<=C D_alpha(3).              (NBR2)

All field values, jump energies, and finite-variation terms in this
note belong to that SAME new actual law.

Fix an integer m>d/2+4 and use the Bessel/Yukawa probabilities

    p_(m,H)-hat(xi)=(1+H^2|xi|^2)^(-m),
    Gamma_H-hat(xi)=(1+H^2|xi|^2)^(-1).                 (NBR3)

Let ell(tau)=log(e/tau), and fix

    p>1/(sigma+2),           0<epsilon_0<<1.
    H(tau)=epsilon_0 tau^(1/sigma)ell(tau)^(-p),
    f(tau)=c_s H(tau)^(-sigma),       0<tau<=1/2.        (NBR4)

Extend H positively over [1/2,infinity), constantly for tau>=1,
and cut the source rate off continuously so that it is zero for
tau>=1. The parameters on the fixed coarse interval may be chosen
smoothly. Only the displayed fine interval is used in the estimates
below.

For each diagonal total time L in [2,3], at physical time s<L use

    q_s(w)=k_s(w)+f(L-s)Gamma_(H(L-s))(w)/nu(w),          (NBR5)

with the cutoff included in f outside the fine interval.
Here nu(dw)=|w|^(-d-sigma)dw. The full domination

    Gamma_H(w)<=C H^sigma nu(w)

allows c_s>0 to be chosen so that the added row is at most
lambda_* nu/2 and consumes at most half the strict TSC curvature
margin. Consequently q stays in one fixed structural interval,
uniformly in epsilon_0, tau, and alpha.

Construct the law on every strict prefix by marking this true additive
subchannel of the old row and doubling its count. Its density is
2^N exp(-int f), its rate is deterministic, and the prefix laws are
consistent. CSP's projective construction supplies a measurable family
in L and its terminal physical path. Finite large-jump count and finite
small-jump quadratic clock supply V_(L-) and X_L. No uniformly
integrable terminal likelihood is required.

The raw symmetric added drift is at most C c_s times the full absolute
curvature, so the direct native argument proves NBR2, including its
terminal version. The old-law likelihood is not used to transfer a
terminal estimate. The law/profile and true receiving values are
unchanged throughout the calculation.

The fine source rate is

    f(tau)=c_s epsilon_0^(-sigma)ell(tau)^(p sigma)/tau.

It has infinite total mass. This is permitted by the fixed bounded
stable row; it does not create a finite number of macroscopic jumps.

## NBR2. Posterior notation for the live field

At (t,tau) with L=t+tau, take the joint future copy of the actual
Q^L physical law, with its fixed reference amplitude

    0<A<lambda_*,

and observe it further with the independent p_(m,H(tau)) velocity
noise. Let O denote that whole observation, P its density, and

    u(o)=E[F_t|O=o],
    r=E F_t^2-int P u^2=E Var(F_t|O).                   (NBR6)

The letter u here denotes a posterior, not a new physical solution.
All conditional expectations retain the actual incoming phase,
field value, tag, and control history.

Let G be the same observed population with one additional independent
Yukawa velocity increment. It carries the F_t value FROZEN at the
incoming physical state. Write beta=E[F_t|G-observation], and put

    D_H(u)=int P(z)int Gamma_H(w)
                          [u(z+(0,w))-u(z)]^2 dw dz.    (NBR7)

The general bounded-label form of BYR's resolvent identities is

    D_H(u)=r_G-r+int G(u-beta)^2,
    r_G-r=2H^2 int G|grad_v beta|^2+int P(u-beta)^2.     (NBR8)

The second-moment E F_t^2 is unchanged by these observation channels,
so the same variational proof works without an immutable binary label.
No interpretation of the actual future field as frozen is made.

The Bessel transport commutator is likewise

    W_F=4mH^2 int [G grad_v beta
                       +(beta-u)grad_vG].grad_xu,

and BYR's proof gives

    |W_F|<=C_m H sqrt[D_H(u) F_x^G(u)],
    F_x^G(u)=int G|grad_xu|^2.                          (NBR9)

## NBR3. Spatial Fisher control for a continuous bounded field

The inherited positive-copy spatial score gives the same relative
bound for every input label component. Since 0<=F<=1, it implies

    |grad_xu|<=2C_x tau^(-1-1/sigma)u(1-u).              (NBR10)

A convenient exact justification introduces an independent uniform
variable only for this one-time estimate and replaces the bounded
label F by a Bernoulli variable with success probability F. Its
observed posterior is still u. This is an algebraic variance
comparison; that artificial Bernoulli variable is NOT asserted to
be a physical conserved tag.

Define the native non-binary defect

    a_F(t,L)=E_(Q^L)[F_t(1-F_t)]
                       <=E_(Q^L)|F_t-I|<=C D_alpha(3). (NBR11)

For every o and every Bernoulli success probability, the squared
quantity u^2(1-u)^2 is bounded by its squared prediction error.
Thus, using the frozen-label Yukawa channel,

    F_x^G(u)<=C tau^(-2-2/sigma)
                         [r+D_H(u)+a_F(t,L)].           (NBR12)

Indeed the receiving Bernoulli prediction error is the receiving
F prediction error plus E F(1-F), and the former equals
r+D_H(u) by NBR8. This avoids an unsupported comparison of the
conditional F distributions under P and G. The defect a_F is
multiplied only by the integrable transport clock below, never
by the infinite source rate f.

## NBR4. Exact native temporal identity and the true source square

Write

    D_nu(u)=int P(o)int [u(o+(0,w))-u(o)]^2nu(dw)do.

For the ORIGINAL row k, under the NEW actual population, put

    C_F^k=int P(o)int Cov(F_t,k(w)|O=o)
                             delta_w^2 u(o)nu(dw)do,
    J_(k,A)=int P(o)int [E(k(w)|O=o)-A]
                          [u(o+(0,w))-u(o)]^2nu(dw)do. (NBR13)

The first integral is defined in its even paired form. Every full
small and large mark is retained. Let

    X_k=E int k(w) Delta_w F(t,Z)
                            E_noise Delta_w u(O) nu(dw),
    E_k=E int k(w)|Delta_w F(t,Z)|^2nu(dw).              (NBR14)

Here Delta_w F uses the actual physical receiving value. The
independent copy and Bessel noises are retained while the physical
jump shifts O by (0,w). The same convention defines

    Q_Gamma=E int Gamma_H(w)
                  [Delta_w u(O)-Delta_w F(t,Z)]^2dw,
    E_Gamma=E int Gamma_H(w)|Delta_w F(t,Z)|^2dw.        (NBR15)

These are incoming-law expectations and true physical POST values.

The LCV product formula, now with the complete q law and the explicit
Bessel observation, gives along t=L-tau

    d_tau r =
       C_F^k-J_(k,A)+2X_k-E_k
       -f Q_Gamma
       -E_cont
       -2 E[(F-ubar)dB^F]
       +W_F+a_m D_H(u),                               (NBR16)

where

    ubar(z)=E_noise u(z+noise),
    a_m=2m H'(tau)/H(tau).

The continuous bracket term E_cont is nonnegative and is retained
with its favorable sign. The B^F term is a time measure when
necessary. Formula NBR16 is first used on a positive copy floor.

The exact source square is worth distinguishing from an old-error
bound. The Yukawa component has no coefficient-label covariance.
Its three jump terms are

    -f E(Delta u)^2
       +2f E(Delta F Delta u)-f E(Delta F)^2
                      =-f Q_Gamma.                    (NBR17)

The changing observation scale contributes +a_m D_H(u), by
H partial_H p_m=2m(p_(m+1)-p_m), with F_t held fixed during that
parameter differentiation.

The finite-variation term B^F in NBR16 is the COMPLETE new-law
field source. In particular it already includes the actual
Yukawa contribution to the field's drift and its clipping
compensator. The isolated square in NBR17 is not a claim that
an arbitrary changing field has no source drift. That remaining
drift is kept inside B^F and paid by NBR2. No source is added twice.

## NBR5. Preserve a full-action collision term while paying native crosses

Choose

    delta=(lambda_*-A)/4,           A_*=A+delta<lambda_*.

Cauchy-Schwarz and the actual upper row bound give

    2|X_k|<=delta D_nu(u)+C E_k.                        (NBR18)

Thus the original collision term plus its live jump cross is
bounded above by

    T_(k,A_*)+C E_k,

where the EXACT frozen-label full-action current is

    T_(k,A_*)=C_F^k-J_(k,A_*).                          (NBR19)

The reference amplitude A_* in NBR19 is only an algebraic
constant-piece absorption. The actual joint copy still has
amplitude A. No new copy or physical law is substituted.

For the true source square, elementary Young gives

    -f Q_Gamma<=-(3/4)f D_H(u)+3f E_Gamma.              (NBR20)

The error f E_Gamma is the genuine added source's contribution
to the physical jump bracket. It is part of NBR2. In particular,
NBR20 has no term f E|F-I|.

For the schedule NBR4,

    a_m=(2m/tau)[1/sigma+p/ell(tau)].

Choose epsilon_0 sufficiently small so that a_m<=f/8 on
0<tau<=1/2. Applying NBR9 with another f D_H/8 allowance gives

    |W_F|<=f D_H(u)/8
                   +C H^2 f^(-1)F_x^G(u).             (NBR21)

By NBR12 the second term is at most

    g(tau)[r+D_H(u)+a_F(t,L)],

with

    g(tau)=C_(m,c_s,C_x) epsilon_0^(sigma+2)/
                  [tau ell(tau)^(p(sigma+2))].          (NBR22)

Because p(sigma+2)>1,

    G_0:=int_0^(1/2) g(tau)d tau<infinity.              (NBR23)

Moreover g/f is bounded by
C epsilon_0^(2sigma+2)ell^(-p(2sigma+2)); a further fixed smallness
choice makes g<=f/8. Collecting NBR16--22, and decreasing the
remaining favorable coefficient if necessary, gives the measure
inequality

    d_tau r <= T_(k,A_*)dtau
                 -(f/4)D_H(u)dtau
                 +g(tau)[r+a_F(t,L)]dtau
                 +dE_L(tau).                          (NBR24)

Here E_L is a nonnegative measure obtained by reflecting the
actual full native bracket and |dB^F| onto the diagonal. Its
total mass is bounded uniformly by

    E_L([0,1/2])<=C D_alpha(3).                         (NBR25)

Every continuous/BV term is included. The favorable continuous
bracket may be dropped only in obtaining this upper bound.
All original-row and added-source field jump energies are
paid by NBR2. The source rate can be infinite in total because
only its ACTUAL bracket contribution enters NBR25.

This is an integrated native-field gain over the immutable-tag
calculation: both the field's source-jump mismatch and its
continuous variation are paid without multiplying a fidelity
error by the critical source clock.

## NBR6. A finite logarithmic debit on the actual moving faces

Fix eta>0 and 0<tau_0<1/2. The continuous BV chain rule at positive
copy floor, followed by NBR24, gives

    int_(tau_0)^(1/2) T_(k,A_*)/(r+eta)d tau
       >=log[(r_coarse+eta)/(r_fine+eta)]
           +(1/4)int_(tau_0)^(1/2) f D_H(u)/(r+eta)d tau
           -G_0
           -C D_alpha(3)(1+G_0)/eta.                   (NBR26)

The last estimate uses NBR11, NBR25, and r/(r+eta)<=1.
It is uniform in the positive fine floor. There is no hidden
log(1/tau_0) from transport or from the old field error.

At coarse tau=1/2, the actual q-law phase moments and unchanged
positive tag masses give a fixed positive joint-copy risk for I.
The extra Bessel observation cannot lower that risk. NBR2 and
bounded-label variance stability then give r_coarse>=c>0 for
alpha small. This coarse population need not be identified with
the older law: its own bounded structural row suffices. The
source cutoff still makes the entire past at tau=1 exactly the
old TSC past if that additional coarse face is desired.

For each fixed alpha and almost every L, the actual terminal
phase exists and both observation noises tend to zero. The
bounded continuous estimator F_alpha(t,O) therefore proves

    lim_(tau->0) int_2^3 r(L-tau,tau)dL=0.              (NBR27)

This fine statement concerns the common live field itself, not an
immutable frozen receiver value. The measurable L family and the
actual terminal path are those of NBR1/CSP. The later physical strip
is [2-tau,3-tau], and the coarse physical strip used here is
[3/2,5/2]. No endpoint is moved back to a launch time.

Take eta=alpha^theta, 0<theta<1, and choose tau_0(alpha) after
alpha so the averaged fine risk is at most eta^2. Averaging NBR26
over L in [2,3] and applying Jensen on the fine face yields

    int_2^3 int_(tau_0(alpha))^(1/2)
             T_(k,A_*)/(r+alpha^theta)d tau dL
       >=theta log(1/alpha)-C-C alpha^(1-theta)
           +(1/4)int_2^3 int_(tau_0(alpha))^(1/2)
                         f D_H(u)/(r+alpha^theta)d tau dL.
                                                               (NBR28)

All non-collision positive costs have become finite or vanish.
The surviving original-row collision current is now the precise
carrier of the pressure. The identities are used at positive
floors; no absolute convergence of that current at tau=0 is
asserted. A rectangular reformulation must retain its two
physical-time faces in addition to the moving copy faces above.

## NBR7. Exact HAR interface and the remaining obligation

The current NBR19 is a full-action current, with a reference
amplitude A_* strictly below the original row lower bound. HAR
therefore applies without changing the physical law.

For a bounded non-binary label, disintegrate the frozen incoming
population by y=F_t in [0,1]. Perform HAR separately on each
observed label component, using the same constants, and integrate
in y. Its binary receiving proof uses only the identity

    2y u-u^2=y^2-(y-u)^2,

so it gives in this setting

    T_(k,A_*)<=C H^(-sigma)r
                    -(a_0-A_*)D_nu(u),                 (NBR29)

for any fixed A_*<a_0<lambda_*. The common stable negative square
and the full outer action remain present. The receiving rows
may depend on y and are not substituted for the physical row.

For the logarithmically narrower H,

    H^(-sigma)=epsilon_0^(-sigma)
                         ell(tau)^(p sigma)/tau.

Thus NBR29 still does NOT provide the finite upper logarithmic
bound needed to contradict NBR28. The sharper task is to use the
native common-field structure to control the SIGNED integral of
the full current NBR19, possibly together with the retained
source penalty f D_H. A generic colored-rate inequality cannot
simply replace its linear coefficient covariance by a quadratic
source square.

The substantive completed interface is narrower: the critical
physical law is genuine, the Bessel scale and transport terms
have a finite debit, the live-field source mismatch and all
native temporal errors are paid, and the remaining collision
term still preserves the exact full-action/HAR structure.
No resolution of the unrestricted target is claimed.

## Provenance

- BYR, bessel_yukawa_source_resolvent_and_transport_payment.md,
  4ec4e2dfd23f58af13e4a592c70788a2d14cee0d: positive kernels,
  resolvent identities, exact transport and source payment.
- CSP, critical_smooth_source_projective_native_law.md,
  b23244dc5c1cf244dd4b8c84efc73e8c115f9217: projective native
  terminal law and measurable diagonal family.
- LCV, live_common_field_variance_and_temporal_covariance_reduction.md,
  f066d819b4eb1a71c447b6ac84d110b2e2c0553c: actual live-field
  product formula, continuous bracket and native BV terms.
- HAR, hard_annular_positive_receiving_refit.md,
  f62fe6ce7a7eccd25857cd44ea588e9476f0b638: enlarged-box exact
  hard-core receiving representation.
- AHB, all-horizon native field/source ledger,
  1f03dfed40ed048469ae409ca9921d6bc36be82c.
- SFC, standard_unrevealed_future_copy_balance_20261027a.md,
  e408d5a447d86aa2e26fb8b807dcd2c12fbe1967: joint-copy score
  and positive-floor phase-current identities.

The logarithmically narrowing choice and the native source-square
extension were developed here after BYR. The original TSC/AHB
field bounds and the LCV variance identity are inherited, not
new claims.

