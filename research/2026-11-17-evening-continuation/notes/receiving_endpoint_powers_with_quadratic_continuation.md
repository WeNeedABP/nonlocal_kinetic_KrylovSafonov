# Endpoint powers with a quadratic tail and their exact native scope

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **EQT28**, version 1.
Status: proved auxiliary profile construction and native moment/face
calibration. No free absorption of the mixed Gaussian source, and no
complete entropy clock for these evolving weights, is claimed.

## 1. Convex amplitudes and actual endpoint weights

For k>=4 define the nonnegative convex C1 function

    a_k(w)=0,                         w<=0,
           w^(k/2),                   0<=w<=1,
           1+(k/2)(w-1),              w>=1.             (EQT1)

Its derivative matches at 0 and 1. It has a locally Lipschitz
derivative, sufficient for the ordinary jump chain formula at a
fixed classical stage. Set

    b_1(w)=a_k(w)^2,
    b_0(w)=a_k(1-w)^2.                                  (EQT2)

Both b_i are nonnegative convex C1 functions. They coincide with
the endpoint powers w^k and (1-w)^k on [0,1], but their growth
outside that interval is only quadratic. In particular, if
O=dist(w,[0,1]),

    b_0(w)+b_1(w) <= 1+kO+(k^2/4)O^2.                 (EQT3)

The two colors are weighted finite measures; their sum is not
renormalized to probability.

