# An actual optimizer for quadratic risk and its exact low-gray knapsack current

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **QKO37**.
Status: **proved finite-band actual-law extension and exact constrained
current reduction; independent audit requested**. The residual selected
decision/copy estimate remains open.

## 1. Fixed data and exact antecedents

Read the COMPLETE SLO35 source,
`../../2026-11-22-rigorous-transfer/notes/communication_self_consistent_height_constrained_annular_law.md`,
blob `4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, and its matching audit,
`21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`. The complete SLO proof was
re-read for this extension. Its stated abstract premise is boundedness
and joint local continuity of the raw annular objective, not a particular
Gaussian entropy formula.

Other exact inputs read and used are QRC37,
`6087ed009d4a9b09f7e37628c709143ababd3f6b`; ACK37,
`65edddc55ca7611ab0347c268f35e01bee519765`, with audit
`180f7bec6c85dc42b0d7a0f07577844bc0e0fd02`; LCR37,
`44c7965836df1fca48009bf2cc528c8b69e82d26`; USP37,
`066544f4eded3babe505acc900ebde741d4d5edb`; ACP37,
`b05326efae305434232da62cc60ed8a8ceca355e`; and PMI37,
`68cb258ad218967e85a6f72472db5ad08a960540`, with its matching audit
`dbe6c16d725d1c3c6a7b37db41d2f99b84b513b4`.

Fix ONE finite classical cap stage, one symmetric controlled annulus E,
one deterministic terminal T, and one positive age cutoff epsilon<T.
All these choices, H,R,B, the observer intensity/cap, gamma and the
universal potential rule are fixed BEFORE the law is constructed.
The optimized strip is [0,T-epsilon]. The fields, full stable background
and strict reference source margin are precisely those of SLO35.

In particular q=a+theta 1_E, 0<=theta<=Q=b-a is even, all small and
large background marks remain, and the feasible controls satisfy

    (Y+L_q)f_i+delta J_i<=C(t)+eta, i=0,1.                (K1)

The reference control has the strict eta margin in SLO's formulation.
Write m(dw)=nu(dw)/2, d_i=delta_w^2 f_i, and use QRC's future shifted
features ghat_i, unweighted Ehat and affine phase contrast xi.

## 2. The new raw objective satisfies SLO's actual premises

For every realized observer N and current probability mu, use the actual
weighted convolution kernel and the quadratic decision

    k_N=K_(Gamma_t)exp(-gamma P_N^epsilon),
    p_N=k_N*mu, r_N=k_N*(xi mu)/p_N.

The first variation in mu of QRC's NEW signed functional is, up to a
source-independent constant,

    Psi_N(t,z;mu)=int k_N(t,y-z)[xi(t,z)-r_N(t,y)]^2dy
                                      +R(ghat_0+ghat_1)(t,z).

Define the raw objective for the control by

    Abar(t,z,w;mu)=E_N delta_w^2 Psi_N(t,z;mu).            (K2)

The average is taken BEFORE maximization. The law never inspects the
realized independent N. Since 0<=xi,r_N<=1, int k_N<=1 and
0<ghat_i<=1,

    |Psi_N|<=1+2R,  |Abar|<=4(1+2R),                    (K3)

uniformly over mu and N. These are finite structural-in-the-stage bounds;
R is fixed during the existence construction.

For completeness, the needed joint local continuity is as follows.
Let (t_n,z_n,w_n,mu_n) converge to (t,z,w,mu), with weak convergence
of probabilities and t<=T-epsilon. For almost every N, the future
covariance has no jump at the FIXED limiting deterministic time t.
On a neighborhood of t it has finite upper and positive lower matrix
bounds: a fixed portion of the remaining positive-age future lies in
every covariance. USP's finite-cutoff potential is continuous in time
and phase, with the bounded phase derivatives of that realization.
Thus k_(t_n,N) tends to k_(t,N) locally uniformly and in L1. Its tails
are dominated by a Gaussian family with finite realization-dependent
covariance bounds; its mass is positive.

Bounded continuity of the fields and weak convergence then give locally
uniform convergence of p_N and k_N*(xi mu_n). The limiting p_N is
strictly positive on each output compact. Hence r_N converges locally
uniformly there, while remaining globally in [0,1]. Split each
backprojection in K2 into a compact output set and its Gaussian tail.
This proves local uniform convergence of Psi_N and its translated
values for that N. The bound K3 now permits dominated convergence
over N. Therefore Abar is jointly locally continuous in the exact
topology required by SLO. No uniform lower bound on p_N or on the
random kernel mass over all outputs or all N has been assumed.

At the right endpoint P_N^epsilon=0 continuously, so the same argument
holds from the left. This is a positive-age statement; no degenerate
observation face is passed through during the construction.

## 3. Actual-law conclusion, with its proof obligations checked

Apply SLO's generic construction with K2 in place of its example
objective. Its feasible sets are unchanged. The strict reference margin
gives continuity of the regularized maximizer of

    int_E theta Abar dm-kappa int_E theta^2 dm.

The lagged deterministic marginal construction uses the full constant-a
stable kinetic law and finitely many bounded annular proposals. Its
fields and source constraints remain at their actual current calendar
time; only the observed marginal is lagged. Tightness and compact
containment depend on the common background/annular bounds, not on
the particular bounded objective. Passing the VALUE gap uses exactly
the joint local continuity and boundedness proved in section 2.
Feasibility passes by the same occupation argument, and the reconstructed
bounded-annular-perturbation forward equation identifies an ordinary
conservative Markov law by SLO's fixed-row uniqueness proof.

Consequently there is a deterministic Borel even row q*=a+theta* 1_E
and its genuine common physical law mu_t such that K1 holds everywhere
after the harmless reference replacement on an occupation-null set, and

    theta*(t,z,.) maximizes int_E theta Abar(t,z,w;mu_t)dm (K4)

for mu_t(dz)dt-almost every source. All cohorts see this SAME row.
The actual law is independent of realized N. Its full stopped PGC
ledgers hold; nonlinear uniqueness is not claimed.

This is a new application of the actual-law theorem to the new objective,
not an assertion that the previous exponential optimizer is optimal here.
If a continuation beyond T-epsilon is wanted, the original feasible
reference row can be attached on the remaining interval; the claim K4
is only on the declared optimized strip. A different terminal or cutoff
cannot be selected after constructing this law without a new argument.

## 4. Exact scalar knapsack and signed material cancellation

At an active source i, with inactive j, set

    c=C+eta-delta J_i-Yf_i-a L_1 f_i,
    d=d_i,
    V(c)=sup_{0<=r<=Q, int_E r d dm<=c} int_E r Abar dm.   (K5)

Evenness is implicit; the inactive cap constraint is automatic because
f_j=H is a global maximum and delta<=a. At a both-inactive source all
constraints are automatic and the scalar reduction is unnecessary.

The current height derivatives are

    b_i,N=(2i-1)H^(-1)int k_N(xi-r_N)dy-R beta ghat_i,
    bbar_i=E_N b_i,N.                                    (K6)

They are nonpositive once R B s_* ell>=1. Put p=-bbar_i>=0,
p_j=-bbar_j>=0. Let D_floor be the FULL constant-a source-completed
physical current, retaining its actual prior and averaged kernel.
Then the physical/material part of the optimal current is exactly

    D_floor+p(c+eta+delta J_i)
                       +p_j(C+2eta-a L_1 f_j)+V(c).      (K7)

The explicit kernel-time variation and ACTUAL covariance copy from
QRC must be added unchanged to K7. Equation K7 follows by adding and
subtracting a sum bbar_l L_1 f_l and using
Y(f_i+u)=-c-eta-delta J_i-a L_1 f_i. In particular pc has its
true sign; it is not an optional favorable term.

As in ACK, the potentially signed part M(c)=pc+V(c) has the exact forms

    M(c)=sup_{int rd<=c} {int_E r(Abar+p d)dm
                                      +p(c-int_E r d dm)},

    M(c)=inf_(rho>=p){rho c+Q int_E(Abar+p d-rho d)_+dm}. (K8)

The lower dual bound rho>=p is retained. It is not legitimate to
optimize the completed coefficient Abar+p d in place of the raw Abar.
If c>=0 the zero excess is feasible and M(c)>=0. The nontrivial
repair occurs at c<0.

## 5. The binding comparator uses the actual optimizer only once

For c<0 put

    N_E=int_(E,d<0)|d|dm,
    r_c=(-c/N_E)1_(d<0).                                  (K9)

Feasibility implies N_E>0 and -c<=Q N_E, so 0<=r_c<=Q and
int r_c d dm=c. For c>=0 put r_c=0. This is the SAME even measurable
feasible comparator as LCR, with no dependence on realized N.
The binding condition in K8 gives

    M(c)>=int_E r_c(Abar+p d)dm.                         (K10)

More globally, actual raw optimality K4 says the FULL current of F
on its genuine q* prior is at least the formal current obtained by
replacing only its physical row by q_c=a+r_c 1_E, with the SAME mu,
fields, kernels, decisions, explicit kernel-time term and actual copy.
This follows directly from the linear raw variation K2. It does not
replace the prior by the law of q_c, and does not compare completed
objectives or separately optimized covariances.

Formal source terms for q_c remain paid on that same actual prior.
Indeed

    |A_(q_c)xi-A_(q*)xi|<=Q J_xi,
    int_0^(T-epsilon)int |A_(q_c)xi|dmu dt<=C M/H,        (K11)

by ACP's actual q* source and paired-action ledgers. Nonnegative
q_c energies are bounded by (b/a) times the actual q* energy if such
a comparison is needed. More directly, the pointwise q_c feasibility
gives the positive shifted gray birth c_B R Gamma_(q_c)(xi) used in
QRC. It can absorb the formal q_c mixed field product exactly as in
QRC; no actual q_c history is required for that pointwise inequality.

## 6. What the low-gray negative-curvature restriction actually adds

Choose the fixed threshold D=min(f_0,f_1)<H/4. On a selected mark
d_i<0,

    f_i(z+w)+f_i(z-w)<2D,
    f_i(z+w),f_i(z-w)<2D<H/2.                            (K12)

Both receivers therefore have the same active color i, f_j=H, and
d_j=0. In particular

    Delta_(+/-w)xi=(2i-1)Delta_(+/-w)f_i/(2H),
    |Delta_(+/-w)xi|<=D/(2H).                            (K13)

At such a mark write Delta_+ r(y)=r(y+L_t w)-r(y), and similarly
for the minus sign. A direct expansion of the raw coefficient gives

    A_N+p_N d
      =int k_N(y-z)dy {
          [Delta_+xi-Delta_+r_N]^2
          +[Delta_-xi-Delta_-r_N]^2
          -2(xi-r_N)delta_w^2 r_N }
          +R sum_l[B_l(z,w)+B_l(z,-w)],                 (K14)

where p_N=-b_i,N and B_l is QRC's exact exponential Taylor remainder.
The inactive source-gradient term vanishes because d_j=0. Averaging
K14 over N gives precisely Abar+p d in K10. Thus the large raw
height alignment and pc cancel exactly as they should; the remaining
terms are two genuine nonnegative quadratic receiving squares,
positive gray birth, and one signed decision term. All actual old
decisions are retained.

A declared portion of the last line of K14 controls R times the two
squared Delta xi. Completing the square as in QRC then retains a
1-O(1/R) fraction of the two Delta r squares. It still leaves

    -2 int k_N(xi-r_N)delta_w^2 r_N dy,                   (K15)

weighted by the binding low-gray r_c. The source-dependent weight
prevents the constant-floor Euler cancellation. Equivalently, after
integrating sources it is the posterior covariance in MPC37. K13
does not bound K15 by D/H: K15 contains the source value xi-r_N,
not a physical increment of xi. No such smallness is inferred here.

## 7. Full second-mark control of the explicit weighted kernel

For the high-gray part it is useful to record one direct extension of
PMI's proof. For the SAME explicit Student potential and k=K exp(-gamma P),

    int |delta_w^2 k(y-z)|dy
                  <=C_N(t)min(kappa_t^2|w|^2,1),
    E_N[C_N(t)kappa_t^sigma]<=C/(T-t).                   (K16)

Here is a proof rather than an unproved regularity premise. The explicit
Student formula obeys

    sup|D^2 W_rho(s,.)|
          <=C(s+rho^sigma)^(-2/sigma)m_rho(s).

In PMI's projected dyadic sum, two physical mark derivatives multiply
this by b_u(t)^2. The exact clock inequality
ell_(t,u)>= (u-t)b_u(t)^sigma/(1+sigma) gives the late bound
C(u-t)^(-2/sigma) times the SAME soft amplitude. The near bound is
C b_u(t)^2 kappa_u^2. Splitting u at t+(T-t)/2 exactly as in PMI
therefore proves every finite observer moment of

    M_2(t)=(T-t)^(2/sigma) sup_e |D_(L_t)^2 P(t,e)|.

The near integrand, after scaling, is bounded by
C h^(-1)g_u^((sigma+2)/2)(1+c_u)^2; the late integrand has the same
integrable h_u^(-1+eta_0/sigma) factor as PMI, for its fixed positive
soft exponent eta_0. These require only the already stated covariance
moments, not temporal independence.

The Gaussian L1 first and second derivative norms are C kappa_t and
C kappa_t^2. Differentiating exp(-gamma P) gives bounds from M_1,
M_2 and M_1^2. Hence ||D_(L_t)^2 k||_1<=C kappa_t^2 C_N for a
C_N with all finite moments, by the positive/inverse moments of g_t.
Taylor's paired formula gives the small-mark estimate in K16. The
large-mark estimate uses ||delta_w^2 k||_1<=4 int k<=4.
Holder with the current covariance moments proves the second part of
K16. This verifies every mark and keeps all cross derivatives of Kw.

## 8. A complete reduced inequality on the NEW actual law

Split the comparator excess into

    r_low=r_c 1_(D<H/4),  r_high=r_c 1_(D>=H/4).

The absolute contribution of L_(r_high)k to the kernel term in QRC is
bounded, using 0<=l<=1 and K16, by

    C (T-t)^(-1) mu_t(D>=H/4)
                      <= C E_(mu_t)D/[H(T-t)].          (K17)

PGC bounds E D by the same fixed unscaled budget M. The high part is
removed only from this kernel term, not from source feasibility or from
the actual law. There is no claim that a+r_low is a feasible law.

Combining actual optimality, QRC's full product/copy, K11, K16--K17
and a declared half of the comparator gray energy gives

    F'(t)>= E_N int mu_t(dz)int dy (xi-r_N)^2
                                      G_(a+r_low,N)(t,z,y)
             +E_N D_copy+E_recv(q_c)
             +(c_B R/2)int Gamma_(q_c)(xi)dmu_t
             -C/[R(T-t)]-C M/[H(T-t)]-d nu_xi/dt,        (K18)

where nu_xi is the nonnegative paid source measure

    nu_xi(dt)=2 int |A_(q_c)xi|dmu_t dt,
    nu_xi([0,T-epsilon])<=C M/H.                         (K19)

The explicit G is QRC's literal kernel current, including weight-time
and actual Gaussian-factor copy. The positive D_copy is the actual
finite-copy adaptation square, with its true receiving decision. The
same actual q* prior and decisions occur throughout. The auxiliary
operator a+r_low can be inserted in USP's pointwise universal potential
inequality because it lies in [a,b]; no separate history is constructed.

Every displayed debit is acceptable on a polynomial fine age when
R=H/(kappa_* log H). The remaining first term of K18, together with
the retained favorable squares, is the unresolved low-gray selected
current. K14--K15 describe its exact optimizer-specific structure.
Neither all-q pointwise positivity nor a posterior action upgrade has
been asserted. K18 is a sharper concrete reduction, not a completed
propagation inequality or a proof of the unrestricted Holder target.
