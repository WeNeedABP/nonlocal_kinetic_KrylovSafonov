# Raw posterior energy restores a regression-square tail reduction from a mean source alone

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **RPR34**.
Status: exact physical-law energy inequality and finite-tail algebra.
The argument does not assume a smooth posterior, does not import a
quadratic-work estimate for the original W field, and does not give
a sign for the surviving uncoloured adjoint action.

Complete sources read: GOT34
**083ad87e3b54e5e919023d5fbe7c5ce364a01a7a**, GST34
**fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**, PTS34
**1f42952965916a45d0d37cd245a8e80580bb04c9**, ODP32
**9edd85a43b8cd33bbb186cfeefc1c6de509875ac**, NTR34
**3b46e22df72dd6ae53dce9107407bc1a080b4ef9**, and IFA34
**65d6f64c07547bf53bec5ead4e36310366e1f708**. The parent independently
identified the occupation-to-earlier-risk monotonicity step below.

## 1. The actual conservative Markov experiment

Freeze one of the finite-stage deterministic feedback flows of
ODP/PTS/GOT/GST and its selected row. Continue that STATE-ONLY row
on the full phase space, taking the constant ell baseline outside
the declared source box and control annulus. In particular, after
the first true exit one may reuse this same frozen state rule if the
path returns. The live law up to its first exit is unchanged.

This is the explicit common Markov realization already available at
each finite stage: a full constant-ell kinetic stable process plus
a finite-rate exogenous proposal clock, with a bounded Borel
acceptance function of time, current state and mark. It is common
to both immutable entrance labels I in {0,1}. The actual path's
label is not supplied to acceptance. An arbitrary predictable row
or a history-flag continuation would require a separate argument and
is not silently substituted for this state-only law.

Write

    mu_i(t)=Law(Z_t;I=i),   mu=mu_0+mu_1,
    r_t=dmu_1(t)/dmu(t),
    Q(t)=int r_t(1-r_t)dmu(t).                    (R1)

The total mass is normalized to one for convenience. All formulas
are homogeneous in a common total mass. Every positive-time mu_i
has a density: condition on the finite proposal times and use the
last positive constant-baseline interval. Moreover

    mu(t)>=exp(-L0 t) P_t^ell mu(0)>0             (R2)

Lebesgue-a.e. for t>0, where L0 is the finite proposal rate. The
lower bound is the event of no exogenous proposals, not an estimate
for a generic rough transition density. It makes almost-everywhere
versions of r harmless on every receiving finite-annulus carrier.

The Markov property gives

    r_t(Z_t)=E[I|Z_t],
    Q(t)=inf_f E[(I-f(Z_t))^2],                   (R3)

and Q is nondecreasing in physical time by data processing. No
original-equation regularity theorem is used here.

## 2. A law-preserving proof of the full posterior jump-energy inequality

Let P_(s,t) denote this same frozen Markov transition. For fixed s<t
put f=r_t and u(v,z)=P_(v,t)f(z), s<=v<=t. Conditional independence
of the future and the initial label given Z_s gives the exact identity

    Q(t)-Q(s)
      =E|r_s(Z_s)-P_(s,t)r_t(Z_s)|^2
         +E Var(r_t(Z_t)|Z_s).                   (R4)

Indeed E[r_s P r_t]=E[I r_t(Z_t)]=E[r_t(Z_t)^2]; expanding both
squares proves R4. Its terms are nonnegative.

The bounded forward Doob martingale

    N_v=E[r_t(Z_t)|the full actual filtration at v]
       =u(v,Z_v),   s<=v<=t,

has expected quadratic variation at most its variance increment,
which is the second term in R4. At an actual physical jump with
increment w, its jump is u(v,z+(0,w))-u(v,z). This identification
uses the common strong Markov interlacing construction and its true
Lévy system. It can first be used at the countably many jumps in a
finite annulus. The pre-jump predictable version agrees with
u(v,Z_(v-)) on the dt-times-source carrier: at Lebesgue-a.e. physical
time the càdlàg martingale and phase have no jump and their
deterministic-time Markov representations agree. Compensation then
transfers that equality to each finite-annulus source intensity.
The post-jump representation follows from the same Markov property
at its jump time. No pointwise time derivative of u is required.

Consequently, with K(v,z,w)dw the COMPLETE original physical jump
kernel of this selected law,

    int_s^t int mu_v(dz)int K(v,z,w)
             |u(v,z+(0,w))-u(v,z)|^2 dw dv
       <=E Var(r_t(Z_t)|Z_s)
       <=Q(t)-Q(s).                              (R5)