For every pair of TRUE raw receiving values w,w', convexity of
a_k gives the exact inequality

    b_1(w')-b_1(w)-b_1'(w)(w'-w)
       =[a_k(w')-a_k(w)]^2
         +2a_k(w)[a_k(w')-a_k(w)-a_k'(w)(w'-w)]
       >=[a_k(w')-a_k(w)]^2.                            (EQT4)

The same formula holds for b_0 and the amplitude a_k(1-w).
It includes all overshoots beyond [0,1]; none is clipped.

## 2. Raw nearly-martingale native law

Use GEC27's original common row and raw classical W_j, whose
stopped drift is g_j with |g_j| tending to zero at fixed alpha.
The original row stays in [lambda,Lambda]. Keep W_j frozen at
its TRUE box exit if a stopped label is used, and continue the
phase on the same common law. The bounded fixed-j raw label
then has the standard martingale plus predictable-drift
decomposition. Applying EQT2 gives positive convexity births
for each color, in addition to the signed drift b_i'(W_j)g_j.

There is no clipping drift in this construction: the functions
are applied to raw W_j. Their true convex birth measures retain
the nonnegative square in EQT4. This is a source identity, not
a statement that those births absorb a Gaussian mixed current.

To remove the small raw drift, do not simply multiply g_j by
a growing global derivative. A safe order is to insert a fixed
auxiliary phase fence R at fixed alpha,k and observation floor.
On that compact pre-exit region, the native range envelope
bounds b_i'(W_j) uniformly in j, and the source tends to zero.
Then let R increase, paying its actual receiving overshoots.
Equivalently one may establish a diagonal fence choice against
the actual source errors. The assertion |g_j|->0 by itself
does not prove k M_j^(k-1)|g_j|->0 on growing boxes.

## 3. The endpoint parameter k alpha may be a large fixed constant

Fix a structural K>0, as large as desired but independent of
alpha, and take k=ceil(K/alpha), increasing it to at least four.
The native true-range bounds are

    E O_j <= C alpha+o_j(1),
    E O_j^2 <= C alpha^2+o_j(1),                         (EQT5)

at fixed alpha before taking the classical/box limits. Thus
EQT3 gives a uniform total-weight bound

    E[b_0(W_j)+b_1(W_j)] <= C(1+K+K^2)+o_j(1).          (EQT6)

Only the SECOND raw overshoot moment is needed. There is no
restriction k alpha<sigma caused by a k-th raw tail moment.
For a true large box exit, the weights grow as a fixed multiple
of 1+k^2 |W_j|^2; the original range cutoff produces powers
R_j^(2alpha-beta), which vanish at fixed alpha,k when
2alpha<beta. All original receiving tails remain present.

The initial near-bit estimate also gives positive coarse
color masses for any fixed K. Conditional on original I=1,
E W_j(0)>=1-C alpha, up to the vanishing fixed-alpha error.
Since b_1 is globally convex,

    E[b_1(W_j(0)) | I=1]
       >=b_1(E[W_j(0)|I=1])
       >=(1-C alpha)^k >=c_K>0                         (EQT7)

for small alpha. The complementary argument gives the same
bound for color zero. Original initial color probabilities
are fixed and positive. The initial phase support stays in
its original fixed compact set. Hence a genuine coarse
Gaussian has a positive power-entropy face depending on K,
but not tending to zero with alpha.

One may take c_K of exponential size exp(-C K); its smallness
is allowed because K is fixed before alpha tends to zero.
The often imposed condition k alpha->0 is therefore not
necessary for positivity of this coarse face.

Taking expectations in the convex chain identities bounds the
TOTAL convex births by C(K+K^2), after the raw source is removed.
For fixed large K this is not a vanishing budget. Their sign,
rather than a claim that their absolute mass tends to zero,
would have to be used in a complete current argument.

## 4. Static fine face for the actual endpoint-weighted colors

Before the true box exit, both colors are functions of the
same classical W_j at the actual phase. On the gray region
delta<=W_j<=1-delta,

    b_0(W_j)+b_1(W_j)<=2(1-delta)^k<=2exp(-k delta).     (EQT8)

On W_j<=delta the wrong endpoint weight b_1 is at most
delta^k; on W_j>=1-delta the other weight has the same bound.
Outside [0,1] exactly one endpoint weight is nonzero. Thus
the sharp good-set separation and the nearest-good-set
Gaussian classifier give the homogeneous Brier estimate

    B_endpoint <= C_K exp(-k delta)
                   +C_K exp[-c(h/R)^2]
                   +m_bad,                             (EQT9)

where h is the actual separation supplied by the sharp native
modulus, and m_bad is the total weight of any frozen-after-box
exceptional population. For the order of limits above, m_bad
tends to zero at fixed alpha,k and Gaussian floor. The
classifier estimate is against these actual weighted colors;
it does not infer a zero wrong-color probability for the
original immutable bit.

For degree-one binary power entropy with fixed 0<p<=1/2,
Jensen relative to the finite total mass m gives

    E_p <= m^(1-p) B_endpoint^p.                        (EQT10)

Take delta=alpha log L, L=log(1/alpha), and choose a structural
polynomial-log width R_f=L^(-K_f) below the guaranteed good-set
gap. Then k delta=K log L+o(1). The first error in EQT9 is
L^(-K); its Gaussian tail can be made smaller than any fixed
negative power of L by increasing K_f above the gap exponent.
Consequently the fine entropy is at most C_K L^(-Kp) after
the true box and classical errors are removed.

This is a real gain in the static face: K can be any fixed
structural number because the quadratic continuation pays
the raw tails. It would defeat a clock multiplier L^(C p)
if a COMPLETE evolving-weight current with a structural
Fisher reserve were available. That latter hypothesis has
not been proved here.

## 5. The remaining mixed-source obstruction

The positive births in EQT4 do not by themselves leave a free
Gaussian Fisher reserve. In a local calculation for a pure
geometric overlap, the frozen score square, mixed amplitude
term, and endpoint-power birth have the schematic form

    R sum_i a_i delta_i^2
      -2R sum_i a_i xi_i delta_i
      +R sum_i a_i (1-1/k)xi_i^2,                     (EQT11)

where xi_i is the logarithmic endpoint-weight gradient and
delta_i is the corresponding density-score difference. Its
minimum in xi is negative, of size
-R sum_i a_i delta_i^2/(k-1). Thus spending all available
convex birth can consume the entire positive frozen Fisher.
The quadratic continuation has its own fixed curvature ratio
outside the interval; it does not repair this issue for free.

Different latent endpoint branches can carry independently
chosen local gradients of the common field. Gradients of
size 1/k are compatible with an order-alpha^2 native square
budget when k is of order 1/alpha. Therefore one cannot
reject this square-completion diagnostic merely by citing
the scalar order-alpha bracket estimate.

EQT11 is recorded as a warning from the joint investigation,
not as a fully realized native counterexample or a proof
that every common-field current fails. The unresolved task
is an actual Gaussian/common-law estimate that retains
enough Fisher after the two endpoint mixed sources and all
births are included. The quadratic-tail and static-face
construction alone is not that estimate.

## Provenance

- GEC27 v1, blob `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`:
  the actual same-bound raw nearly-martingale row, true
  overshoots, compact initial priors and sharp modulus.
- CPB v2, blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`:
  the corresponding first/second true-range moment bounds
  and fixed-alpha classical limiting convention.
- The endpoint-power route and critical local square
  completion were developed jointly with root and
  product_current. EQT1--10 are the quadratic-continuation
  repair derived here.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
