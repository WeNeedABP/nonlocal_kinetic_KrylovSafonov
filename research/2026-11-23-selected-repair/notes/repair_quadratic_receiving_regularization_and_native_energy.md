# Native energy leaves a bounded quadratic receiving relaxation

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **QRR37**.
Status: proved exact receiving-square allocation and a relative all-mark
lower bound with a constant independent of the envelope parameter k.
The uniform small-mark factor and complete current estimate remain open.

Version 2 corrects the coefficient of D^2 in R1 from c/k to 1/k,
as identified in the root's full independent audit. The exact original
version c923c698fbefd64fefff4700846ca58af9be53ed is preserved at
`../versions/repair_quadratic_receiving_regularization_c923c698.md`.
R10 is unchanged: c k/(1+k/2)=(k+1)/(1+k/2)<=2. More generally
(k+1)/(1+(1-eta_0)k)<=1/(1-eta_0), so the stated constant remains valid.

## 1. Same objective and actual law

Read QSE37, `potential_quadratic_source_envelope_relative_gap_and_current.md`,
exact `ffc8eb9089f566b50757e9585d72eb0c371b3139`, and QSL37,
`repair_quadratic_source_envelope_actual_law.md`, exact
`6a6785bc7c7751d3f270abc2f932e53d56fc5a68`. QSL constructs THIS new
objective's actual raw law with the original VSL source constraints.
VSL's exact source is `2e9f66627ea66e4c359768e9340fdaa44491b746`,
audited at `a82520906316c53dc24b79808e63cf842ae925ea`.

The native full square ledger is VSL Section 4: for the original
fields `v_i=u_i^alpha`, the actual q-energy

    Gamma_q(v_i)=int q(z,w)|v_i(z+Lw)-v_i(z)|^2 nu(dw)

has a pooled history bound of order the actual entrance square
defect plus `M int(alpha C_cap/H+eta)dt`. It includes every receiving
mark. This bound depends only on the native source inequalities,
so it holds on QSL's new law. PTO37 version 2, exact
`9d9658fc62b7ef59c2feadd6a1236d3d38b14f60`, with independent audits
`9592cbb995974f089380f3d2b8ca25f240a9e77d` and
`de7cc332e05bdbdac8e7b266088a6aa610947289`, separately gives the
pooled absolute native source/action ledger with its honest entrance
defect. Neither ledger is evaluated under a refitted posterior.

Use one slot, one actual source and its fixed old Gaussian decisions.
Write `m=2/p`, `0<p<=1/4`, k>0, c=(k+1)/k, and

    r=v-s, pi_s=2kr=2s^(m-1)B,
    C=s^m B=k s r, J=K(R^p), B=K(R^(p-1)),
    g_0=(1-p)J+pC-s^2,
    D=pi_s/2-s=kr-s,
    g=c g_0+(1/k)D^2=Psi-v^2>=0.                     (R1)

These are the original source quantities. A prime means the TRUE
physical receiver z+Lw on the same field and with the same old
output decisions. No new receiver population or source history is
introduced.

## 2. Exact native-energy allocation

