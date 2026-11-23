# Predictable rounding variance extends the spatial countertest to sigma below 3/2

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **FLV35-countertest**.
Status: written auxiliary extension; independent audit requested.

This extends ONLY the order range of the generic same-clock spatial
countertest FLR35. It does not supply a native source bound, genuine
contact representation, or a counterexample to the classical PDE target.
The actual reset construction is unchanged.

## 1. Frozen input and improved statement

Use the complete finite hybrids and notation from
`root_forecast_lattice_velocity_reset_spatial_separation.md`, exact blob
`e326bd2fcc586280832b0e76adc77fe2ed87ba92`, independently audited in
`communication_audit_forecast_lattice_spatial_countertest.md`, blob
`cc857b3f377c6a82d27d58a024c7d0f268f6e7d4`.
The original source remains unchanged. It proves the countertest for
sigma<1 using the coarse bound N r^2 on reset variance.

For every FIXED `0<sigma<3/2`, the SAME two offset-lattice hybrids satisfy
all of its conclusions: common initial state and reference noise,
continuous positions, vanishing expected total velocity-reset quadratic
variation, exact L2 maximal convergence of path DIFFERENCES to the
constant reference, and asymptotically mutually singular time-retaining
spatial occupations. Each occupation is also at total-variation distance
tending to two from the constant reference occupation.

The improved parameter ranges are

    0<p<1/(2 sigma),                         if 0<sigma<=1,
    1-1/sigma<p<1/(2 sigma),                 if 1<sigma<3/2,
    2p<b<1/sigma                             in both cases.       (L1)

Put Delta=1/N, r=Delta^p, L=Delta r, eta=Delta^b, and e=Delta eta,
as in the frozen source. No conclusion at or above sigma=3/2 is inferred
from these estimates.

## 2. The forecast residual remembers two previous intervals

Let t_j=j Delta, let Y_j be the chosen lattice point at reset j, and put

    J_j=J_(t_j),
    I_j=int_(t_(j-1))^(t_j) [J_s-J_(t_(j-1))] ds.

The exact identities already used in FLR are

    X_(t_j)=Y_(j-1)+I_j,
    V_(t_j-)= [Y_(j-1)-X_(t_(j-1))]/Delta
                                      +(J_j-J_(j-1)).

Consequently for every j>=2 the pre-reset forecast obeys

    B_j=X_(t_j)+Delta V_(t_j-)
       =2Y_(j-1)-Y_(j-2)+R_j,
    R_j=-I_(j-1)+I_j+Delta(J_j-J_(j-1)).                (L2)

For either offset a=0 or a=1/2, `2Y_(j-1)-Y_(j-2)` belongs to the
SAME lattice L(Z+a). This is why only the residual R_j needs rounding.
The first TWO resets are treated by the crude r^2/4 variance bound:
at j=1 the initial position zero is not in the half-shifted lattice,
so applying L2 there would be incorrect.

## 3. Exact conditional rounding variance

For a number B between adjacent lattice points l and l+L, barycentric
rounding has variance

    (B-l)(l+L-B)
       <= L dist(B,L(Z+a)) <= L min(|R|,L/2)

whenever B equals a point of L(Z+a) plus R. After division by Delta^2,
L2 therefore gives, conditionally on the full pre-reset history,

    E[|Delta V_j|^2 | before]
       <=(r/Delta) min(|R_j|,L/2),     j>=2.            (L3)

The residual R_j may be correlated with the past lattice points; no
independence of those objects is required. The distance identity is
pathwise. The barycentric randomizer itself is still fresh, so each
reset increment retains conditional mean zero.

## 4. The residual has the original stable scale

Write the two preceding intervals in coordinates u in [0,Delta]. Then
R_j is the sum of two integrals against independent stable increments:

    -int_0^Delta (Delta-u) dJ^(previous)_u
       +int_0^Delta (2Delta-u) dJ^(current)_u.          (L4)

These formulas follow by integration by parts for I_j, or by deterministic
stable stochastic integration. Thus R_j is symmetric sigma-stable with
scale a_Delta comparable, with fixed constants, to

    a_Delta=Delta^(1+1/sigma).                         (L5)

