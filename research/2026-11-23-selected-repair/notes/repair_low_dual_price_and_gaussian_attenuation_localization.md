# Actual optimality localizes the signed price to low dual, strongly attenuated marks

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **HDL37**.
Status: proved finite-annulus dual/source classification and geometric
price localization. Independent audit requested. The final attenuated
first-amplitude clock and the actual removed copy remain unpaid.

## 1. Exact setting and sources

Use HCC37 `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`; KHG37
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`; HNG37
`1ecc631b6214221593662176d80e586584e7aebe`; and corrected HCR37
`fa4e41515613142b933247f2030582b4a0950e0e`. The root's independent
audit of the last three and HOC is
`49862a489bc5e4fa561a80753da877da69617e29`. All complete sources
were read. The actual HSL law, RTO observer and full physical floor
are the ones used in those sources.

At one active source let pi>=0 denote the ACTUAL averaged height
derivative price, called p in HCC/KHG:

    pi=(2/L)E_N int K_N(y-z)P_i(z,y)dy.

Use dm=nu/2 on the controlled annulus E, actual active-cap curvature
d, raw averaged coefficient Abar, and source constraint int r d<=c.
The original reference has 0<=r_ref<=Q_0; the enlarged row box is
0<=r<=Q with Q>Q_0. All these bounds are fixed before constructing
the new actual law. KHG gives

    N_-=int_(E,d<0)|d|dm,
    s_0=eta+2kappa_h J_full>0,
    c>=-Q_0 N_-+s_0.                                  (D1)

Let r_* be the actual raw optimizer, V=int r_* Abar dm, and lambda>=0
an attained raw dual multiplier. The exact dual is

    V=lambda c+Q int_E(Abar-lambda d)_+dm.              (D2)

The quantity being localized is the COMPLETE signed repair pi c+V.
It is never replaced by V alone.

## 2. Direct high-dual allocation inside the retained-gain formula

For the strict inner comparator r_0<=Q_ref=Q_0+kappa_h, HCR has

    D_down(r_0)<=Q_ref pi J_full

at each source. KHG retains lambda kappa_h J_full inside its gain.
Fix any 0<vartheta<1. On

    lambda>=[Q_ref/(vartheta kappa_h)]pi,              (D3)

the fraction vartheta of that dual-curvature term pays D_down(r_0).
The full raw variation, lambda eta, and the remaining fraction
(1-vartheta)lambda kappa_h J_full remain available. This partition
is independent of the observer because pi and lambda were both
formed after the actual raw averaging.

This is one allocation of HCR's comparison-current resources. The
stronger direct dual calculation below is an ALTERNATIVE allocation;
its paid signed repair must not also be counted as an unused gain.

## 3. A much lower dual threshold pays the whole signed repair

Put e_-=int_(E,d<0)(Abar)_-dm. On d<0,

    (Abar-lambda d)_+=(Abar+lambda|d|)_+
                                      >=lambda|d|-(Abar)_-.

Inserting this in the EXACT dual D2 and then using D1 yields

    pi c+V
       >=(pi+lambda)c+Q lambda N_- -Q e_-
       >=[lambda(Q-Q_0)-pi Q_0]N_-
                           +(pi+lambda)s_0-Q e_-.    (D4)

Consequently the whole signed repair is bounded below by -Q e_-
whenever

    lambda>=pi Q_0/(Q-Q_0).                           (D5)

The positive term (pi+lambda)s_0 is also retained in D4. This is
substantially stronger than D3 when only payment of pi c+V is wanted.
HNG gives the honest full-mark integrated bound

    int e_-(z)mu(dz)<=(C/tau)omega(Fbar),
    omega(x)=x[log(C/x)]^(sigma/2),                    (D6)

because (E int R_N)_-<=E int(R_N)_-. All covariance averaging
precedes lambda and the actual selection.

If c>=0, the zero excess row is feasible, so V>=0 and pi c+V>=0.
If pi=0, the sender loss is zero for every output and observer, its
raw incoming coefficient is nonnegative, and again V>=0. Thus the
only source class not paid by D4--D6 is

    B_low={c<0, pi>0, lambda/pi<Q_0/(Q-Q_0)}.          (D7)

For Q_0=0 this class is empty: D1 already gives c>0. In what follows
assume Q_0>0. Increasing a FIXED Q narrows D7. It also changes the
actual law, phase/coarse constants and the Osgood coefficient Q;
no uniform Q-to-infinity conclusion is asserted.

## 4. Exact complementary-slackness classification

Write g=Abar-lambda d. The primal-dual equality gives

    0=int_E[(Q-r_*)g_++r_*g_-]dm
                        +lambda(c-int_E r_*d dm).    (D8)

Every term is nonnegative. Therefore, almost everywhere,

    g>0 implies r_*=Q;  g<0 implies r_*=0;
    lambda>0 implies int_E r_*d dm=c.                 (D9)

On g=0 the actual row can take any feasible value. No tie is silently
given a favorable value. In particular:

* On d<0 and Abar>0, the actual row equals Q, for every lambda>=0.
* On d>=0, a selected mark r_*>0 has Abar>=lambda d>=0.
* On d<0, an unfilled mark r_*<Q has Abar<=-lambda|d|.

For lambda>0 set

    U_-=int_(E,d<0)(Q-r_*)|d|dm,
    P_+=int_(E,d>0)r_*d dm.

Binding feasibility and D1 then give

    U_-+P_+=Q N_-+c>=(Q-Q_0)N_-+s_0,
    lambda U_-<=Q e_-,
    int_(E,d>0)r_*(Abar)_+dm>=lambda P_+.             (D10)

Thus unused negative-curvature capacity has a priced raw negative
part; otherwise positive-curvature receiving capacity must be selected.
At lambda=0, strictly negative raw coefficients are excluded from
the actual row, but zero ties can still carry required curvature.
If c<0 then its selected nonnegative-raw negative-curvature capacity
is at least |c|+P_+. None of these statements supplies a positive
raw price on zero ties or replaces pi by lambda.

## 5. A low raw-price mark localization, valid before geometry

The first two bullet points after D9 imply directly

    V>=Q int_(E,d<0)(Abar)_+dm-Q e_-.                 (D11)

Take theta_0=Q_0/Q in (0,1) and divide negative-curvature marks into

    E_good={d<0: Abar>=theta_0 pi|d|},
    E_cheap={d<0: Abar<theta_0 pi|d|}.                 (D12)

Every good mark has positive raw coefficient and is filled at Q.
Combining D11 with pi times D1 gives the sourcewise lower bound

    pi c+V>=pi s_0-Q_0 pi int_(E_cheap)|d|dm-Q e_-.   (D13)

Indeed the good capacity costs at most Q_0 pi per unit in D1 and
earns at least Q theta_0 pi=Q_0 pi in D11. This is an exact capacity
allocation; no raw sign is assumed on the cheap marks. D13 can be
used only on B_low, since the other source classes were already
paid by D4 or the zero-row comparison.

## 6. Cheap price with moderate Gaussian retention is also paid

For a negative-curvature mark use HNG's old-output variables

    h_G=exp(-B)/cosh(A),
    B=kappa_N^2|w|^2/2,
    A=kappa_N w dot xi_N(z,y),
    P=P_i(z,y), e=|d|/L.

The weighted harmonic inequality uses x_++x_-=2P+e when P>0.
Its expanded form, dropping only a nonnegative e^2 term, is

    R_N>=K_N[2h_G P e-2P^2(1-h_G)].                  (D14)

At P=0 the right side is zero and the raw receiving term is
nonnegative. Define the averaged retention and error

    a_w=[(2/L)E int K_N P h_G dy]/pi,
    e_w=2E int K_N P^2(1-h_G)dy.                      (D15)

Then 0<a_w<=1 and the exact lower bound is

    Abar>=pi |d| a_w-e_w.                            (D16)

The same full stable integration and old-loss covariance association
as HNG give

    int mu(dz)int_(E,d<0)e_w dm<=(C/tau)omega(Fbar).   (D17)

If a cheap mark also has a_w>=2theta_0, D12 and D16 imply

    pi|d|<=e_w/theta_0.

Since Q_0/theta_0=Q, the entire such part of D13 is paid at cost
Q int e_w, not a new power of Q. The only retained curvature price
is therefore

    D_att=Q_0 int_(B_low)mu(dz) pi(z)
                  int_(E_cheap,a_w<2theta_0)|d|dm.    (D18)

Equations D4--D18 prove the COMPLETE signed-repair bound

    int [pi c+V]dmu>=-D_att-(C Q/tau)omega(Fbar).      (D19)

Positive terms in D4 and D13 may also be retained on their disjoint
source sets. D19 is stated with them dropped for clarity.

## 7. The remaining price has genuine large-Gaussian-mark geometry

Assume the fixed enlarged upper bound satisfies Q>=4e Q_0 and put

    S_Q=log(Q/(4Q_0))>=1.

For pi>0 the measure

    dM_z(N,y)=[(2/L)/pi]K_N(y-z)P_i(z,y)dy dP(N)

is a probability. D15 says a_w=int h_G dM_z. Since
h_G>=exp[-(B+|A|)], the event B+|A|<=S_Q has h_G>=4theta_0.
If a_w<2theta_0, its M_z mass is strictly below one half. Thus
at least half the actual first-amplitude price lies on

    B+|A|>S_Q.                                      (D20)

Quantitatively, on such a mark,

    pi|d|<=(4/L)|d|E int K_N P_i 1_(D20)dy.          (D21)

At a source with pi>0, h_i<2L; negative curvature gives
|d|<=2f_i<=2h_i<4L. Hence D21 can be bounded by
16E int K_N P_i 1_(D20)dy. The resulting full stable tail obeys

    D_att<=C Q_0 E_N kappa_N^sigma int mu(dz)int K_N
       sum_i P_i [S_Q^(-sigma/2)
                    +|xi_N|^sigma S_Q^(-sigma)]dy.  (D22)

To check the tail, put u=kappa_N w and s=|xi_N|. The ball of radius
c S_Q/(s+sqrt(S_Q)), with sufficiently small fixed c, has
|u|^2/2+|u|s<=S_Q. Its complement has stable mass at most
C[S_Q^(-sigma/2)+s^sigma S_Q^(-sigma)]. This proves D22 over
every original mark and keeps both the singular core and exterior.

Equation D20 is a genuine geometric implication of cheap actual
raw price. Its probability is the ACTUAL old first-amplitude weight;
it is not an independent posterior pair or a new physical history.
D22 is still first-power in P_i. It must not be called an Osgood
risk bound merely because the preceding errors were risk-scale.

## 8. Exact complete-current frontier after the localization

HCC's full constant-floor Euler cancellation and exact source
completion give, globally on the actual law,

    Fbar'=a E B_1+int pi(delta J_full+eta)dmu
                   +int[pi c+V]dmu-E Copy_t F.

Consequently D19 yields

    Fbar'>=a E B_1+int pi(delta J_full+eta)dmu
               -E Copy_t F-D_att-(C Q/tau)omega(Fbar). (D23)

The original actual copy, including its changed-copy adaptation,
is present exactly once. The full joint floor and true source are
retained. The only adverse repair price has both the low-dual
source restriction D7 and the weak raw-price/large-Gaussian-mark
restriction D18--D20.

This is an alternative to HCR's explicitly retained positive up-
curvature and raw down-curvature resource decomposition. If those
resources are used for FRC's native paired receiver payment, their
allocations must be combined before discarding or spending them.
No D23 resource is additional to a separately reused KHG gain.

The unresolved obligation is now precise: pay D_att together with
the literal copy using actual native/history information and the
retained joint floor/source, or return to HCR and spend its positive
receiving terms with their true stable densities. A large fixed Q
reduces the attenuation factors in D22 but increases the explicit
Osgood constant and changes the actual physical law. This note
does not send Q to infinity, replace D_v^(-sigma) by kappa^sigma,
or claim that the regularity target has closed.