QSE's complete oriented physical term is

    P_Q/c=(1-p)(J'-J)+pB' s'^m-pC-pi_s(s'-s)
                                                +k(r'-r)^2.

Since `r'-r=Delta v-(s'-s)`, this is exactly

    P_Q/c=(1-p)(J'-J)+pB' s'^m-pC-pi_s(s'-s)
                                         +k[(s'-s)-Delta v]^2. (R2)

Fix 0<eta_0<1 and put K_0=(1-eta_0)k. The elementary square
inequality gives

    k(x-d)^2>=K_0 x^2-k(1/eta_0-1)d^2.                (R3)

Apply it to x=s'-s, d=Delta v. Define a receiver relaxation with
the ORIGINAL old source and original receiving Gaussian value:

    R_(K_0)(z,w)=min_(x>=0){(1-p)(J'-J)+pB' x^m-pC
                              -pi_s(x-s)+K_0(x-s)^2}. (R4)

Then the complete current has the pointwise lower bound

    P_Q>=c R_(K_0)-c k(1/eta_0-1)|Delta v|^2.          (R5)

This preserves the exact receiving surplus before taking a legal
lower relaxation. In particular it does not assume that the actual
s' minimizes R4, and it does not impose native source feasibility on
an auxiliary x. Dropping x's actual upper cap only lowers R4.

For a remaining physical row `0<=q_rem<=q_actual`, the final debit
in R5 integrates against the ORIGINAL native energy Gamma_q(v).
It is therefore paid by the actual VSL square ledger with coefficient
`c k(1/eta_0-1)`. No inverse covariance, negative feature power,
raw dual price or factor depending on p appears in this debit.
The same statement holds after summing the two native slots.

## 3. The relaxed receiver cannot grow without bound

For B'>0 the scalar objective in R4 is strictly convex. Its unique
nonnegative minimizer x_* satisfies

    2B' x_*^(m-1)-pi_s+2K_0(x_*-s)=0                 (R6)

whenever positive, with the usual one-sided inequality at zero.
Since the first term is nonnegative,

    0<=x_*<=s+pi_s/(2K_0)=s+r/(1-eta_0)
                                  <=v/(1-eta_0).      (R7)

Thus eta_0=1/2 gives x_*<=s+2r<=2v. This is an EXACT consequence
of the retained native receiving square, not an imposed receiver
cutoff. At v=0, s=r=pi_s=0 and x_*=0. At the zero mark B'=B,
x_*=s and R_(K_0)=0.

R7 is useful even if the old Gaussian conditional is rare: it bounds
the receiving source chosen by this relaxation in terms of the
original native source v, uniformly in p and in B'. It does not
bound the actual raw shadow lambda or replace the true receiver
in an identity.

## 4. A relative lower bound with no growing k constant

For every x>=0, scalar Young and its Gaussian average give

    (1-p)J'+pB'x^m>=x^2.                              (R8)

Substitute R8 into R4 and use R1. Writing y=x-s, the resulting
quadratic is

    -g_0-2D y+(1+K_0)y^2.

Its unconstrained minimum proves

    R_(K_0)>=-g_0-D^2/(1+K_0).                        (R9)

With eta_0=1/2, the source identity R1 gives

    c R_(k/2)>=-2g,
    P_Q>=-2g-(k+1)|Delta v|^2.                        (R10)

The coefficient 2 is independent of k and p. This improves QSE's
standalone `-(k+1)g` all-mark bound after paying a declared native
energy term. It is valid at every source and every true mark,
including inactive caps and arbitrarily small original features.
More generally the gap coefficient is at most 1/(1-eta_0).

For any mark region A of finite stable mass, R10 yields the honest
relative estimate on the remaining row

    int_A q_rem P_Q dmu dnu
       >=-2b nu(A) int g dmu-(k+1)int Gamma_q(v)dmu.   (R11)

The source gap integrates exactly to Q_k-int v^2, so there is no
unobserved positive baseline in this bound. The native energy debit
may be restricted to A, or bounded by its full actual ledger.

## 5. Allocation and remaining small-mark problem

If part of the positive constant physical background is used for
BRH's actual Fisher reserve, apply R5 only to the remaining row.
The same portion of the receiving square is not then used again in
the BRH allocation. The BRH floor, its literal deterministic copy,
the native material term and the original baseline variation keep
their exact QSE meanings. The known native energy bound may cover
all declared occurrences of that energy with the sum of their
coefficients; it is not an additional current reserve.

R4 is a genuinely stronger receiving relaxation than the unregularized
S of QSE. It retains a quadratic penalty and has the bounded source
trial R7. However R9-R10 alone have NO small-mark factor. They cannot
be integrated through the infinite stable mass at zero. A uniform
bound for the negative part of R4 with its appropriate quadratic or
smaller mark factor, while retaining the paired incoming Gaussian
term, remains to be proved. No complete current or regularity theorem
is claimed here.

