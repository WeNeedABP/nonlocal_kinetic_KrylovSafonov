# The unweighted-base power sum has a uniform native fine floor

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **UPF37**.
Status: proved endpoint and source interface; independent audit requested.
The complete receiving/current-copy comparison remains open.

## 1. The exact inherited object and scope

This is the r=0 alternative proposed by the root, with a genuinely
UNWEIGHTED base, not the expression u_0^0+u_1^0. It is exactly PNS35,
`../../2026-11-22-rigorous-transfer/notes/contact_signed_sum_of_power_norms_and_gray_boundary.md`,
blob `4ecf79fe9a8d8b3228c8e5a10491035b24c0ef3a`, and MPB35,
`../../2026-11-22-rigorous-transfer/notes/challenge_paid_moving_power_baseline_and_jensen_fine_face.md`,
blob `4e437d99318afbef62b53d73116b5ac553331a01`.
Their complete matching audits were read: `fefb68e166b5bd20fa7b92e42898cf4baeaf80f9`
and `315027eb8efdbea2a1eb079d0ad3d2d2c5fbf326`.

Use the same actual source-feasible conservative native law of mass one,
the literal complementary caps u_i=1-f_i/H, and every true receiver.
Normalize a structural M_D>=1 so that

    u_0 u_1=0, D=min(f_0,f_1), sup_t int D dmu_t<=M_D.       (U1)

Fix c>=2, 0<p<=1/4, k=c/p. At one common Gaussian observation set

    P=K mu, a_i=K(u_i^k mu),
    N=int P^(1-p)(a_0^p+a_1^p),
    U_c=int(u_0^c+u_1^c)dmu, Z=N-U_c>=0.                   (U2)

The last sign is the actual conditional L^k/L^c inequality. No
immutable labels or independently chosen weighted carrier are used.

## 2. Source, baseline, and the exact simplification

PNS N6--N7 give the full scalar height-source debit at most 2cC/H.
MPB gives both signs of dU_c and its full convex birth/source ledger:

    Var U_c<=epsilon_0+2cCT/H,
    int [sum_i B_(c,i)+(c delta/H)sum_i u_i^(c-1)J_i]dmu dt
                                      <=epsilon_0+cCT/H.    (U3)

Here epsilon_0 is the actual initial baseline defect. It is chosen
small only at the final native classical stage. The base P has no
live field and therefore no r-power receiving cross or base-height
source. Its passive physical kernel current is still present.

The complete colored current is FPC35 F15 with the two-slot PNS Euler
test T_i=p(P/a_i)^(1-p), and the base test is
T_*=(1-p)sum_i(a_i/P)^p. At an active sender, put B=u_i^k phi_i,
phi_i=K^*T_i and s_+=u_i(z+w)/u_i(z), s_-=u_i(z-w)/u_i(z).
The exact colored paired contribution, including the source reserve,
is

    (q/2){u_i^k[phi_i^+ s_+^k+phi_i^- s_-^k-2phi_i
                         -k phi_i(s_++s_--2)]
                    +(delta/q) k B |s_++s_--2|}.             (U4)

The true caps 0<=s_+,s_-<=1/u_i and the nonnegative inactive-color
receiving births remain. The full constant/passive base term must be
added to U4. Read FPC35 `344dcc32223b4817dd9fc03417fe81426c4461f4`
and its matching audit `90e0ff1e614c94ca4f88e0f084f8cdc50243571c`.
FPC's opposing-mode product-entropy diagnostic does not refute this
SUM functional. PNS's local unconstrained reserve is only
(c-1)/(k-1), so U4 does not by itself prove the desired copy reserve.

## 3. A same-prior split isolates the harmless bad base

Let E_i={u_i>0}, E_P={u_0=u_1=0}, and b_i=K(1_(E_i)mu),
b_P=K(1_(E_P)mu). These sets partition the source space, so
P=b_0+b_1+b_P. Since a_i<=b_i, exact addition and subadditivity give

    Z<=W+sum_(i!=j) int a_i^p b_j^(1-p)
                    +sum_i int a_i^p b_P^(1-p),
    W=sum_i int[b_i^(1-p)a_i^p-K(u_i^c mu)],
    0<=W<=int sum_i 1_(E_i)(1-u_i^c)dmu<=c M_D/H.            (U5)

Fix theta in (0,1). Split each opposite base into
E_j^good={u_j>0,f_j<=theta H} and E_j^bad={u_j>0,f_j>theta H}.
Since D=f_j on E_j and D=H on E_P,

    mu(E_P)<=M_D/H, mu(E_j^bad)<=M_D/(theta H).              (U6)

Holder over output and int a_i<=1 imply that each corresponding
bad-base cross costs at most its base mass to the power 1-p.
Assume H>=M_D/theta and p log H<=1. Since M_D>=1,

    (M_D/H)^(1-p)<=e M_D/H,
    (M_D/(theta H))^(1-p)<=e M_D/(theta H).                  (U7)

The total within-color, plateau and bad-opposite contribution is
therefore at most B_0/H, where one safe explicit choice is

    B_0=[c+2e+2e/theta]M_D.                                (U8)

This is an actual-mass estimate, not a posterior source assumption.
The remaining pairs use only the good opposite base.

## 4. The good pair needs height from only one slot