For R5 one may first integrate over a finite annulus and then use
monotone convergence. The inequality, rather than equality, is all
that is needed; any additional martingale bracket would be
nonnegative. Rejected proposals have zero physical displacement.

Partition [0,T1] into intervals with mesh tending to zero. On each
interval [t_k,t_(k+1)) define

    u_n(v,z)=P_(v,t_(k+1))r_(t_(k+1))(z).

Summing R5 gives an energy at most Q(T1)-Q(0). Applying R4 with
s=v inside each interval also gives

    int_0^T1 int |u_n(v,z)-r_v(z)|^2 mu_v(dz)dv
       <=mesh(partition)[Q(T1)-Q(0)] ->0.          (R6)

Thus a subsequence converges almost everywhere for dt mu_t. By R2
it converges Lebesgue-a.e. in (t,x,v), and therefore also at the
receiving arguments (t,x,v+w) for Lebesgue-a.e. (t,x,v,w). Fatou on
each finite original mark annulus, followed by exhaustion, proves
the exact native-carrier inequality

    D_raw(0,T1):=int_0^T1 int mu_t(dz)int K(t,z,w)
                  |r_t(z+(0,w))-r_t(z)|^2 dw dt
       <=Q(T1)-Q(0)<=Q(T1).                     (R7)

This proof uses neither smoothness of r nor convergence of changed
physical laws. It also avoids a formal adjoint quotient chain rule.
The transport is already present in P_(s,t); its deterministic flow
does not itself lose the label information. At native distinct
anchors Q(0)=0, but the last inequality needs only Q(0)>=0.

## 3. The mean-only native source pays R7

For any Borel classifier g(t,z) in [0,1], R3 gives

    Q(t)<=E[(I-g(t,Z_t))^2]<=E|I-g(t,Z_t)|.        (R8)

Use g=clip_[0,1] W_j. On live states the literal native fields obey
the verified inequality

    |I-g|<=alpha H_I+c0 alpha.

On paths which have already exited, use the bound |I-g|<=1. Thus
GOT's deterministic-time mean budget gives Q(t)<=C_T alpha plus
the actual exit error and its declared finite-stage debts.

GST needs only its occupation-height budget. Let

    B_(alpha,j)=int_0^T [alpha E(1_live H_I)
                       +c0 alpha+P(tau_j<=t)]dt.

Then

    int_0^T Q(t)dt<=B_(alpha,j),
    Q(T1)<=B_(alpha,j)/(T-T1),  0<T1<T.          (R9)

The second inequality uses the ACTUAL monotonicity of Q; it does
not turn the height occupation estimate into a pointwise height
estimate. If T1<=T/2, R7--9 yield

    D_raw(0,T1)<=2B_(alpha,j)/T.                  (R10)

After the declared j-first passage GST gives B_(alpha,j)<=C_T alpha
in limsup. With its optional source allowance d_alpha, the upper
bound gains C d_alpha. For a wedge choose H/zeta<=T/2 so its whole
physical duration is covered by R10. No W square-work, individual
height subsolution, or inverse-power Bregman birth has been inferred.

The conservative posterior r in R1 is used ONLY for this auxiliary
entropy calculation. The live posterior in GOT/GST's source
constraint remains exactly the one with which that law was selected.

## 4. An exact regression square for the observed colour overlap

At a fixed positive observer age h let K_h be the actual common
triangular stable observation, or any common probability convolution
for this finite algebra. Set

    a_i=K_h*mu_i,       a=a_0+a_1,       pi=a_1/a,
    M_h=int a pi(1-pi),
    A_h(z)=int K_h(y-z)pi(y)dy,
    B_h(z)=int K_h(y-z)pi(y)^2dy,

    R_h(z)=B_h(z)-2r(z)A_h(z)+r(z)^2
          =int K_h(y-z)[pi(y)-r(z)]^2dy.          (R11)

In particular 0<=R_h<=1. Conditioning and integrating give the
EXACT variance decomposition

    int R_h dmu=M_h-Q(t).                        (R12)

Indeed int B_h dmu=int a pi^2 and int r A_h dmu is the same number,
whereas int r^2dmu=mu_1(total)-Q(t). This is the excess mean square
uncertainty caused by the actual observer. No approximation of r by
the original W field enters R11--12.

