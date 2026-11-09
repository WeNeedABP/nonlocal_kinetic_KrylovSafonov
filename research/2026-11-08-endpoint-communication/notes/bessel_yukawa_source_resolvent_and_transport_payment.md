# A positive Yukawa source pays the Bessel observation transport

Date: 2026-11-09 UTC. Author: `/root/paired_trace`.
Abbreviation: BYR.
Status: **exact kernel, source, resolvent and finite-floor transport identities;
independent audit requested.** The remaining original collision current is
not bounded by an integrable clock. This is an auxiliary native-law and
observation interface, not a resolution of the unrestricted target.

## 1. A positive observation ladder with an exact source derivative

Fix d>=1 and 0<sigma<2. Choose an integer m>d/2+4. With Fourier
convention f-hat(xi)=int exp(-i xi.w)f(w)dw, define probabilities

    p_(m,H)-hat(xi)=(1+H^2|xi|^2)^(-m),
    Gamma_H-hat(xi)=(1+H^2|xi|^2)^(-1),       H>0.        (BYR1)

Their positivity follows from the Gaussian-Gamma mixtures

    p_(m,H)(w)=1/Gamma(m) int_0^infinity
      t^(m-1)e^(-t)(4 pi H^2 t)^(-d/2)
                   exp(-|w|^2/(4H^2t))dt.              (BYR2)

The same formula with m=1 defines the Yukawa kernel Gamma_H. It can
be unbounded at zero in d>=2; it is an ordinary integrable, even
probability density. All its moments are finite. The Bessel densities
p_(m,H) are positive and have finite moments of every order as well.

The following three identities are exact:

    p_(m+1,H)=p_(m,H)*Gamma_H,
    w p_(m,H)(w)=-2m H^2 grad_w p_(m+1,H)(w),
    H partial_H p_(m,H)=2m[p_(m+1,H)-p_(m,H)].            (BYR3)

They follow by multiplying or differentiating BYR1. In particular,
the heavier positive flux population is a genuine ADDITIVE receiving
population, with an explicitly positive jump channel. No positivity
assertion about a ratio of Student characteristic functions is used.

For j<=4 one has

    |D^j p_(m,H)|<=C_(d,m,j) H^(-j)p_(m,H).             (BYR4)

Here is a direct proof, including the behavior at the origin. Scale
H to one and put a=m-d/2>4 and

    I_a(r)=int_0^infinity t^(a-1)exp(-t-r^2/(4t))dt.

Integration by parts in t gives

    I_(b+1)=b I_b+(r^2/4)I_(b-1).

For b>1, Cauchy-Schwarz and this recurrence imply

    r I_(b-1)<=2 I_b.

Also I_b<=I_(b+1)/b for b>0. Every order-j Cartesian derivative of
I_a(|w|) is a finite sum of monomials of degree j-2l times
I_(a-j+l), 0<=l<=floor(j/2). Apply the two inequalities successively
to bound its absolute value by C I_a. All intervening indices remain
positive because a>j. Differentiation at zero is justified directly
by the same integrable powers of t. This proves BYR4 without a
large-distance asymptotic formula. In particular, shifts of size <=H
change p_(m,H) by at most fixed multiplicative constants.

The Yukawa channel obeys the full stable domination

    Gamma_H(w)<=C_(d,sigma) H^sigma |w|^(-d-sigma),
                                           w!=0.       (BYR5)

For example, the Gaussian integrand at H=1 is bounded by
C |w|^(-d-sigma)t^(sigma/2); integrate it against e^(-t)dt.
Scaling proves BYR5. This argument also applies to every fixed m.
It retains the full tail and does not require a first moment of the
original physical velocity distribution.

## 2. Exact binary resolvent identity

Let P_0,P_1 be nonnegative smooth phase densities of total combined
mass one, obtained by convolution with p_(m,H) in velocity. The
other observation variables, including x and any revealed labels,
are kept unchanged. Put

    P=P_0+P_1,             b=P_1/P,
    G_i=P_i*_v Gamma_H,    G=G_0+G_1,    beta=G_1/G,
    r_P=int P b(1-b),      r_G=int G beta(1-beta),
    R_G=int G(b-beta)^2,   R_P=int P(b-beta)^2.           (BYR6)