The exact native geometry is NCF35,
`../../2026-11-22-rigorous-transfer/notes/challenge_native_cap_uniform_gaussian_fine_face.md`,
blob `6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, with its complete
audit `e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`.
For opposite active points,

    f_i(z_i)+f_j(z_j)>=c_phi[m_0 log(1/d_0)-2c_0],
    m_0=1/(2 log 2).                                      (U9)

On E_j^good, writing h_i=k log(1/u_i), this gives

    p h_i>=q_H log(1/d_0)-c theta-2c c_phi c_0/H,
    q_H=c c_phi m_0/H.                                    (U10)

This is legitimate at every scale: NCF's active-set restriction
excludes distances outside its logarithmic comparison regime.

Put b_g=K(1_(E_j^good)mu), R=a_i^p b_g^(1-p), and disintegrate
its ACTUAL two slots Q_i=K u_i^k mu/a_i and Q_g=K 1_good mu/b_g.
Let Pi=R dy Q_i Q_g and xi_l=Gamma^(-1/2)(y-A_t z_l).
For any fixed 0<vartheta<1/2, conditional Holder gives

    int exp[p h_i+vartheta(p|xi_i|^2+(1-p)|xi_g|^2)]dPi
                                  <=(1-2vartheta)^(-n/2).   (U11)

Indeed the colored conditional factor is bounded by
a_i^(-p) B_vartheta^p, and the good-base factor by
b_g^(-(1-p)) B_vartheta^(1-p), where
B_vartheta=K(exp(vartheta|xi|^2)mu). Their powers cancel R.
This is JEM35's same-prior Holder proof, with unequal exponents and
no height charged to the good-base slot. The full source
`c5d03e8118dcee2dbfcb4ab87d0aea1b8eecc1b1` and matching audit
`d59c419f35e9e033b8c2c81dfd1e460cda3097b7` were read.

## 5. Exact scaled cap, own-noise cancellation, and fine age

Use IPS37 `repair_intermediate_scaled_cap_uniform_fine_age.md`,
blob `c103119baed43cb1f5f2a570e81fc4090db1ed8b`. Its observer has
intensity c_* p^(sigma/2) and literal variance cap
A p(T-s)^(2/sigma), so Gamma_p(t)=p Gamma_*(t) EXACTLY.
This is a fixed-parameter future-mark law; no extra covariance
derivative is introduced. A fixed terminal-chart floor epsilon I
is allowed on ages tau>=tau_f if

    epsilon<=c_T p tau_f^(2(1+sigma)/sigma).                (U12)

Set eta_l=sqrt(p)xi_l. Since 1-p>=p, the exponent in U11 dominates
p h_i+vartheta(|eta_i|^2+|eta_g|^2). The physical observation noise
equals [Gamma_*+(epsilon/p)I]^(1/2)eta_l. NCF's physical coordinate
calculation therefore gives, with rho=tau^(1/sigma),

    d_0(z_i,z_g)<=C_1 rho(1+sqrt(S_eta)),
    S_eta=|eta_i|^2+|eta_g|^2.                              (U13)

C_1 has a fixed positive moment under the actual capped observer,
uniformly in p and the allowed floor. The powers of sqrt(p) cancel
BEFORE the position snowflake is taken. The scalar bound

    vartheta S-q log(1+sqrt S)
                   >=-(q/2)log[2(1+q/(2vartheta))]

and U10--U13 show

    int E R<=C exp(c theta+C/H) tau^(q_H/sigma).             (U14)

For the covariance average use E C_1^q<=exp(Cq) for sufficiently
small q=q_H, by one fixed positive moment. Constants in U14 may
depend on fixed c,theta and the structural tuple; no uniformity as
c tends to infinity is inferred from the notation C.

Combining both ordered pairs with U8 yields

    Zbar(T-tau)<=B_0/H+C exp(c theta+C/H)
                                      tau^(q_H/sigma).    (U15)

There is thus tau_f>0 with Zbar(T-tau_f)<=(B_0+1)/H and
log(T/tau_f)<=C H log(CH), uniformly for later choices of p with
p log H<=1. More explicitly the logarithmic age cost from U14 is
of order (H/c)[log(CH)+c theta] at fixed displayed geometry.

## 6. Coarse face, order of limits, and remaining task

At saturated two-atom native births the unweighted and intermediate
bases coincide. IPC/IPS's exact Gaussian affinity argument therefore
gives Zbar(0)>=z_*>0 uniformly for sufficiently small p. First fix
c,theta and H; choose tau_f using U15, then choose p small with
p log H<=1, epsilon by U12, and the classical native stage last.
At that stage k times the own birth height divided by H tends to
zero, as required for the genuine coarse face. No stage-dependent
support separation is used for U15.

A COMPLETE bound dZbar>=-C p E[kappa^sigma N]dt-dnu_H with
nu_H total O(1/H), uniform in these later parameters, would give
the same stopped contradiction as IPS: the clock integrates to
O(p^(1-sigma/2)H log H). This is a conditional implication only.
The exact paired U4 plus the passive base and literal full copy
have not been compared here. An actual raw optimizer must be
constructed for the chosen unweighted objective; no old weighted-
base optimum is silently reused. The endpoint estimates themselves
hold on every original source-feasible actual native law.
