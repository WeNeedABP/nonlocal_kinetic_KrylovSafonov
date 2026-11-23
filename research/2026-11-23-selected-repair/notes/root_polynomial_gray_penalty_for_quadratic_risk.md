# A polynomial gray penalty with an exact full cap-contrast reserve

Date: 23 November 2026. Author: `/root`.
Identifier: **PQP37**.
Status: **proved auxiliary reformulation; independent audit requested**.
The order-one weighted-kernel current of QRC37 remains unbounded below.
This note does not claim a new overlap or target regularity theorem.

## 1. Same actual caps and a fixed reference height

Read QRC37, `repair_quadratic_risk_complete_weighted_current.md`, exact
`6087ed009d4a9b09f7e37628c709143ababd3f6b`, and its root audit; ACP37,
`b05326efae305434232da62cc60ed8a8ceca355e`; and PGC35,
`d51f6af0382a6a33828fdc439d07c9addbe04fd8`, with its matched source ledger.
The actual law has the full even row q in [a,b], and the global classical
caps satisfy

    0<=f_i<=H, max(f_0,f_1)=H,
    A_q f_i+delta J_i<=C(t)+eta.

Use the common buffer on a fixed horizon S,

    u(t)=int_t^S [C(s)+2eta]ds, u_0=u(0),
    h_i=f_i+u, A_q h_i+delta J_i<=-eta.                (P1)

Here C is nonnegative, u_0 is structurally bounded independently of H
and of the native classical stage, and 0<=u(t)<=u_0. Fix the reference
height **A=H+u_0**, which is constant in calendar time. Define

    a_i=1-h_i/A, g_i=a_i^2,
    D=min(f_0,f_1), xi=(H+f_1-f_0)/(2H).              (P2)

Every a_i lies in [0,1]. In particular the inactive cap has
`a_i=(u_0-u)/A>=0`; it is not extended to a negative affine feature.
This avoids changing the favorable source sign at that cap.

The new deterministic baseline is

    c_*=1+(u_0/A)^2,
    E_poly(t)=c_*-int(g_0+g_1)dmu_t.                 (P3)

It is constant in time. Replacing c_* by the current maximum of g_0+g_1
would introduce an additional baseline derivative and would be a different
calculation. That replacement is not made here.

## 2. Exact gray size and endpoint comparisons

At a source one cap equals H and the other equals D. Consequently

    g_0+g_1=[(A-u-D)^2+(u_0-u)^2]/A^2.

The pointwise deficit is exactly

    e_poly=c_*-g_0-g_1
      =[2A(D+u)-(D+u)^2+2u_0 u-u^2]/A^2.             (P4)

Since 0<=D+u<=A and 0<=u<=u_0, it follows that

    (D+u)/A <= e_poly <=4(D+u)/A.                    (P5)

The left inequality uses
`2Ay-y^2>=Ay` for 0<=y<=A and `2u_0u-u^2>=0`.
The right inequality discards the negative squares and uses u_0<=A.
Thus E_poly is nonnegative. For H>=u_0, its actual mean is O(1/H)
under the PGC height ledger, including the genuine future-buffer cost.
There is no H-sized wrong-cohort initial term.

For comparison, the shifted exponential deficit at any fixed B>0 is

    e_exp=1+exp(-B)
        -exp(-Bu/H)[exp(-BD/H)+exp(-B)].              (P6)

When H>=u_0, elementary bounds on `1-exp(-z)` over 0<=z<=2B imply

    c_B (D+u)/H <= e_exp <= C_B (D+u)/H.              (P7)

For example split P6 as
`(1+exp(-B))(1-exp(-Bu/H))
 +exp(-Bu/H)(1-exp(-BD/H))` and use
`1-exp(-z)>=exp(-B) z` on 0<=z<=B.
Combining P5--P7 proves two-sided comparability of the two gray penalties
with constants depending only on fixed B, not on H, R or the classical stage.

