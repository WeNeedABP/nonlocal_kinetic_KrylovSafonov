# The ordinary remote-reward pressure separation has a small joint current

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **RJC27**, version 1.
Status: complete auxiliary proof; separate audit requested.

The exact Holder target and native two-color communication remain open.
This result tests the complete current of the same actual one-color
family used in OAF26/ORD26. Its weighted residual moment can be much larger
than risk plus damping, while its joint pressure/score current is smaller
than risk. The latter assertion is proved on the explicit narrower
Student-profile range below; no conclusion for the remaining ORD range
is inferred from this calculation.

## 1. Fixed law, profile, and exact assertion

Keep the actual full q=1 natural law of OAF26 v2, blob
`276cefb0132555929a2162d4cd1ed17e960a2e15`:

    d=1, 3/2<sigma<2, P=1+2sigma,
    g(v)=c_g<v>^(-1-sigma), eta=g^2/int g^2,
    X'=V,

with compact initial position and independent eta initial velocity.
All natural drift and all receiving marks remain. Observe this SAME
law at time one by `Y=X_1+epsilon_0 Z`, where epsilon_0 is fixed positive
and small enough for MAL's buffered covariance floor. Choose a fixed
Student density

    k(z)=C_epsilon0 (1+|z/epsilon_0|^2)^(-beta/2)

with

    1<beta<P-3=2sigma-2.                            (RJC1)

This interval is nonempty for sigma>3/2, and it is contained in ORD's
allowed interval `1<beta<P-2`.

Use OAF's smooth cutoff Phi, supported in (1.5,2.5), and either reward

    H_D=Phi(X_2/D),

or

    H_D=10 int_2^(2.1) Phi(X_s/D)ds.

Both take values in [0,1]. The live harmonic field at time one is
`U_D=E[H_D|F_1]`, which is the actual Markov continuation field. Set

    m(y)=E k(y-X_1), mu(y)=E[V_1|Y=y], A=V_1-mu(Y),
    Sigma(y)=E[A^2|Y=y], u_D(y)=E[U_D|Y=y],
    b_D(y)=E[U_D A|Y=y]/Sigma(y),
    F_D=u_D+b_D A, e_D=U_D-F_D,
    R_D=E e_D^2,
    T_D=2 int m(y) E[e_D A^2|Y=y] partial_y b_D(y)dy.

Put `delta=P-beta-3>0`. Then

    2 int m(y) |E[e_D A^2|Y=y] partial_y b_D(y)|dy
                    <= C D^(-P-delta).             (RJC2)

Consequently, using OAF's lower risk bound,

    |T_D|/R_D <= C D^(-delta) ->0.                  (RJC3)

Meanwhile ORD gives, for this SAME profile and family,

    M_D/(R_D+J_D) >= c D^2 ->infinity,

where `M_D=E[e_D^2 A^2]` and
`J_D=E[b_D(Y)^2 Gamma_Q(V)(V_1)]`. Thus the unsigned Cauchy remainder
is not an accurate test of the current in this actual family.

Constants may depend on the fixed row, profile, width, compact start,
sigma, and payoff cutoff, but never on D. No uniform zero-noise estimate
is asserted.

## 2. Reward-weighted actual excursion moments

Let `T_*=2.1` and `S_t=1+sup_(0<=r<=t)|V_r|`. NML v2 gives

    P(S_T*>L)<=C L^(-P), L>=2.

Because the initial position is in a fixed compact set, positive reward
requires `S_T*>=c D` for all sufficiently large D. Indeed
`|X_s-X_0|<=T_* sup_(r<=T_*)|V_r|`, whereas every point in Phi's support
has position at least 1.5D. The time-averaged reward has the same
implication if it is positive.

For every fixed `0<=p<P`, tail integration therefore gives

    E[H_D S_T*^p] <= C_p D^(p-P).                  (RJC4)

For p=0 this is the tail bound itself. For p>0 use

    E[S^p 1_(S>=L)]
       = L^p P(S>=L)+int_L^infinity p r^(p-1)P(S>r)dr.

Since S_1 is F_1-measurable and U_D is the actual conditional reward,

    E[U_D S_1^p]
       =E[H_D S_1^p]
       <=E[H_D S_T*^p]
       <=C_p D^(p-P).                             (RJC5)

This uses the actual future reward and the same complete path. It does
not condition the ordinary prior on a rare future event or replace the
incoming velocity law.

## 3. Uniform conditional third moments at the fixed profile

For this fixed Student profile,

    k(y-x)<=C <x>^beta k(y),
    m(y)>=c k(y),                                 (RJC6)

where the second bound follows from a fixed compact-mass ball of X_1
and bounded-shift comparison. Both hold at every y. Also
`<X_1><=C S_1` and `<V_1><=C S_1`.

Because beta+3<P, NML's finite moment theorem gives

    sup_y E[<V_1>^3|Y=y]
       <=C E[<V_1>^3 <X_1>^beta]
       <=C E S_1^(beta+3)<infinity.                (RJC7)

