# Mean-cost gated balanced replacement preserves the complete native fine budget

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **MCF**, version 1.
Status: proved positive fine-budget transfer for a specified gated
physical replacement population. Its rejected reaction remains OPEN.
Independent audit requested.

The mean event clock alone does not transfer native fidelity. This
note uses an actual future COST, computed with the original q, to
choose balanced births. The uniform color death cancels that cost's
current mean exactly. The cost includes the sharp theta bad-level
term AND the complete displacement tail, so no theta-versus-H
conversion or new-population moment assumption is needed here.

This population is different from ungated CRR. A proof that its
rejected reaction is small would still be required for closure.

## 1. A fixed finite-prefix classifier cost

Use the same common original cohort, immutable bit, ground g,
centered reference C_tau, and original q as in CRR. Fix alpha>0,
a compact horizon interval J, and one finite z-prefix ending at
z=M. Thus tau_f=tau_*exp(-M)>0 is fixed before removing native
classical/exit errors. The same original starting time t_0 is
used for all horizons, and z_0(T_hor) lies in a fixed compact
positive interval. Preserve any original revealed birth tag as
part of the state throughout.

Let theta_alpha be the actual original spatial decoder, with the
native modulus used in LFB. At physical time t and horizon T_hor,
put tau=T_hor-t and z=log(tau_*/tau). The nearer-level classifier
has deterministic level threshold b alpha z and a deterministic
spatial separation scale d_z>=c exp(-c_1 z), with c_1<1.
Use the original valid range M<=c_*/alpha and take its constants
exactly as in the native classifier proof.

Define the NONNEGATIVE bounded instantaneous state cost

    b_i^T(t,x,v)
      =m_tau 1_{|theta_alpha(t,x)-i|>b alpha z}
          +int C_tau(y)1_{|tau(v+y)|>d_z}dy.            (MCF1)

Changing d_z by the structural one-third separation factor is
understood in this definition. No mark is truncated from the
reference law: the second term is its complete tail probability.
The classifier proof gives, for EVERY finite current physical
population with this same observation,

    R(T_hor,z)<=sum_i int b_i^T(t,x,v)g(v)dM_i(t).     (MCF2)

Structural constants could instead be put on the right; they do
not affect the argument. This is a classifier inequality only,
not a regularity assertion about the population. In particular it
does not require a new velocity moment theorem.

## 2. The exact future potential is an original-q value

For t<=t_f(T_hor):=T_hor-tau_f define

    K_i^T(t,x,v)
      =1/g(v) E^q_(t,x,v)
          int_t^(t_f) g(V_s)b_i^T(s,X_s,V_s)
                                      ds/(T_hor-s).   (MCF3)

The original q continuation, including all velocities and true
exit conventions, is used in this expectation. It is NOT the
future feedback law that will later be constructed. This is a
deterministic Borel current-state value, known before evaluating
the birth gate. No realized future event is conditioned on.

The ground estimate P^q_(t,s)g<=exp(C_g(s-t))g implies

    0<=K_i^T<=C(M-z(t))<=CM.                           (MCF4)

Let Q=q g(v+w)/g(v) with its canonical compensation and let
c_g=L_qg/g. The precise extended-generator identity is

    D_Q K_i^T+c_g K_i^T=-b_i^T/tau,
    K_i^T(t_f)=0.                                    (MCF5)

MCF5 may be used in its Duhamel form. It does not differentiate
the sharp spatial level indicator and does not assume a classical
equation for K_i^T.

Normalize the two original colors at t_0 as in BUD. For that ONE
common original population, the exact identity MCF3 and Tonelli
give

    int_J sum_i int g(v)K_i^T(t_0,x,v)dM_i^0(t_0)dT
        =int_J int_(t_0)^(t_f(T)) sum_i
                int g(v)b_i^T(t,x,v)dM_i^0(t)
                                             dt/(T-t)
        <=C.                                        (MCF6)

The last bound is the ORIGINAL LFB layer cake on its actual common
physical strip, plus its integrated full displacement-tail bound.
It is applied only here, before the population is changed. The
structural initial color rescalings multiply it by fixed factors.
At finite j, retain the native residual in this bound; remove it
at the fixed alpha,M prefix before taking alpha to zero.

## 3. A smooth paired gate at the current colored mean cost

For the new current population set mu_i=g M_i, keep P_i=P/2, and
define the exact color mean

    E_i(t,T)=int K_i^T(t,z)dmu_i(t,z),
    e_i(t,T)=E_i/P_i.                                (MCF7)

Fix epsilon>0. Choose one Lipschitz nonincreasing function
chi_epsilon(s) with values in [0,1], equal to one for s<=0 and
zero for s>=epsilon. Use the receiver acceptance probability

    A_i(t,x,W)=chi_epsilon(K_i^T(t,x,W)-e_i(t,T)).       (MCF8)

Whenever A_i>0 its receiving cost is at most e_i+epsilon.
The smoothing tolerance avoids division by a vanishing e_i and
makes the fixed-prefix source maps Lipschitz. It is a deterministic
parameter chosen before the native limit.

Use the exact RWB current disintegration pi_i^f of the receiver
(X,W) at raw focal output f. Put

    a_i(f)=int A_i(t,x,W) dpi_i^f(x,W).

Accept the coupled two-color pair only if both independent
acceptance tests pass. Its actual receiving-g marginal is

    g(W)B_i^acc(dx,dW)
      =beta int mu_i(dx,dv)C_tau(W-v)r_i(F)lambda(F)
                                   A_i(t,x,W)a_(1-i)(F)dW. (MCF9)

The two raw focal source vectors are identical:

    beta a_post(f)lambda(f)a_0(f)a_1(f)df.