QRC's comparison between the exponential Jensen gap and the quadratic
posterior risk therefore transfers the native coarse/fine interfaces to
`B_k-R E_poly`, after a structural rescaling of R. This is a transfer of
the established native interfaces; no all-prior overlap claim is added.

## 3. Exact favorable source completion and full quadratic energy

At every source, P1 and P2 give

    A_q a_i=-(A_q h_i)/A >=(eta+delta J_i)/A.

The exact square chain rule, over every physical mark, is

    A_q g_i=2a_i A_q a_i+Gamma_q(a_i)
       >= (2a_i/A)(eta+delta J_i)+Gamma_q(f_i)/A^2.   (P8)

All first source coefficients are nonnegative because a_i>=0.
Taking actual expectations gives the complete penalty derivative

    d[-R E_poly]/dt
       >= (2R/A)int sum_i a_i(eta+delta J_i)dmu
          +(R/A^2)int [Gamma_q(f_0)+Gamma_q(f_1)]dmu. (P9)

There is no negative R C/H forcing debit: the actual common future
buffer was included before differentiation, and c_* is constant.
Its value has already been charged in P4--P5.

For every receiving mark,

    (Delta f_0)^2+(Delta f_1)^2
         >=[(Delta f_1)-(Delta f_0)]^2/2
         =2H^2(Delta xi)^2.

Hence P9 supplies the full energy

    c_H R int Gamma_q(xi)dmu,
    c_H=2H^2/(H+u_0)^2 >=1/2 for H>=u_0.            (P10)

This comparison is pointwise in the receiving mark, not an inference
from a small paired second difference. There is no exponential-band
constant in P10 and no logarithmic decision ratio is used.

## 4. Complete quadratic-risk consequence

Use the exact same weighted observation kernel, actual output decision
r, and full-copy notation as QRC37:

    B_k=int mu(dz)int k(y-z)[xi(z)-r(y)]^2dy,
    G_(q,N)=K partial_t w+L_q(Kw)-w C_t K,
    F_poly=E_N B_k-R E_poly.

QRC's complete risk identity Q11 is independent of the choice of gray
penalty. Spend one declared half of P10 on its literal mixed field
increment, using PMI's full `Delta(Kw)` bound. The remaining half is
retained. This yields

    F_poly'(t)
      >= E_N int mu(dz)int dy (xi-r)^2 G_(q,N)
         +E_N D_copy+E_recv
         +(c_H R/2)int Gamma_q(xi)dmu
         +(2R/A)int sum_i a_i(eta+delta J_i)dmu
         -C/[R(T-t)]-2int |A_q xi|dmu.               (P11)

The constant in the mixed-field debit can be chosen independently of H
once H>=u_0. Actual source integration gives O(1/H) for the last term.
On the declared polynomial age floor and R=H/(kappa log H), the displayed
deterministic debit integrates to O(log(H)^2/H). The complete physical
tails and actual finite-copy adaptation square are retained.

The exact constant-floor identity QRC Q22 is also unchanged. A separately
allocated part of P10 gives its near-full decision reserve by minimizing
`(Delta xi-Delta r)^2+Z(Delta xi)^2`, with Z a fixed multiple of R.
This floor and this energy must each be allocated only once; the reserve
cannot be appended to P11 after the same floor was already spent elsewhere.

## 5. What has and has not changed

PQP removes the unnecessary exponential-band constants from the full
quadratic cap-contrast energy payment and supplies a constant, explicitly
nonnegative gray baseline compatible with the future buffer. It does not
alter the source-feasible law for the identities above.

The kernel term in P11 still contains
`K B_q(w)+Gamma_q(K,w)` multiplied by the order-one loss `(xi-r)^2`.
P10 cannot pay it merely because the cap-contrast energy is stronger.
The remaining estimate or native overlap mechanism is still required.

If raw optimality for F_poly is used, its bounded averaged Euler objective
must be used in a new selector construction. A previous exponential or
quadratic-with-exponential-penalty optimizer is not automatically optimal
for this changed penalty. The finite-age source and covariance requirements
of the established SLO procedure remain in force.
