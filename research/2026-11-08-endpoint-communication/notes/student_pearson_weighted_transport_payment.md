# A weighted gradient estimate pays the Pearson source transport

Date: 2026-11-09 UTC. Author: /root. Abbreviation: PGT.
Status: **proved auxiliary observation estimate; independent audit requested.**
The estimate holds at every stable order. It is not an upper estimate
for the original collision covariance or a target resolution.

## 1. A general probability channel with an order-zero gradient

We first state a purely analytic lemma. Let Gamma_H be a positive even
probability density on R^d. Its distributional gradient is represented
off zero by an odd locally integrable-away-from-zero kernel. Fix the
dimension-dependent number L_d=10(1+sqrt(d)). Assume

    Gamma_H(w)>=c H^(-d)            if 0<|w|<=L_d H,
    |grad Gamma_H(w)|<=C Gamma_H(w)/H    if |w|>H,
    int_(|w|<=H)|w||grad Gamma_H(w)|dw<=C,
    sup_xi |xi| |Gamma_H-hat(xi)|<=C/H.                (PGT1)

The distributional gradient on |w|<=H is understood as its odd
principal value, with no additional distribution supported at zero.
The constants may depend on d and on the fixed channel, but not on H.

Let P be a positive integrable C1 function with

    |grad P|<=C_0 P/H.                                (PGT2)

Let b be a smooth bounded function, 0<=b<=1, and put

    G=P*Gamma_H,        G_1=(P b)*Gamma_H,
    S=grad G_1-b grad G,
    D_Gamma(P,b)=int P(u)int Gamma_H(v-u)
                                      [b(v)-b(u)]^2dv du.

Then

    int |S(v)|^2/G(v)dv
                   <=C_1 H^(-2)D_Gamma(P,b).           (PGT3)

Only C_0 and the constants in PGT1 enter C_1. No derivative bound
on b, first moment of P, or global Muckenhoupt property of P is
required. The proof uses local comparability of P, not a global
weighted singular-integral theorem.

## 2. Proof by a local partition and an exact far-channel estimate

PGT2 implies P(v+w)/P(v) lies between exp(-C_0|w|/H) and
exp(C_0|w|/H). In particular, the local lower bound in PGT1 gives

    G(v)>=c_0 P(v).                                   (PGT4)

Write T=grad Gamma_H as a convolution operator. Plancherel and the
last bound in PGT1 give ||T||_(L2 to L2)<=C/H, componentwise or
as a vector operator. The far kernel

    T_far(w)=1_(|w|>H)grad Gamma_H(w)

has L1 norm at most C/H. Consequently

    T_near=T-T_far

is an L2-bounded odd principal-value convolution operator, with
norm at most C/H and support in the closed ball of radius H.
There is no need to assert that its absolute kernel is integrable.

The exact commutator formula is

    S(v)=int grad Gamma_H(w)P(v-w)[b(v-w)-b(v)]dw.      (PGT5)

For the far part, Cauchy--Schwarz and PGT1 give

    |S_far(v)|^2/G(v)
       <=C H^(-2)int_(|w|>H)Gamma_H(w)P(v-w)
                                      [b(v-w)-b(v)]^2dw.

Integration is bounded by C H^(-2)D_Gamma(P,b).

For the near part partition R^d into disjoint cubes Q of side H.
Let Q^+ be the concentric cube of side 5H; it contains every point
v-w with v in Q and |w|<=H. Let p_Q=P at the center of Q, and
let b_Q be the unweighted average of b over Q^+. On Q^+,

    c p_Q<=P<=C p_Q,                                  (PGT6)

with uniform constants. For v in Q, the near part has the exact
decomposition

    S_near(v)=T_near[P(b-b_Q)1_(Q^+)](v)
                          -(b(v)-b_Q)T_near P(v).     (PGT7)

Localizing the first input does not change its value on Q because
the kernel has radius H. The first term in PGT7, PGT4, PGT6 and
the unweighted L2 bound give

    int_Q |first term|^2/G
              <=C H^(-2)p_Q int_(Q^+) |b-b_Q|^2.      (PGT8)

Oddness and the weighted first absolute moment in PGT1 also give

    |T_near P(v)|
      =|PV int_(|w|<=H)grad Gamma_H(w)[P(v-w)-P(v)]dw|
      <=C P(v)/H.                                    (PGT9)

Indeed the difference of P is at most C|w|P(v)/H on this ball.
This proves the same upper bound PGT8 for the second term.

Every pair of points in Q^+ has separation at most 5sqrt(d)H,
which is below L_d H. The first inequality in PGT1 and PGT6,
together with the elementary variance identity, imply

    p_Q int_(Q^+) |b-b_Q|^2
      <=C int_(Q^+)du int_(Q^+)dv P(u)Gamma_H(v-u)
                                             [b(v)-b(u)]^2.
                                                               (PGT10)

The enlarged cubes have bounded overlap. A pair (u,v) belongs to
at most a dimension-dependent number of the sets Q^+ times Q^+.
Summing PGT8--10 therefore pays the whole near part by
C H^(-2)D_Gamma. Combining it with the far estimate proves PGT3.

All local inputs in the L2 argument are bounded on their compact
cubes. Distributional convolution agrees there with the principal-
value expression by local smoothness and the first-moment bound.
One may alternatively begin with compact smooth cutoffs, prove the
uniform nonnegative bounds, and pass by localization and Fatou.
The proof never uses an unweighted global L2 norm of P or b.

## 3. The positive Student--Pearson channel satisfies the assumptions

