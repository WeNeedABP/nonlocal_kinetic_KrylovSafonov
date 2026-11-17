# The disjoint convex pair: an exact off-diagonal risk and its source

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **ODR26**, version 1.
Status: complete auxiliary ledger and source comparison; independent audit requested.
The signed native source premise remains OPEN.

This tests DCP's disjoint convex pair without changing the actual prior.
The resulting off-diagonal risk preserves the native faces. Its literal
source has the usual favorable refit square, plus an incoming gray-
posterior defect. The latter is paid on the existing periodic family
by the GLOBAL copy floor, rather than by swapping ordinary and source
priors. In the binary limit the source is exactly Brier's source. The
separated-level carré identity does not leave a free negative fresh
source term in this ledger.

## 1. Same actual law, two fields, and fixed base mass

Keep the NLA actual natural row Q, immutable I, same harmonic future
field U, true product source B, and seeded recent population nu_h.
All physical times are before the reward interval. The original birth
record is retained by default, with identities proved on its normalized
fibers and then integrated. ABF's absolute-clock mixture is also legal
if used with its explicit boundary conventions; no mixture is implicit
in the formulas below.

Fix DCP26's two smooth convex functions f_0,f_1 on [0,1]: f_0 decreases
from f_0(0)=1 to zero on [a,1], and f_1 increases from zero on [0,b] to
f_1(1)=1, where 0<a<b<1. They are linear near the respective endpoints.
Put

    F_i=f_i(U),       F_0 F_1=0,
    0<=F_0<=1−U,     0<=F_1<=U,
    s_lat=F_0+F_1<=1.                                    (ODR1)

Their finite Lipschitz constants give, for either immutable bit,

    |F_0−(1−I)|+|F_1−I|+(1−s_lat) <= C|U−I|.            (ODR2)

Observe the SAME periodic scalar output

    Y=(X_c+tau V_c+W_tau^copy) mod 2R Z^d,
    c=L−tau,                                             (ODR3)

on a fixed positive copy floor. This is the scalar output already
present in JCF/JMK; the companion copy velocity is not observed here.
Let P(y) be its density under the ORIGINAL unweighted nu_h prior and

    r_i(y)=E_nu_h[F_i | Y=y],
    R_cross=int P(y) r_0(y)r_1(y)dy.                      (ODR4)

In particular P is not replaced by the density weighted by F_0+F_1.
The expectation in every formula below is under that same base law,
with its independent copy. All predictor arguments are at Y unless
shown otherwise.

## 2. Coarse and integrated fine faces

Let p(y)=E[I|Y=y] and B_I=int P p(1−p). Conditional Jensen and ODR2
give the floor-independent estimate

    |R_cross−B_I| <= C E_nu_h|U−I|.                     (ODR5)

Indeed the two factors in the product lie in [0,1], and their
differences from 1−p and p are bounded by the corresponding conditional
absolute errors. Also 0<=R_cross<=1/4 because r_0+r_1<=1.

Thus the unchanged positive immutable coarse face transfers with the
same actual error. At the original product seed the required error
is the native terminal fidelity. At ABF's common later physical coarse
time it is its explicit O(delta/h) bound, which its schedule pays.
The integrated fine face has precisely the existing additional
C delta Z cost after averaging the horizon and logarithmic copy scale.
The original common theta_j(t,x) classifier, true tails and all seed
restrictions are unchanged.

## 3. Full physical and copy operators

For a smooth periodic function r, use the actual projected physical
operator, at the sender's state,

    L_Q^tau r(y)
       = tau b^g dot grad r(y)
         + int [r(y+tau w)−r(y)
                 −1_(|w|<=1) tau w dot grad r(y)]Q(w)nu(dw).
                                                               (ODR6)

Here b^g is the canonical natural drift, and Q includes the complete
receiving factor g(v+w)/g(v). It is not declared even. Write

    Gamma_Q(r,s)=int Q(w) Delta_w r Delta_w s nu(dw),
    Gamma_Q(F_i,r)=int Q(w)[F_i(t,x,v+w)−F_i(t,x,v)]
                                Delta_w r nu(dw),
    Delta_w r=r(y+tau w)−r(y).                          (ODR7)

The copy operator has its actual row A0 ell(w), the same shift tau w,
and its ordinary carré Gamma_cp. It is independent of the physical
latent state. All these are full-mark expressions.

At a fixed classical stage and positive floor every displayed product
is legitimate: small increments have two powers of w, the natural
small row and drift have the stated uniform bounds, and the complete
large receiving rate is bounded. The small compensated linear terms
in ODR6 are retained. One can first truncate marks, use the finite-jump
identities, and then pass to the full operator by these bounds.

