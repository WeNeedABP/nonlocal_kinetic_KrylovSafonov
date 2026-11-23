# NGP36 — Arbitrary-gain completion for every sublinear power sender

21 November 2026 UTC. Author: `/root/height_particles`.
Root supplied the bounded second-potential calculation for a<1/2;
the finite power descent and all-a completion are derived here.
**Native conditional actual-pair theorem; independent audit requested.**

For every fixed 0<a0<1, NGC36's native spatial gate allows a single
global receiving completion with sender weight
a0(1+S)^(a0-1), for EVERY finite fixed eta. The completed height
obeys Sbar<=S+C_eta(1+S)^a0+C_eta, and its negative source pays
the TRUE completed post-height. The exact PMR companion baseline
then gives an actual positive source floor proportional to
j(1+S)^a0 on the native gated region.

The new mechanism is a finite descent of the height exponent under
the optional receiving operator. Some finite iterate of S becomes
bounded for every a0<1. No normalized pair-current closure is
claimed; the actual soft velocity rate and omitted spatial gate
must still be handled in that current.

## 1. Fixed original pair, gate, and operator

Retain precisely PMR36/NGC36's independent actual native pair,
original total height S=H_0+H_1 with source at most 2A, broad
midpoint base channels of common rate j, and fixed terminal T.
Use the same predictable legal-region/spatial gate

    Gamma_t=chi_t 1_(|X_0-X_1|<=(T-t)^kappa).

All native phase and expanded common-receiver trace hypotheses
of NGC remain in force. In particular, on Gamma>0 and
|W|<=(T-t)^nu, with 0<nu<1/sigma fixed, the original height
satisfies S>=c log(1/(T-t))-C.

Choose once and for all 0<a0<1 and thin BOTH actual physical
channels by the ORIGINAL sender factor

    w_a0(S_-)=a0(1+S_-)^(a0-1).                      (G1)

The combined selected intensity is 2Gamma j w_a0. Define K as
the original-adapted optional future post-value operator

    (K Y)_t=E[sum_(t<s<=T, selected)Y_s|F_t],         (G2)

with the independent auxiliary-mark averaging convention of
audited SRP36 v2 and NGC. The current acceptance bit does not
affect any original-adapted Y used below. The physical pair law,
all original rows, and every future remain unchanged.

The base clock has

    E[int_tau^T 2j_s ds|F_tau]<=K_pair               (G3)

at every honest stopping start. It also has the conditional
Carleson estimate from DSP: for 0<q<1,

    E[int_tau^T 2j_s(1+S_-)^q ds|F_tau]
      <=K_pair[1+S_tau+2A(T-tau)]^q/(1-q).           (G4)

This uses honest level-hitting times and Doob weak-L1 for the
original nonnegative supermartingale 1+S_t+2A(T-t). It does not
assume a finite first moment of its running supremum.

## 2. Every sublinear sender has a vanishing native tail norm

On the small-relative-velocity part of the native gate,

    w_a0(S_-)<=C[log(1/(T-t))]^(-(1-a0)).

On its complement j_t<=c(T-t)^(-nu sigma). Therefore for every
stopping start tau>=T-h0,

    E[N((tau,T])|F_tau]<=epsilon_a0(h0),
    epsilon_a0(h0)
      <=C K_pair[log(1/h0)]^(-(1-a0))
           +[2c/(1-nu sigma)]h0^(1-nu sigma)
      ->0.                                         (G5)

This is NGC's actual two-region argument with the new fixed
sender. The large-W estimate uses only w_a0<=1. On an earlier
interval ending at T-h0, the selected rate is at most 2c/h0.

Consequently NGC's Section 4 applies verbatim to THIS K: for
every fixed eta<infinity and every bounded original-adapted
cadlag forcing Y, the one GLOBAL equation

    R=Y+eta K R                                     (G6)

has a unique bounded solution, with deterministic
||R||<=C_(eta,a0)||Y||. A short tail is solved by contraction,
and the earlier bounded-rate interval by factorial Volterra
iteration with its ACTUAL cross-tail conditional contribution.
There is no potential reset at the auxiliary proof boundary.

## 3. The scalar power-descent inequalities

For source h>=0 and receiver h'>=0 put

    x=1+h,       y=1+h',       r=y/x.

