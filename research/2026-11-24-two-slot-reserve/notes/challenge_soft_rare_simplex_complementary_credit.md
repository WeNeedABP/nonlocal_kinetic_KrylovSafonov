# A soft rare slot still receives complementary simplex credit

Date: 24 November 2026 UTC. Author: `/root/reserve_challenge`.
Identifier: **SRC38**.
Status: written static calibration, awaiting independent review. It supports
the exact-simplex repair in one explicit family; it is not a general reserve
or a native-history theorem.

## 1. Family, complete current and asserted bound

Use the same QSE quadratic envelope as GSO38/SCR38. Fix a phase vector
`a=(a_1,a_2)` with both entries nonzero, covariance `Gamma=p I`, physical
direction `L=e_1`, and `nu_sigma(dh)=|h|^(-1-sigma)dh`. Let

    mu=epsilon delta_0+(1-epsilon)delta_a,
    epsilon=1/k, 2<=k<=c_0/p,
    v(0)=(A,1-A), v(a)=(0,1), 0<A<=A_0.                         (1)

Here A_0 is a sufficiently small constant depending only on a, and c_0
may be fixed small, for example `c_0=1/4`. Extend the native features as
smooth functions of the transverse coordinate alone, with
`v_0+v_1=1` globally. Thus they are bounded, form an exact simplex, and
are constant on every true physical receiving line. Their full native
physical energy is EXACTLY zero, including every tail.

For every even physical row `lambda<=q(z,h)<=Lambda`, the full completed
QSE current satisfies, as p tends to zero,

    P_Q >= c_1 k A^2-C_1 A^2 I_sigma(p)-C_2 exp(-c_2/p),            (2)

provided `A>=p^r` for any fixed finite r, and p is sufficiently small
depending on r. Constants can depend on `a,sigma,lambda,Lambda,c_0`,
but not on p,k,A in that range. As in MRS37/GSO38,

    I_sigma(p)=1              for 0<sigma<1,
                 log(e/p)     for sigma=1,
                 p^(1-sigma)  for 1<sigma<2.                        (3)

The literal Fisher satisfies

    V_Q <= C A^2/p+C exp(-c/p).                                    (4)

In particular, if `k=p^(-a_exp)` with
`max(0,sigma-1)<a_exp<1`, the full current in this soft family pays a
constant times `k A^2`, which eventually dominates the proposed enhanced
reserve of order `k^(sigma/2)A^2`. This family cannot reproduce GSO38's
gray obstruction after the gray slot is completed by a true complement.

No claim is made for all simplex priors or general actual-law histories.

## 2. The rare first slot

The first slot has only one active source and is exactly homogeneous in
A. Let

    A_p=int [epsilon K_0+(1-epsilon)K_a]^(1-p)(epsilon K_0)^p.

Its source optimum is `s_0(0)=A/(1+A_p)`, with zero source at a.
All of its Euler values, physical completed current and Fisher are A^2
times those in the unit-amplitude rare/gray calculation of MRS37, exact
blob `63f163affbac696f8a199e5fdafab0bc5359dc3a`, reconstructed in GSO38.
Consequently

    |P_(first slot)|<=C A^2 I_sigma(p),
    V_(first slot)<=C A^2/p.                                       (5)

The current estimate includes both signs and every physical mark. It
does not require or introduce a cutoff tail.

## 3. The complementary source optimum stays near v/c

Write `b_r=1-A`, `b_c=1`, and let `s_r,s_c` be the second-slot optimal
source amplitudes. The pointwise Jensen lower bound gives

    N_p(s)>=epsilon s_r^2+(1-epsilon)s_c^2.

The lower quadratic objective is minimized exactly at `s_j=b_j/c`.
Test the true objective with this vector. When A_0 is sufficiently small,
Gaussian separation yields the uniform estimate

    0<=N_p(b/c)-int(b/c)^2 dmu<=C exp(-c/p).                         (6)

Here is a direct proof of the uniformity. On a fixed ball of radius
`|a|/8` around either source, the likelihood ratio of the other source
Gaussian is bounded by a polynomial in k times
`exp[-3|a|^2/(8p)]`. The ratio of the two positive source powers is at
most `exp[C A_0/p]`. Choose A_0 so that this latter exponent is less
than half the Gaussian margin. Conditional power means then differ from
the own-source value by `C exp(-c/p)` on those balls. Their Gaussian
complements have probability `C exp(-c/p)`, while all power means are
bounded by one. Summing the two prior components proves (6). Since
`k<=c_0/p`, polynomial k factors are absorbed by a smaller positive c.

Let `Z_comp=Q_comp-int b^2 dmu`. The variational bounds imply

    0<=Z_comp<=C exp(-c/p),
    int|s-b/c|^2dmu<=C exp(-c/p)/(k+1).                             (7)

The latter follows by completing the lower pointwise quadratic, whose
excess is `(k+1)|s-b/c|^2`, with the outer factor c retained. Because
the rare mass is exactly 1/k, both individual source errors remain
exponentially small:

    s_r=(1-A)/c+O(exp(-c/p)),
    s_c=1/c+O(exp(-c/p)).                                           (8)