Let A=partial_t+v dot grad_x+L_Q be the actual physical backward
operator. NLA gives A U=0. Define the nonnegative DCP drifts

    J_i=A F_i
       =int Q(w)[f_i(U')−f_i(U)−f_i'(U)(U'−U)]nu(dw)>=0.
                                                               (ODR8)

The exact product identity, using F_0 F_1=0, is

    C_level:=−Gamma_Q(F_0,F_1)
            =F_0 J_1+F_1 J_0>=0.                       (ODR9)

DCP proves its separated-support interpretation and its actual
ordinary/count-weighted budget. No fresh-receiver value of J_i or
C_level is assumed paid here.

## 4. Exact off-diagonal ledger

With the current r_0,r_1 held fixed in the envelope derivative, set

    H_cross=E_nu_h[
       (r_0−F_0)L_Q^tau r_1+(r_1−F_1)L_Q^tau r_0
       +Gamma_Q(r_0,r_1)
       −Gamma_Q(F_0,r_1)−Gamma_Q(F_1,r_0)
       −r_1 J_0−r_0 J_1],

    C_cross=−E_nu_h Gamma_cp(r_0,r_1),

    S_cross=h^(−1)[R_cross
          −E_(B,copy)(r_1 F_0+r_0 F_1−r_0 r_1)].        (ODR10)

Then the COMPLETE pre-reward characteristic identity is

    R_cross' = H_cross+C_cross+S_cross.                 (ODR11)

To verify it directly, introduce the two moment densities M_i=P r_i.
The homogeneous function Phi(P,M_0,M_1)=M_0 M_1/P has differential

    dPhi=r_1 dM_0+r_0 dM_1−r_0 r_1 dP.                (ODR12)

The physical reverse evolution paired with these three tests gives

    E[L_Q^tau(r_0 r_1)
        −F_0 L_Q^tau r_1−F_1 L_Q^tau r_0
        −Gamma_Q(F_0,r_1)−Gamma_Q(F_1,r_0)
        −r_1 J_0−r_0 J_1].                            (ODR13)

The transport of X and the explicit focal term tau V cancel exactly;
the remaining time/transport derivative of F_i is already in A F_i.
The product rule for L_Q turns ODR13 into H_cross.

For the independent copy, its linear terms cancel by
E[F_i−r_i | Y]=0; the remaining expression is C_cross. For the
renewal equation, ODR12 applied to the direction nu_h−B gives exactly
S_cross. This derives the ledger without differentiating an implicitly
new posterior or treating F_i mu as an unchanged physical law.

The copy is not assumed nonnegative in this form. With
s=r_0+r_1 and d=r_1−r_0, its exact expression is

    C_cross=(1/4)E[Gamma_cp(d,d)−Gamma_cp(s,s)].        (ODR14)

Both terms, including the favorable gray-deficit square, are retained.

## 5. The apparent separated-crossing gain cancels exactly

Put e_i=F_i−r_i. Expanding Gamma_Q(e_0,e_1) and using ODR9 rewrites
the same complete physical current as

    H_cross
       =−E[e_0 L_Q^tau r_1+e_1 L_Q^tau r_0]
          +E Gamma_Q(e_0,e_1)
          +E[e_1 J_0+e_0 J_1].                       (ODR15)

The occurrence of C_level from −Gamma_Q(F_0,F_1) is exactly canceled
by its companion F_0 J_1+F_1 J_0. It cannot be retained once more as
a free negative or positive source payment. The centered cross square
Gamma_Q(e_0,e_1) is signed; two residuals need not be oppositely
ordered merely because the underlying f_0,f_1 are.

Formula ODR10 displays the favorable posterior-weighted terms
−r_1 J_0−r_0 J_1 explicitly. Formula ODR15 is the equivalent centered
form. Neither formula supplies a new instantaneous receiving trace.
Any use of the former must retain its two mixed field/output currents.
The latter must not be called a nonnegative square.

As a sign check, in the exact immutable binary specialization
F_0=1−I,F_1=I, one has r_0=1−p,r_1=p,J_i=0 and Delta F_i=0.
The formulas become precisely

    H_cross=2E[(I−p)L_Q^tau p]−E Gamma_Q(p,p),
    C_cross=E Gamma_cp(p,p),                           (ODR16)

the ordinary immutable Brier current and copy square.

## 6. Literal source refit: the exact positive gray defect

Let P_B be the SOURCE output density and let r_(i,B) be the source's
own conditional expectations of the SAME F_i. Write

    R_(cross,B)=int P_B r_(0,B)r_(1,B),
    Delta_i=r_(i,B)−r_i,
    Delta_s=(r_(0,B)+r_(1,B))−(r_0+r_1),
    Delta_d=(r_(1,B)−r_(0,B))−(r_1−r_0).

All current predictors in S_cross are still evaluated under the
literal source; nothing is refitted in its definition. Elementary
algebra gives the exact identity

    S_cross=h^(−1)[R_cross−R_(cross,B)
                        +int P_B Delta_0 Delta_1]

       =h^(−1)[R_cross−R_(cross,B)
           −(1/4)int P_B Delta_d^2
           +(1/4)int P_B Delta_s^2].                  (ODR17)

The last term is nonnegative. Ordinary fidelity does NOT directly
bound it, because it includes the current posterior gray deficit
evaluated under the different SOURCE output prior.

Here is an explicit valid payment on the existing periodic family.
Let epsilon_nu=E_nu_h|U−I| and epsilon_B=E_B|U−I|, on the same
normalized birth fiber. The current output scalar density has JMK's
global floor and the copy kernel has its global upper bound:

    P(y)>=c tau^(b_*) <R>^(−4m),
    ||k_tau^per||_infinity<=C tau^(−a_exp d),
    b_*=4m+2−d,       a_exp=1+1/sigma.                  (ODR18)

The first follows also by tracing JMK's uncolored matrix floor.
It needs only the actual phase-box mass supplied by JHT's moments.
ODR2 and positivity then imply

    0<=1−s(y)
       <=C epsilon_nu tau^(−B0)<R>^(4m),
    B0=b_*+a_exp d=4m+2+d/sigma.                       (ODR19)

On the source itself,
int P_B[1−s_B]<=C epsilon_B. Since both deficits lie in [0,1],

    int P_B Delta_s^2
       <=C[epsilon_B
               +epsilon_nu tau^(−B0)<R>^(4m)].        (ODR20)

This uses a GLOBAL current posterior bound for the incoming prior.
There is no unproved Radon--Nikodym comparison between P_B and P.

The exact native integrated fidelities in JHT give, after the fixed
birth/horizon averaging,

    int (4h)^(−1) int P_B Delta_s^2
       <=C delta h^(−1) tau_min^(−B0)<R>^(4m).         (ODR21)

JSG's polynomial schedule pays this term. Its exponent is
1−b−(B0+4m)rho, which is strictly larger than 3/4 because the
corresponding sum is strictly smaller than JSG's Lsum. Its allowed
amplification exponent eta<1/2 therefore still leaves a positive
power. This payment uses neither fresh Gamma U nor |T U|.

After this error is paid, the remaining source in ODR17 is exactly
the usual risk-minus-source-risk and favorable refit square. In the
binary specialization Delta_s=0 and Delta_d=2(p_B−p), so ODR17 is
IDENTICAL to the original Brier source. Disjointness alone gives no
better sign for the surviving difference R_cross−R_(cross,B).

## 7. An explicit weighted-risk alternative has the same limitation

One may instead define, as a functional of the SAME original law,

    R_w=int P [r_0 r_1/(r_0+r_1)],
    p_w=r_1/(r_0+r_1),                                (ODR22)

with zero loss where the denominator is zero. Equivalently this is
the minimized original expectation of
F_0 p^2+F_1(1−p)^2. Its weights are explicit in that loss; they are
not a claim that a reweighted population follows the original row.
At positive regularization or wherever the weighted density is
positive, its exact source is

    S_w=h^(−1)[R_w−R_(w,B)
          −int P_B s_B (p_(w,B)−p_w)^2].              (ODR23)

This removes the gray refit defect algebraically, but still leaves
the SAME unsigned risk-minus-source-risk. Also
0<=R_w−R_cross<=E(1−s_lat)/4, so it has the same native faces.

Its physical current must retain the full product-rule expression

    −E[F_0 L_Q^tau(p_w^2)+F_1 L_Q^tau((1−p_w)^2)
         +Gamma_Q(F_0,p_w^2)+Gamma_Q(F_1,(1−p_w)^2)
         +p_w^2 J_0+(1−p_w)^2 J_1].                  (ODR24)

In particular the mixed terms are not removed by the favorable
J_i terms. No quantitative weighted-density floor or complete
current-transfer theorem for ODR22 is asserted here. It is recorded
to distinguish an explicit alternative risk from a hidden change of
prior. In its binary specialization it too is exactly Brier.

## 8. Exact scope and dependencies

The positive results are the same-prior off-diagonal ledger, native
face comparison, exact source refit, and the paid incoming gray error
on the already justified periodic family. They do not prove the
remaining signed source inequality, and no term in DCP's separated
crossing identity can be spent twice to obtain such an inequality.

Exact dependencies:

- DCP26 v1, `challenge_disjoint_convex_pair_and_exact_crossing_ledger.md`,
  **69f30d2c08fef67dfab53908c2638bd91c4e1ecb**; the pair, convex chain,
  complete actual count budget and literal source limitation.
- NLA v2, **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**;
  JHT26 v3, **b4a40dd97005b23590600a9ddf57e6cc967cb49b**;
  JMK26 v1, **f3a922b215c404ab35fd4a441ea00b07f0941200**;
  JSG26 v1, **fec603e4fc0bc3c7fea53ef6d10cea0a79d1ff47**.
- OPJ26 v1, **36e00215160bb55da97a55693c30b985670bebc5**;
  ABF26 v1, **f1ebb725e9d97e2bc9a9c39c4abd7c22ba4d00ad**.

The parent suggested testing an off-diagonal risk after Challenge's
pair. Challenge owns DCP's local/count identities; the same-prior
conditional risk, full ledger and source comparison were derived here.
All signs can be checked against the exact binary specialization ODR16.