Fix 0<b<=1 and put q=a0+b-1, so -1<q<1. The quantity to pay is

    w_a0(h)y^b=a0 x^q r^b.                           (G7)

### 3.1 Positive resulting exponent q>0

Use the increasing concave reservoir phi_q(h)=x^q-1. Its debit is

    D_q(h,h')=x^q[1-q+q r-r^q]>=0.                   (G8)

Because b<=1 and the bracket grows linearly with r at infinity,
there is C_(a0,b)<infinity such that

    a0 r^b<=C_(a0,b)[1-q+q r-r^q+1],  r>0.

Near zero and on compact r intervals this follows by continuity
and the additional constant one; at infinity it follows from
q>0 and r^q=o(r). Hence

    w_a0(h)y^b<=C D_q(h,h')+C x^q.                   (G9)

The complete actual concavity formula pays all D_q by
phi_q(S_tau)+2q A(T-tau). The base-channel expectation of the
remaining x^q term is paid by G4. On the fixed finite strip,

    K(1+S)^b <= C_(a0,b)(1+S)^q+C_(a0,b),
                                  q=a0+b-1>0.       (G10)

Constants here and below also retain A, strip length and K_pair.

### 3.2 Negative resulting exponent q<0

Use instead the BOUNDED increasing concave reservoir

    phi_q(h)=1-x^q,
    D_q(h,h')=x^q[-q r+r^q-1+q]>=0.                 (G11)

Its derivative is -q x^(q-1)<=-q<1. The scalar bracket grows
linearly with r at infinity and diverges at zero. The same
compactness/large-r argument gives

    a0 r^b<=C_(a0,b)[-q r+r^q-1+q+1].

Since x^q<=1, it follows that

    w_a0(h)y^b<=C D_q(h,h')+C.                       (G12)

The bounded reservoir and the base count G3 therefore prove

    K(1+S)^b<=C_(a0,b),       a0+b<1.                (G13)

For b=a0<1/2, q=2a0-1<0, this is root's proposed bounded
second-potential calculation. No receiving overshoot is discarded.

### 3.3 The zero exponent q=0

Here b=1-a0 in (0,1). The logarithmic reservoir has debit

    D_log=r-1-log r.

The elementary scalar bound a0 r^b<=C_b(D_log+1) yields

    K(1+S)^b<=C_b log(1+S)+C_b,       a0+b=1.         (G14)

It follows from the complete actual logarithmic debit and G3.
The original entrance moment qualifications are retained when a
globally integrable potential is required; conditional bounds
first hold on original finite-height/finite-mean components.

## 4. One more operator maps a logarithm to a bounded quantity

Let q0=1-a0 in (0,1), and use the bounded reservoir
phi(h)=1-x^(-q0), with

    D_phi=x^(-q0)[q0 r+r^(-q0)-1-q0].

The actual logarithmic receiving integrand satisfies

    w_a0(h)log y
       =a0 x^(-q0)(log x+log r)
       <=a0 x^(-q0)log x
             +a0 x^(-q0)(log r)_+
       <=C_a0 D_phi+C_a0.                           (G15)

Indeed sup_(x>=1)x^(-q0)log x=1/(e q0), and
(log r)_+<=C[q0 r+r^(-q0)-1-q0+1] for all r>0.
The bounded concavity debit and G3 then give

    K log(1+S)<=C_a0.                               (G16)

Again this is an expectation of TRUE post-values under the fixed
larger sender w_a0. It is not obtained by replacing that sender
with the derivative of the bounded reservoir.

## 5. A finite iterate of the original height is bounded

Starting with b=1, G10 gives

    K S<=K(1+S)<=C(1+S)^a0+C.                        (G17)

Each further application, while the resulting exponent is positive,
reduces it by 1-a0. After n applications the exponent is

    b_n=1-n(1-a0).

If it first becomes negative, G13 gives a bounded result. If it
equals zero, G14 gives a logarithm and G16 makes the next result
bounded. Constant terms stay bounded because K1<=K_pair. Thus
for the explicit finite integer

    N=floor(1/(1-a0))+1,

one has

    0<=K^N S<=D_a0<infinity.                        (G18)

Every preceding K^j S, 1<=j<N, is bounded by
C_j(1+S)^a0+C_j. These are conditional actual-law inequalities,
not finite-stage receiving moment claims.

The estimates in Sections 3--5 are used to prove existence and
growth of one new potential. They do not provide multiple
independent copies of the original concavity debit for a later
current estimate. The final source below is retained exactly.

## 6. One global true-receiver completion for arbitrary eta

Assume E(1+S_a)^a0<infinity; a finite original first-height moment
of each parent is sufficient. Fix any eta>=0. Let

    Y=K^N S,
    R=(I-eta K)^(-1)Y,
    P=sum_(j=1)^(N-1) eta^(j-1)K^j S+eta^(N-1)R.     (G19)

The bounded resolvent is the GLOBAL one from G6, with actual
cross-tail matching. Direct multiplication by K, using
R=K^N S+eta K R, gives

    P=K S+eta K P=K(S+eta P).                       (G20)

All terms are nonnegative and original-adapted, and

    0<=P_t<=C_(eta,a0)(1+S_t)^a0+C_(eta,a0).         (G21)

The finite sum is cadlag and the bounded resolvent has the
uniformly convergent tail/early construction. The entrance
moment gives P_a in L1. Thus P is the ordinary class-D terminal
potential of the TRUE completed receiving sum. With

    Sbar=S+eta P,

its exact actual compensator Bbar satisfies

    P_t=E[int_t^T Bbar_s ds|F_t],
    dP=dM-Bbar dt,
    Sbar>=S,       Sbar_T=S_T,
    dSbar<=(2A-eta Bbar)dt+d(local martingale).       (G22)

The original decreasing and all vertical terms remain. Each
physical remainder uses the true post-Sbar, including P_post.
Original adaptation makes it independent of the auxiliary
acceptance bit, so no receiving selection bias is omitted.

For every fixed delta0>0, sublinear growth also gives

    Sbar<=(1+delta0)S+C_(eta,a0,delta0).              (G23)

Uniqueness holds in the deterministic a0-power growth class.
A fixed-point difference can be iterated under K; the finite
descent above makes it bounded after finitely many applications,
and the bounded global resolvent uniqueness then gives zero.

## 7. The paid pair baseline retains the power gain

At a physical jump of parent i, its true original post-total
height is Y_i+H_(1-i), and Sbar_post is at least that. Therefore
the exact PMR separable receiving identity gives

    Bbar>=Gamma j w_a0(S_-)[S_-+L_native].          (G24)

On the native gate at all sufficiently small h, EGB's common-u
logarithmic receiver barrier gives L_native>=1. Hence

    Bbar>=a0 Gamma j(1+S_-)^a0.                     (G25)

For a decreasing convex feature g, the transformed product has
the true positive source eta[-g'(Sbar)]K_test Bbar, with the
full original relative row still used in its physical remainder.
There is one scalar tangent and no two-colour tangent imbalance.

The constants in G21 can grow very rapidly with eta, but are
fixed before a fine scale tends to zero. No parameter-dependent
potential reset occurs. The soft rate j, the omitted spatial
gate, true legal exits, copy current and normalization remain
substantive obligations for a closing argument.

## Exact sources and provenance

* NGC36, `particle_native_gated_arbitrary_gain_receiver_completion.md`,
  `29688d233c9a6a3a0f839ffb2cbb810f19e5c2bc`; direct audit
  `e00ca356e079d39d948d9b7aa1cd85df3547f613`.
* DSP36, `particle_diagonal_clock_sublinear_height_potential.md`,
  `297d6fd67064cc6734f4d5273e20cdb1598a88f1`.
* PMR36, `particle_pair_height_midpoint_receiver_source.md`,
  `696e3cf6b250f9253415e7c236845b269fcbb450`.
* EGB36 v2, `root_quantitative_extended_native_pair_barrier.md`,
  `b8703617035141d548d25fde30cd7080bec2f708`; independent audit
  `01be26a59271416528884441eb9237e9f55a4e75`.
* SRP36 v2 and its audit, exact blobs
  `39e9e09b630260025d87780473b27827a26996c5` and
  `4062b9cf4094599ba43819cfb96734c62d222e8b`.

Root proposed the exact a0<1/2 bounded reservoir. The extension
to a finite descent for every a0<1, the zero-exponent logarithmic
step, and the final global completion are proved explicitly here.
No additional external theorem is used.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