The exact nonnegative pointwise QSE gap `g=Psi-b^2` integrates to
Z_comp. Thus its source values obey

    g_c<=C exp(-c/p),  g_r<=C k exp(-c/p).                           (9)

Polynomial prefactors are again harmless after reducing c.

This step is a source reoptimization. It is NOT legitimate to replace
it by the frozen-B receiver derivative `ds/dv~pk`. That derivative would
miss the simultaneous change of B when the source decision changes.

## 4. A fixed receiving annulus observes the rare complementary value

Choose a fixed physical interval I of nonzero stable mass such that

    a_1 h <= -|a|^2 for h in I.                                    (10)

One can choose I bounded and bounded away from zero. A Gaussian output
centered at the common-sheet receiver `a+hL`, h in I, lies on the rare
side of the posterior decision hyperplane with a fixed positive margin.
On a ball of radius `|a|/8` about that center, the common-to-rare base
likelihood ratio is `<=C k exp(-c/p)`. By (8) and the same small-A_0
choice used in Section 3, the complementary source power ratio cannot
overcome that margin.

Consequently the exact old-output backprojection satisfies, uniformly
on I,

    B_comp(a+hL)>=(1-e_p) s_r^(2-m),
    0<=e_p<=C exp(-c/p).                                           (11)

This is a lower bound from an actual Gaussian event of probability
`1-O(exp(-c/p))`. It does not discard tails in a current identity.

At the true receiver the native complementary value remains one. Its
canonical source x solves

    x+(B_comp(a+hL)/k)x^(m-1)=1.                                   (12)

Let `x_0=(1-A/2)/c`. The lower bound (11), equation (8), and
`(1+t)^(m-1)>=1+(m-1)t` give, initially ignoring exponentially small
errors,

    x_0+(s_r^(2-m)/k)x_0^(m-1)
      >=1 + A(m-k-3)/(2(k+1)).                                    (13)

For clarity, substitute the exact comparison value `s_r=(1-A)/c`:
`x_0/s_r=(1-A/2)/(1-A)`; the displayed excess is obtained by expanding
the linear Bernoulli lower bound. The source perturbations and e_p change
this estimate only by exponential errors times powers of p and k.
Since `m=2/p`, `k<=c_0/p`, and `A>=p^r`, the positive excess in (13)
dominates those errors. Strict monotonicity in (12) proves

    x<= (1-A/2)/c.                                                 (14)

Use now the exact QSE gap identity, with receiver native value one:

    g_receiver>=D_receiver^2/k,
    D_receiver=k(1-x)-x=(k+1)(1/c-x).

Equation (14) yields the literal receiving credit

    g_receiver>=k A^2/4                                           (15)

on the entire fixed annulus I. This remains valid when kA is small;
the constant-state source offset `1/c`, rather than one, is essential.

## 5. Completing the full stable complementary current

Native features are constant along every physical line. Hence, for the
complementary slot at each source j,

    P_comp(j,h)=g_j(h)-g_j(0).

The gap is nonnegative at EVERY receiver. Equations (9) and (15) show
a positive annular contribution `>=c lambda k A^2-O(exp(-c/p))` from
the common source. The rest of the full stable current cannot be bounded
by integrating a constant old-gap error through zero; retain the mark
factor as follows.

The physical logarithmic derivatives of each two-atom Gaussian ratio
are bounded by `C/p` and `C/p^2`, independent of the source amplitudes.
The canonical implicit equation, with fixed native value on a source
line, then bounds the local second derivative of Psi by `Ck/p` (a
larger fixed polynomial bound would also suffice). Therefore the
negative paired coefficient is bounded by

    min(Ck h^2/p, 2g_j(0)).                                        (16)

Its full stable integral is at most

    C (k/p)^beta g_j(0)^(1-beta), beta=sigma/2.                       (17)

Multiply by the source weights and apply (9). Since k is polynomial
in 1/p, this is `C exp(-c/p)`. This bound covers all remaining marks,
including the singular origin and both infinite tails. Combining it
with the annular credit gives

    P_comp>=c k A^2-C exp(-c/p),                                   (18)

uniformly over all increment-even rows in the fixed ellipticity class.
Combining (18) with (5) proves (2).

## 6. Fisher and interpretation

For the complementary slot the source-output scores agree up to an
exponential error on the two own-source Gaussian balls from Section 3.
On the complementary event the score is bounded by `C/p` and the event
probability is exponentially small. This proves
`V_comp<=C exp(-c/p)` after absorbing polynomial factors, and hence (4).

For `k=p^(-a_exp)`, `a_exp>max(0,sigma-1)`, equations (2)-(3) imply
`I_sigma(p)=o(k)`. Also `k^(sigma/2)=o(k)` because sigma<2. Thus the
soft rare configuration pays a larger positive order than its proposed
enhanced Fisher requirement. The earlier gray obstruction is repaired
in this family by the actual complementary source; no cancellation of
independent reference masses or invented source law is involved.

The unresolved task is a uniform version for arbitrary finite-simplex
native fields and actual histories, including multiple interacting
source phases, rough original source constraints and literal covariance
copy. This explicit calibration does not supply that theorem.