Write sigma=2s in (0,2), a=sigma/2, and let p_H^+ be the normalized
Student density with tail order d+sigma+2. Let p_H^- be the normalized
Student density with tail order d+sigma, using the SAME scale H:

    p_H^+(w)=c_+ H^(sigma+2)
                         (H^2+|w|^2)^(-(d+sigma+2)/2),
    p_H^-(w)=c_- H^sigma
                         (H^2+|w|^2)^(-(d+sigma)/2).

Their positive connecting channel Gamma_H is given by the Stieltjes
formula for the adjacent Bessel quotient:

    Gamma_H-hat(xi)
      =sigma K_a(H|xi|)/[H|xi| K_(a+1)(H|xi|)],
    p_H^+*Gamma_H=p_H^-.                              (PGT11)

The complete positive mixture and full-tail checks are in PSR,
`positive_student_pearson_source_and_receiving_row.md`, frozen Git blob
`b977412115d5499523cc2c73fcad1b98b5ebd48a`. The imported
Stieltjes representation is checked against Mourad E. H. Ismail,
*Integral Representations and Complete Monotonicity of Various
Quotients of Bessel Functions*, Canadian Journal of Mathematics 29
(1977), 1198--1207, DOI
[10.4153/CJM-1977-119-5](https://doi.org/10.4153/CJM-1977-119-5).
Its normalization is retained; no sign of a characteristic-function
ratio is assumed without that positive representation.

For clarity, the analytic inputs used here are the following exact
consequences of that mixture, with r=|w|:

    Gamma_H(w)>=c_L H^(-d)                 for r<=L H,
    |grad Gamma_H(w)|<=C H^(-1)r^(-d)     for r<=H,
    Gamma_H(w) approximately H^sigma r^(-d-sigma)
                                            for r>=H,
    |grad Gamma_H(w)|<=C H^sigma r^(-d-sigma-1)
                                            for r>=H. (PGT12)

The first three requirements in PGT1 follow immediately. For the
last, the positive integral representation

    K_a(q)=int_0^infinity exp(-q cosh t)cosh(a t)dt

gives K_(a+1)(q)>=K_a(q) for a>0, q>0. Hence

    |xi|Gamma_H-hat(xi)<=sigma/H.                      (PGT13)

The distributional derivative is the odd principal value of its
ordinary radial derivative. This follows by integration by parts
outside a small ball: the constant boundary term vanishes by
oddness and the remaining boundary error is O(r) times the
locally integrable surface amplitude. For d=1 the logarithmic
singularity has the same cancellation. Thus there is no hidden
delta contribution in the gradient operator.

These facts establish PGT1 for every sigma in (0,2), including
sigma<1. The derivative kernel need not have finite Fisher
information; PGT3 does not require it.

## 4. Application to the exact same-population transport term

Let rho_0,rho_1 be the original tagged population after any specified
common joint observation. Define

    P_i=rho_i*_v p_H^+,       P=P_0+P_1,       b=P_1/P,
    G_i=P_i*_v Gamma_H=rho_i*_v p_H^-,         G=G_0+G_1.

The Student relative derivative bound gives PGT2, uniformly over
the arbitrary incoming population. For singular unchanged spatial
marginals, the lemma is applied after disintegration in that variable
and then integrated; it needs only the velocity densities.

The Pearson identity has the exact normalization

    w p_H^+(w)=-(H^2/sigma)grad_w p_H^-(w).

Consequently the vertical observation's actual transport commutator is

    M_i=rho_i*[w p_H^+]=-(H^2/sigma)grad_v G_i,
    W=-2 int(M_1-bM).grad_x b
          =(2H^2/sigma)int(grad_vG_1-b grad_vG).grad_xb.
                                                               (PGT14)

PGT3 and Cauchy--Schwarz give the all-order bound

    |W|<=C H sqrt[D_Gamma(P,b) F_x^G(b)],
    F_x^G(b)=int G|grad_x b|^2.                       (PGT15)

Thus, for any f>0,

    |W|<=f D_Gamma(P,b)/2+C H^2 F_x^G(b)/f.           (PGT16)

A genuine common source f Gamma_H contributes exactly -fD_Gamma
to the frozen-tag information current. This is the same positive
channel which produces G; the receiving population has not been
replaced. Its full stable domination Gamma_H<=C H^sigma nu allows
the bounded-row physical source constructions of CSP when
fH^sigma is chosen within the native curvature margin.

The quantity M has finite global L1 norm because p_H^+ has a finite
first moment. The heavier receiving population may lack a first
moment when sigma<=1; neither its moment nor a moment of the
original physical velocity is used in PGT14--16.

Under the inherited joint-copy spatial score at a positive floor tau,
the same binary receiving-error calculation as BYR gives

    F_x^G(b)<=C tau^(-2-2/sigma)[r_P+D_Gamma(P,b)].     (PGT17)

With f proportional to H^(-sigma), the transport remainder is
therefore C H^(sigma+2)tau^(-2-2/sigma) times the indicated risk
and source penalty. A logarithmically narrower scale can make
this transport coefficient integrable. Its separate changing-scale
term must still be retained and paid; PGT does not identify it with
the Yukawa/Bessel scale derivative.

In particular, this lemma does not remove PSR's remaining colored
receiving-row covariance, the original unsmoothed current in a
combined observation ledger, or the same-physical-time spatial
trace. It supplies a positive source payment of the Pearson
transport at all stable orders, with its exact hypotheses and
remaining costs visible.