Let

    T_acc=int a_post lambda a_0 a_1,
    T_rej=T_chi-T_acc>=0.                             (MCF10)

Both weighted birth masses equal beta T_acc. Their exact costs
satisfy, separately for each color,

    int g(W)K_i^T(t,x,W)dB_i^acc
                           <=beta T_acc(e_i+epsilon). (MCF11)

This is an actual source bound on the original future potential.
It has no assumption on the sign of a posterior covariance.

## 4. The actual conservative physical evolution

Take beta=4/(m_tau tau), and set

    delta=2 beta T_acc/P,
    c_i=P_i^(-1)int L_qg dM_i.

Evolve

    partial_t M_i=A_q^*M_i+B_i^acc-delta M_i-c_i M_i.   (MCF12)

As before, the c_i term is an explicit uniform birth or death
depending on its sign. It is bounded by C_g. The same original
q acts between these events, and all source velocities remain
present. Taking the g integral proves P_i'=0 exactly.

For each fixed positive prefix and epsilon>0, MCF4 and the
Lipschitz gate give the positive mild weighted-variation
construction used in CBR/CRR. Conditional source denominators
use their zero-color conventions. In the positive cone the
products of bounded conditional moments with a_post lambda
have the same homogeneous Lipschitz bounds as the RWB source.
This is an actual physical population, not a fixed-output Doob
family. It may depend on T_hor, alpha, M, and epsilon.

RWB's critical mean intensity remains valid after acceptance:

    2 beta T_acc<=2 beta T_chi<=C P/(tau z),
    int_(t_0)^(t_f) beta T_acc dt
                                  <=C P log(M/z_0).  (MCF13)

## 5. Exact cost cancellation yields the complete fine budget

Pair MCF12 with g K_i^T using MCF5, or use their finite-prefix
Duhamel identities. The uniform main death subtracts
delta E_i=beta T_acc e_i. Therefore MCF11 gives

    dE_i/dt
       <=-int b_i^T dmu_i/tau
                    -c_i E_i+epsilon beta T_acc
       <=-int b_i^T dmu_i/tau
                    +C_g E_i+epsilon beta T_acc.      (MCF14)

The current mean e_i cancels EXACTLY. No bound of the type
birth cost<=C times old mean, with C>1, is substituted.
Multiply by exp(-C_g(t-t_0)), integrate, and use E_i(t_f)=0
(or simply its nonnegativity). This proves

    int_(t_0)^(t_f) sum_i int b_i^T dmu_i dt/tau
       <=C {sum_i E_i(t_0,T)
                         +epsilon P log(M/z_0)}.     (MCF15)

Choose, for example,

    epsilon_M=[1+log(M/z_min)]^(-1),                   (MCF16)

where 0<z_min<=z_0(T) for all horizons. This choice is fixed with
the prefix. Integrating over T, using MCF6, and changing
dt/tau=dz then gives the UNIFORM complete native fine bound

    int_J int_(z_0(T))^M R_new(T,z) dz dT<=C.           (MCF17)

All constants are independent of alpha and M in the native fine
range, after the original fixed-prefix residual has been removed.
There is no alpha-power loss: the original linear theta budget
was converted to MCF6 before changing the law. There is also no
illicit new-population layer cake: MCF14--15 transfer an already
defined original-q potential by actual source/death work.

The displacement part of MCF1 is included throughout. Thus MCF17
does not rely on a missing new-population moment bound. If a
smaller tolerance is useful, epsilon_M can instead be chosen so
that epsilon_M log M tends to zero; the same proof applies.

## 6. Current benefit and the one remaining rejection term

Fresh reference postprocessing keeps the accepted source colors
equal, and their main uniform deaths retain the exact CRR gain

    S_acc-S_death
       >=(beta m_tau T_acc/2)[1-4R/(m_tau P)].          (MCF18)

In the low-risk region R<=m_-P/8 and with the displayed beta,
this pays T_acc/tau. The full physical current is consequently

    R'_tau<=C R+R/(tau z)-c_L L_a/(tau z)
                    -c_sm D_sm-c_lg R_lg+T_rej/tau.   (MCF19)

The accepted source is paid and its full fine budget is now
proved. The rejected reaction T_rej is NOT paid. Its exact
definition is MCF10, with the actual cost-dependent selectors
in MCF8--9. In particular neither the mean event bound nor
MCF17 implies a small value of

    int_J int z T_rej(t,T) dt/tau dT.                 (MCF20)

If an appropriate native-vanishing bound on MCF20 were proved,
with the actual entry/coarse faces in the low-risk comparison,
the c/z barrier and MCF17 would contradict each other on long
prefixes. The construction here does not establish that bound.
It also does not infer that a positive fraction of all candidate
pairs passes the gate. The accepted source may be small.

## 7. Scope and provenance

This is a direct sharp-decoder fine conversion for a specified
cost-gated replacement family. The cost is the same original-q
future value at parents and receivers, and is fixed before its
present-state feedback use. The immutable bit, original spatial
source position, full physical tails, and full displacement cost
are retained. No native Hi>=present theta error assertion is made.

Exact inputs: CRR `746615eb0613fe12b861fc2901f33e0bea924a6e`;
RWB `f1dcea6c868fc8876b22889db10fe117d922fe9a`;
PBF `c65ed5b181a2645abd1972f3d22c02e31f07d820`;
LFB v2 `c70dd6a3dca90da8b3718f11048982872a779bbe`;
and the original classifier/moment inputs bound by those notes.

Provenance: /root requested an actual fine conversion after the
conservative source construction. PBF supplied the exact future
fine-cost potential. The mean-adaptive paired gate, exact uniform
death cancellation, and inclusion of the complete displacement
cost were derived here. MCF17 is a positive auxiliary result;
MCF20 remains a mathematical obligation, not a resolved target.