Only nonzero components need be considered. At the positive copy
floors used below, all relevant densities are positive. Let

    D_H(b)=int P(z)int Gamma_H(w)
                [b(z+(0,w))-b(z)]^2 dw dz.             (BYR7)

The usual common-channel orthogonality and the Yukawa resolvent give
the stronger exact identities

    D_H(b)=r_G-r_P+R_G,
    r_G-r_P=2H^2 int G|grad_v beta|^2+R_P.              (BYR8)

Consequently

    D_H(b)=2H^2 int G|grad_v beta|^2+R_P+R_G.            (BYR9)

For the second identity, BYR1 says P_i=(I-H^2 Delta_v)G_i.
The binary variational identity is

    E(P)=int[2 beta P_1-beta^2 P]+R_P,
    E(P)=int P b^2.

Substitution and integration by parts give

    int[2 beta P_1-beta^2 P]
          =E(G)+2H^2 int G|grad_v beta|^2.

The tag masses are unchanged, so E(P)-E(G)=r_G-r_P. This proves
BYR8. The first identity follows by expanding BYR7, or by evaluating
the receiving squared error at b:

    Err_G(b):=sum_i int G_i(i-b)^2=r_G+R_G=r_P+D_H(b).
                                                               (BYR10)

All terms are finite. One may first use compact cutoffs and smooth
priors. BYR4 bounds the relative velocity derivatives of G_i; b,
beta lie in [0,1], and P,G have finite mass. Cutoff errors vanish
by these bounds. No moment of the incoming velocity is required.

## 3. The exact transport term and its source payment

Let rho_i be any common prior and set P_i=rho_i*_v p_(m,H), so that
G_i=rho_i*_v p_(m+1,H). The vertical-convolution transport commutator
is the finite-mass vector density

    M_i=rho_i*_v[w p_(m,H)(w)]
          =-2mH^2 grad_v G_i,
    int |M_i|<=C_m H mass(rho_i).                       (BYR11)

This is STP's same-population commutator. Its exact contribution to
the integrated binary information is

    W_m=-2 int(M_1-bM).grad_x b
       =4mH^2 int[ G grad_v beta
                         +(beta-b)grad_vG ].grad_x b.   (BYR12)

Define the receiving-weighted spatial Fisher term

    F_x^G(b)=int G|grad_x b|^2.

BYR4 applies to G, so |grad_vG|<=C_m G/H. Cauchy-Schwarz, BYR9,
and BYR12 therefore give

    |W_m|<=C_m H sqrt[D_H(b) F_x^G(b)].                 (BYR13)

For any a>0 this implies

    |W_m|<=a D_H(b)/2+C_m H^2 F_x^G(b)/a.              (BYR14)

Thus the genuinely favorable receiving penalty pays the velocity
derivative AND the receiving posterior mismatch. The term left in
BYR14 is a spatial Fisher term. No x derivative of the original
row, mixed Hessian of b, or arbitrary smoothing of an actual
minimizer has been introduced.

For comparison, direct integration by parts also gives, in scalar
notation with summation over the d coordinates,

    W_m=4mH^2 int G grad_x b.grad_v b
           -4mH^2 int G(beta-b) partial_x partial_v b.  (BYR15)

Both terms in BYR15 must be retained. BYR13 is useful precisely
because BYR9 bounds the alternative beta-gradient representation.

If the incoming joint copy has the inherited relative spatial
score at positive copy time tau,

    |grad_x P_i|<=C_x tau^(-1-1/sigma)P_i,              (BYR16)

then |grad_xb|<=2C_x tau^(-1-1/sigma)b(1-b). Hence

    F_x^G(b)<=4C_x^2 tau^(-2-2/sigma)Err_G(b)
       =4C_x^2 tau^(-2-2/sigma)[r_P+D_H(b)].            (BYR17)

BYR13--14 themselves do not require BYR16. The latter is the same
positive-copy score input used in STP, not an assertion that an
arbitrary physical descendant retains a birth convolution.