More explicitly, apart from the fixed constant in the exponent of J,
its characteristic exponent is

    |xi|^sigma Delta^(1+sigma) 2^(1+sigma)/(1+sigma).

The same marginal bound holds for every j>=2 and both colors. We do not
claim that the sequence R_j is independent; adjacent residuals share one
noise interval.

Using the stable tail bound and the layer-cake formula,

    E min(|R_j|,L)
       =int_0^L P(|R_j|>u) du
       <=C int_0^L min(1,(a_Delta/u)^sigma) du.        (L6)

The parameter range L1 has p<1/sigma, so L/a_Delta tends to infinity.
Evaluating the last integral gives

    E min(|R_j|,L) <=
       C a_Delta^sigma L^(1-sigma),       0<sigma<1;
       C a_Delta[1+log(L/a_Delta)],       sigma=1;
       C a_Delta,                        1<sigma<2.   (L7)

For sigma<=1 no finite full first moment of the stable residual is
asserted. The truncation in L6 is essential.

## 5. Total variance and the new range

Sum L3 over at most N later resets and charge the first two by O(r^2).
Substitution of L5--7 gives

    Q_Delta:=E sum_j |Delta V_j|^2 <=
       C[r^2+r^(2-sigma)],                         0<sigma<1;
       C[r^2+r(1+log(r/Delta))],                   sigma=1;
       C[r^2+r Delta^(1/sigma-1)],                 1<sigma<2. (L8)

The logarithmic display is used for small enough Delta that r/Delta>1,
which holds under L1 when sigma=1. A `log_+` can be used at all Delta.
Every term in L8 tends to zero under L1. Discrete Doob then gives

    E sup_t |M_t|^2<=4Q_Delta ->0.                   (L9)

The exact coupling and continuous-position identities in FLR therefore
hold with this improved error. In particular the discarded large-velocity
probability can be bounded by

    P(sup|V|>R)<=C R^(-sigma)+C Q_Delta/R^2.          (L10)

No second moment of the underlying stable reference is needed.

## 6. The ordinary-time tube proof is unchanged

FLR's position identities F6--7 and its stable maximal bound hold for
every 0<sigma<2. For each observation time, the bad probability in the
preceding and current intervals is at most `C Delta eta^(-sigma)`.
The integer-slope count, actual calendar-time phase, and deterministic
two-color tube separation remain exactly the same. Their errors are

    noise:       Delta^(1-b sigma),
    tube phases: C_R Delta^(b-2p),
    first interval: Delta,
    velocity:    C R^(-sigma)+C Q_Delta/R^2.          (L11)

All Delta-dependent terms vanish for every fixed R under L1. The same
ordered limits, Delta to zero first and R to infinity next, therefore
give zero common mass and zero quadratic overlap of the two physical-
time-retaining spatial occupations. The constant-reference density
argument uses exactly the same shrinking tube volume and is unchanged.

For 1<sigma<2 the open interval for p is nonempty precisely when

    1-1/sigma<1/(2 sigma),   equivalently sigma<3/2.

For example, at sigma=4/3 one may take p=19/60 and b=7/10. The leading
variance exponent, bad-noise exponent, and tube-phase exponent are all
1/15 (the first-two-reset term decays faster). This is an explicit
infinite-variation order beyond the original sigma<1 countertest.

## 7. Exact limitation

This is still a finite sequence of deterministic-time, mean-preserving
velocity operations superimposed on a constant stable reference. The
operations depend on the declared color through the offset lattice.
The resulting laws need not obey one color-blind reset kernel. No full
original-source bound, native height separation, original receiving
energy, or genuine contact-envelope identity has been verified for this
example. Nothing here invalidates VCR35-contact with all of its additional
native hypotheses.

The improved range only strengthens the warning that continuous position,
small total added velocity variance, and an exact same-clock strong
reference coupling do not themselves make spatial overlap stable. The
critical endpoint 3/2 is an endpoint of these bounds, not a claimed sharp
mathematical threshold.