## 5. The complete finite-tail identity and its source payment

Let L_R be the TRUE positive finite tail left by the original SFG
split of the actual selected row. Write

    L_R f(z)=int K_R(z,w)[f(z+(0,w))-f(z)]dw,
    K_R<=K,       sup_z int K_R(z,w)dw<=C R^(-sigma),
    Gamma_R(f,g)=int K_R delta_w f delta_w g,
    Gamma_R f=Gamma_R(f,f).                       (R13)

The baseline reserved before the split is kept exactly as in TQB;
K_R is a subkernel of the full original K and no extra clock is
introduced. Bounded measurable functions in R13 are legitimate
because its rate is finite. Evenness is available but is not needed
for the following product identities.

The actual quadratic tested tail, using T_0=pi^2 and
T_1=(1-pi)^2, is

    Tail_R=sum_i int mu_i L_R(K_h^*T_i)
          =int mu[L_R B_h-2r L_R A_h].            (R14)

The exact product rule applied to R11 gives

    Tail_R-int mu L_R R_h
       =int mu[-2(r-A_h)L_R r
                    -Gamma_R r+2Gamma_R(r,A_h)]. (R15)

This is the NTR identity with the ACTUAL raw posterior in place of
the clipped native field. It no longer has a source-label fidelity
error. Since 0<=r,A_h<=1, put
E_R(t)=int mu_t Gamma_R r_t. Cauchy--Schwarz on the original
source/mark measure gives

    |Tail_R-int mu L_R R_h|
       <=4 sqrt[C R^(-sigma) E_R(t)]+E_R(t).     (R16)

For example int mu|L_Rr|<=sqrt[C R^(-sigma)E_R], and
Gamma_R A_h<=C R^(-sigma). The coefficient 4 accounts for the two
cross terms in R15. A total physical mass other than one inserts
its square root into these two terms.

Use the same R(h)=kappa h^(1/sigma), w(h)=(H/h)^delta, and any
physical weight 0<=psi<=1, with 0<delta<1/2. Since E_R(t) is bounded
by the full original posterior energy density, R7 implies

    int_0^T1 int_e^H psi(t)w(h)
            |Tail_R(t,h)-int mu_t L_R R_h|dhdt
       <=C kappa^(-sigma/2)
                sqrt[H T1 D_raw(0,T1)]/(1/2-delta)
             +H D_raw(0,T1)/(1-delta).           (R17)

The same bound holds on the shrinking wedge, by restricting the
nonnegative integrand. It is uniform in the true fine age e. Unlike
the comparison with clipped W, there is NO critical
`kappa^(-sigma)int w dh/h` fidelity remainder.

## 6. The exact new gate and a larger admissible diagonal

On GOT/GST, first remove the actual exits and finite approximation
debts in the declared j limit at fixed alpha and positive ages.
R10 then makes the right side of R17

    O(kappa^(-sigma/2)sqrt(alpha)+alpha).          (R18)

The already verified slow fine-age choices make this vanish. A faster
family is also available for the PASSIVE ledger: take

    m=alpha^(-beta), e=exp(-B m),
    delta=c_w log(m)/m, c_w B<1,
    kappa=c_* delta^(1/(4-2sigma)),
    0<beta<min(1,(4-2sigma)/sigma).               (R19)

Then alpha m->0, the native weighted fine classifier tends to zero,
IFA absorbs the whole finite inner error, and R18 tends to zero.
The slowly changing cap/feature transfers of SFT are a different
claim; R19 is not asserted to satisfy their inverse-fine-age prices.

GOT/GST's live and conservative tested tail objectives agree in the
first j limit at fixed positive ages by their explicitly verified
exit/tightness/compact-output comparison. This observation changes
neither their live source constraint nor its exact scalar dual. Thus
SWQ's necessary negative tail can now be written on the conservative
native law as a strict negative action of L_R on the NONNEGATIVE
canonical regression square R_h, up to R17.

The unresolved obligation is a matching lower bound for

    int_(actual wedge) w(h)int mu_t(dz) L_(R(h))R_h(z) dhdt.

Nonnegativity of R_h alone does not provide that bound: this is a
forward-law adjoint action, not an evaluation at a pointwise minimum.
The mean-only source does provide the complete posterior energy R7;
it does not supply a favourable adjoint sign or a bound for GST's
remaining global Lagrange multiplier. The unrestricted theorem
therefore remains open.