## 4. A genuine critical source on one unchanged native field

Start from the original TSC law and its fixed continuous sharp field
U_alpha, tag I, and predictable full even row k in a fixed structural
interval. The native decreasing-source decomposition has its strict
curvature margin. For a fixed total diagonal time L, at physical
time s<L set tau=L-s and introduce the additive source

    h_tau(w)=f(tau)Gamma_(H(tau))(w),
    q_s(w)=k_s(w)+h_(L-s)(w)/nu(w).                    (BYR18)

Choose f(tau)H(tau)^sigma=c_s sufficiently small that BYR5 gives
h_tau<=lambda_* nu/2, with the same margin convention as CSP.
For coarse remaining times use a bounded cutoff which is zero
for tau>=1. On the fine interval use

    H(tau)=epsilon tau^(1/sigma),
    f(tau)=c_s H(tau)^(-sigma)
                     =c_s epsilon^(-sigma)/tau.        (BYR19)

This is a genuine added physical source. One way to construct its
law is exactly CSP's finite-prefix marking: h_tau is a subchannel
of the old row, and its count N has deterministic rate f(tau).
The prefix density 2^N exp(-int f) doubles that subchannel. On each
strict prefix it is a martingale of finite second moment and keeps
the initial tagged law. The prefix laws are consistent. Their
bounded stable-comparable characteristics give a terminal velocity
limit and the kinetic position limit, as in CSP3. The marked
terminal likelihood need not be uniformly integrable. It is not
used to transfer a terminal estimate from the old law.

The native field/source budgets hold directly on this new law.
Indeed, the added raw-field drift is the actual symmetric receiver
pairing

    (1-2I)f/2 int delta_w^2 U_alpha Gamma_H(w)dw.

Its absolute value is at most C fH^sigma times the original full
absolute-curvature clock. The choice of c_s consumes at most half
the available margin. This also explains why there is no
logarithmic loss from representing Gamma_H as a mixture of coarser
observations. All tails are paid by the direct BYR5 domination.
The same bounded row and fixed field then give CSP's uniform native
terminal and averaged fine-face estimates.

The physical law in BYR18 is fixed for each L throughout the next
calculation. Neither P nor G replaces that law. LAR receiving rows,
if used to estimate a collision distribution, are not substituted
for q_s in this construction.

## 5. Exact source, scale and transport ledger

Let rho_i(t,tau) be the usual joint future-copy densities of this
ONE law with L=t+tau, and observe them further with p_(m,H(tau)).
Let T_k^(m) be the full ORIGINAL-k residual collision current after
this observation, including the fixed additive-copy subtraction
A L_nu, as in STP. The source is displayed separately. Write
D=partial_t-partial_tau and E_m=int P b^2. Then

    D E_m=T_k^(m)+W_m-[f(tau)-a_m(tau)]D_H(b),
    a_m(tau)=2m H'(tau)/H(tau).                         (BYR20)

The source contributes -f D_H(b), exactly. The changing observation
contributes +a_m D_H(b), exactly, by the third identity of BYR3.
In particular compensating the changing scale consumes the SAME
favorable source penalty; it cannot be counted a second time.
The coefficient f is the actual physical source rate, not a rate
assigned to a receiving-row representation. If the complete-row
current T_q^(m) is used instead, -f D_H is already inside it.

No derivative of an earlier history or likelihood occurs in BYR20:
D is the physical derivative at fixed L. The source protocol over
that history is already fixed. Only the explicit present observation
H(tau) is differentiated. Transport integration by parts is exactly
STP's cutoff argument. M has a global L1 bound by BYR11, even when
the physical velocity itself lacks a first moment.

Set a_eff=f-a_m>0. Equations BYR14 and BYR20 give the finite-floor
inequality

    D E_m<=T_k^(m)-a_eff D_H(b)/2
                         +C_m H^2 F_x^G(b)/a_eff.       (BYR21)

This is the source-plus-spatial-Fisher form, before replacing the
Fisher term by a copy score. For the critical scales BYR19,

    a_m=2m/(sigma tau).