Thus mu, Sigma, and `E[|A|^3|Y=y]` are uniformly bounded. MAL's
fixed-width, positive-age theorem supplies `Sigma(y)>=kappa>0` at every
output. Every displayed affine coefficient is therefore legal.

The same calculation with the NONNEGATIVE U_D retained yields, for
`ell>=0` and `beta+ell<P`,

    E[U_D <V_1>^ell|Y=y]
       <=C E[U_D <V_1>^ell <X_1>^beta]
       <=C D^(beta+ell-P),                         (RJC8)

uniformly over every y, by RJC5. The placement of U_D inside the
weighted expectation is essential.

## 4. The derivative keeps a reward factor

Write `E_y` for the actual posterior expectation and

    s_y=partial_y log k(y-X_1)
                   -E_y partial_y log k(y-X_1).

The centered Student score obeys `|s_y|<=C_epsilon0`. Differentiation
under the fixed positive-width kernel gives the exact zero-ridge
regression identity from ARS26,

    partial_y b_D=Sigma^(-1) E_y[e_D A s_y].        (RJC9)

For completeness, differentiate `Sigma b_D=E_y[(U_D-u_D)A]`;
derivatives of centered means cancel, leaving RJC9. This uses derivatives
only of the observation kernel, never of the physical row or of U_D.

Since U_D>=0, the covariance formula and RJC7 give

    |b_D| <= C E_y[U_D <V_1>].                     (RJC10)

Expanding `e_D=U_D-u_D-b_D A` in RJC9 gives

    |partial_y b_D|
      <= C{E_y[U_D |A|]+u_D E_y|A|+|b_D| E_y A^2}
      <= C E_y[U_D <V_1>].                        (RJC11)

All constants here are fixed-width constants. RJC8 with ell=1 then
proves the uniform derivative estimate

    sup_y |partial_y b_D(y)|
                   <=C D^(beta+1-P).               (RJC12)

Bounding this derivative only by a generic square root of risk would
lose the extra small factor carried by the actual rare reward.

## 5. Integrated centered pressure and the joint contraction

The exact pressure expansion is

    E_y[e_D A^2]
       = E_y[U_D A^2]-u_D Sigma-b_D E_y A^3.

RJC7, RJC10, and the uniform bound on mu imply

    |E_y[e_D A^2]| <=C E_y[U_D <V_1>^2].           (RJC13)

Integrating over the SAME output density and applying RJC5 at p=2 gives

    int m(y)|E_y[e_D A^2]|dy
                   <=C E[U_D <V_1>^2]
                   <=C D^(2-P).                   (RJC14)

Combine RJC12 and RJC14, retaining the actual factors in their joint
contraction:

    2 int m |E_y[e_D A^2] partial_y b_D|
       <=C D^(beta+1-P) D^(2-P)
       = C D^(beta+3-2P)
       = C D^(-P-delta).

This proves RJC2. OAF's deterministic finite-block nonaffinity and
actual joint minorant give `R_D>=cD^(-P)`, so RJC3 follows.
The displayed absolute integral is finite; no cancellation of an
undefined signed integral is used. The two exact projection
subtractions in RJC13 are both retained and bounded.

## 6. Meaning and remaining obligation

ORD's countercalibration remains valid. What fails is the inference
from its large weighted residual moment to a large physical current.
For the explicit nonempty profile range RJC1, the current is actually
`o(R_D)`, even before exploiting its sign or retained damping.

This is a live-field statement for the ordinary one-color family.
Its immutable bit is I=0, whose own affine current is identically zero.
It supplies no nondegenerate two-color coarse observation and no general
current estimate under native birth chronology. In particular it does
not close ZAF's immutable-current gate.

The estimate uses a fixed positive observation width. Its constants are
not uniform as epsilon_0 tends to zero. The narrower requirement
beta<P-3 supplies a uniform conditional third moment; if beta>=P-3,
this proof has an unpaid weighted-moment step, not a refutation of RJC3.

The next useful comparison is a genuinely two-color chronological law,
or a general same-law estimate retaining BOTH reward-dependent factors
in RJC9 and the centered pressure. Separate payment of M_D cannot
substitute for that joint analysis.

## Frozen dependencies and provenance

- OAF26 v2, `276cefb0132555929a2162d4cd1ed17e960a2e15`: complete actual ordinary family, fixed-gap spatial reward, and risk lower bound.
- ORD26 v1, `3e06d21687b49c4e3a911c4e287428366727c9b3`: comparison with M_D and J_D. A separate written audit was supplied this window in `../audits/audit_pressure_ordinary_damping_refinement.md`.
- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`: full product-born actual path tail and strict moment range.
- MAL26 v2, `339fb2fb8f461747a991a78c011f0af2b1660066`: every-output fixed-width covariance floor.
- ARS26 v2, `1d6a1b228045c2575974a15936762c43e79e1c7d`: exact residual-score identity, reconstructed in Section 4.

All listed complete sources were read. The new calculation is the
reward-weighted path estimate, its conditional score use, and the joint
current bound RJC2--3. This is an auxiliary theorem, not a solution to
the repository's exact Holder problem.