Choose epsilon so small that a_m<=f/2. If BYR16 holds, BYR17 and
a further smallness choice for epsilon give

    D E_m<=T_k^(m)-f D_H(b)/8
                    +C_(m,c_s) epsilon^(sigma+2)r_P/tau.
                                                               (BYR22)

Explicitly, the positive term before the second absorption is

    C_m H^2 a_eff^(-1)tau^(-2-2/sigma)[r_P+D_H(b)]
       <=C_(m,c_s) epsilon^(sigma+2)[r_P+D_H(b)]/tau.

Its D_H coefficient is at most f/8 when
C_(m,c_s)epsilon^(2sigma+2)<=c_s/8. The constants and epsilon are
fixed before alpha tends to zero. Thus mixed transport does not
force a large additional critical coefficient: it is paid by the
true source refit, leaving an arbitrarily small fixed multiple of
r_P/tau. That remaining clock is still NOT integrable at tau=0.

The same actual law supports any finite ladder m_0<=m<=M and fixed
nonnegative weights c_m. Put E_*=sum c_m E_m, r_*=sum c_m r_m.
For epsilon chosen using M, the exact and absorbed formulas are

    D E_*=sum c_m[T_k^(m)+W_m-(f-a_m)D_(H,m)],
    D E_*<=sum c_m T_k^(m)-f/8 sum c_m D_(H,m)
                         +C_(M,c_s)epsilon^(sigma+2)r_*/tau.
                                                               (BYR23)

There is no assumption of an infinite summable ladder or vanishing
upper index face. All displayed populations are observations of
the same physical law and its same tag.

## 6. The exact remaining collision obligation

BYR4 and its bounded-shift consequence allow LAR's angular Laplace
construction to be used with this Bessel observation in place of
its Student observation. Its proof only used those two properties.
For a_0>A and the full original action, it gives

    T_k^(m)<=C H^(-sigma)r_m
           -(a_0-A)int P int(Delta_w b)^2nu(dw).        (BYR24)

With H=epsilon tau^(1/sigma), the positive coefficient in BYR24
is C epsilon^(-sigma)/tau. This is critical and grows when epsilon
is made small to absorb transport. BYR22 is therefore not an
integrable upper bound for the native logarithmic pressure.

A sharper comparison must preserve the color-dependent LAR
receiving rows, the entire favorable stable square, and the exact
Yukawa source penalty D_H. Merely replacing the LAR receiving
error by r_m, or replacing the new actual law by a receiving
finite-activity process, does not supply that comparison.

At positive floors the coarse/fine pressure identities are ordinary
ones. The coarse source cutoff keeps the old population at tau=1;
the extra fixed Bessel observation still has a positive common
component. At fixed alpha, all finitely many observations tend to
the actual terminal phase as tau tends to zero. The native field
budget therefore gives the same O(alpha) averaged fine risk as
CSP, on the actual moving strip. These facts do not bound the
remaining integral of r_*/[tau(r_*+eta)]. One cannot discard that
integral, choose a favorable fine strip without its actual law,
or call its arbitrarily small coefficient an integrable error.

## Provenance and scope

The finite-source binary square, the vertical-convolution transport
commutator, and critical bounded-characteristic prefix extension
are inherited respectively from the ordinary source/CAP ledger,
STP, and CSP. The scale-gap principle also appears in SIG. The
new interface here is the explicitly positive Bessel/Yukawa
ladder, the exact resolvent Fisher/refit identity BYR9, and its
use to pay the same observation's mixed transport while retaining
the original full action and actual source law.

Frozen inputs read in full:

- STP, student_smoothing_temporal_log_gap_and_native_faces.md,
  4e9be74162b202664b30ab3cc0cda9405ffb64a2.
- CSP, critical_smooth_source_projective_native_law.md; this note
  uses its bounded-characteristic construction, not its specific
  Student complementary source as the source in BYR18.
- SIG, student_scale_gap_and_critical_source_absorption.md.
- LAR, positive_laplace_angular_receiving_refit.md,
  172a5475a8568ade81dfd2e820f3d086007c6761; independently audited at
  c398327acd4a89394d99662f4b1936911a34713d.

The unrestricted target remains unresolved.
