# A single global birth constraint pays fixed-height killing

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **BHK34**.
Status: exact replacement of FHK's mean-height sink payment by one
global full-birth constraint. It leaves a single source multiplier
and a fixed positive-age native current gate. It does not prove the
remaining constrained-current lower bound.

Complete inputs read: GBC34 **b349493d309a996f9d8be89564b88637489ceec6**
and audit **852ee381b96e781f94565d4534aaff6d4781abf3**; FHK34
**7b81965cc5ec5ba73192298b41fda9f6c459033a** and audit
**a1eb55f2016535dd18cffdc149b28dcdc77ee1bc**; CAS34
**7fc8fd2c0988f014e338f2f917caa5243e9ae024** and audit
**51b1f6fac9e9479fb041890a1f892f8040aa9ac6**; literal ZBU32
**13364903477669cc33c67f721b252a011b191c57**.

## B1. Fixed fields, literal stop, and ONE source constraint

Fix a structural height threshold M0>=max(1,c0) and the same literal
nonnegative fields H_i as FHK. Their full receiving values satisfy

    H_0+H_1>=L_alpha,        L_alpha>=c_*/alpha.     (B1)

Use the capped inverse power

    G(H)=(1+theta rho_M(H))^(-p),
    rho_M(H)=M H/(M+H),  M=alpha^(-K), K>1,
    0<p<=1,             g_i=G(H_i).                (B2)

Each labelled cohort is stopped at

    tau_I=tau_box wedge inf{t:H_I(t,Z_t)>=M0}.       (B3)

The true crossing receiver is retained. At a continuous crossing
the own height equals M0; at a jump it can overshoot by any amount.

Declare only GBC's birth constraint on this actual live flow:

    A_B=-int_0^T_* int M_t(dz)
          [G'(H_0)-G'(H_1)] L_(q-k)W_j/alpha dt
                                    <=d_B.         (B4)

Here the difference is on the controlled annulus and its original
exterior debt is retained before the j limit. There is NO global
own-height constraint in this construction. The coefficient in B4
is a deterministic function of the fixed native fields, independent
of the current posterior.

The scalar GST/GBC penalty and FHK's componentwise killed baseline
give a fixed-stage actual law for the chosen fixed-band objective.
The two-vector argument is more than is needed: a single nonnegative
multiplier suffices. Freezing the deterministic flow and multiplier
gives one state-only row. The height-killed cohorts are analysis
subpopulations of that physical law, not a claimed common
conservative pair after stopping.

## B2. Keep the terminal deficit and birth in the SAME budget

Let

    S_stop=g_0(T_* wedge tau_I,Z_(T_* wedge tau_I))
                         +g_1(T_* wedge tau_I,Z_(T_* wedge tau_I)),
    B_tot=E int_0^(T_* wedge tau_I)
                 sum_i int q D_G(H_i',H_i)nu dt.

The actual chain rule and B4 imply

    E S_stop >= E S_initial
           -2p theta(A+epsilon_j/alpha)T_* +B_tot-d_B.   (B5)

The original positive birth is the full D_G, including cap
concavity. It includes the height-killing jump. The global sum
bound at every receiving point gives

    S_stop<=1+epsilon_alpha,       epsilon_alpha=C_theta alpha^p,
    E S_initial>=1-o_j(1).                         (B6)

Therefore the sharper consequence, before discarding a term, is

    E[(1-S_stop)_+] +B_tot
       <=2p theta(A+epsilon_j/alpha)T_*+d_B
                                      +epsilon_alpha+o_j(1). (B7)

Indeed E(1-S_stop)+B_tot has this bound without epsilon_alpha,
and the negative part of 1-S_stop is at most epsilon_alpha.
This is ONE joint budget, not two separate reserves.

## B3. Every own-height exit spends deficit or its crossing birth

Put

    d0=1-G(M0)>0.

For all sufficiently small alpha at fixed M0, require

    M>=M0, alpha M0<=c_*/4,
    C_theta alpha^p<=d0/2,
    p/alpha>=C_(M0,theta,c_*).                     (B8)

At an own-height exit write x=H_I(tau_I-), y=H_I(tau_I).
Then x<=M0 and y>=M0. There are two cases.

If y<=L_alpha/2, B1 gives the opposite receiving height at least
L_alpha/2. Hence

    1-S_stop>=1-G(M0)-G(L_alpha/2)>=d0/2.           (B9)

This includes every continuous own-height crossing.

If y>L_alpha/2, it must be a jump for sufficiently small alpha.
On the pre-exit range 0<=x<=M0,

    -G'(x)
       =p theta rho_M'(x)(1+theta rho_M(x))^(-p-1)
       >=p theta/[4(1+theta M0)^2]=c_(M0,theta)p.   (B10)

Consequently its ACTUAL own crossing birth obeys

    D_G(y,x)>=-1+c_(M0,theta)p(L_alpha/2-M0)
                                                   >=1>=d0/2, (B11)

after the last condition in B8 is made quantitative. No receiving
height was capped at M0; the full linear source secant is essential
in B11.

Let B_cross denote the sum of the full G-births at the own-height
killing jump, zero for a continuous crossing or a pure box exit.
Then the pathwise alternative proves

    (d0/2)1_(tau_height<=T_* wedge tau_box)
                       <=(1-S_stop)_+ +B_cross.     (B12)

Since B_cross is at most the total nonnegative jump birth on the
stopped path, its expectation is at most B_tot. Combining B7 and
B12 gives

    P(tau_height<=T_* wedge tau_box)
       <=(2/d0)[2p theta(A+epsilon_j/alpha)T_*+d_B
                                      +epsilon_alpha+o_j(1)]. (B13)

This is an unconditional stopped-law statement. It asserts no
conditional source estimate or independent post-killing law.

## B4. A fixed structural threshold pays the sink

Take p->0, alpha^p=o(p), and d_B=o(p), with j sent to infinity
FIRST at every fixed native parameter tuple. For example
p=c log(log(1/alpha))/log(1/alpha) with any fixed c>1 satisfies
alpha^p=o(p). The finite cap still has M=alpha^-K.

At fixed M0,

    d0/p -> log(1+theta M0).

Thus B13 gives

    limsup_(alpha->0) limsup_j P(tau_height<=T_*)
                  <=C theta A T_*/log(1+theta M0), (B14)

with the separate true-box exit tending to zero j-first. More
generally d_B=D p contributes the real extra price
C D/log(1+theta M0).

Let c_init>0 be FHK's fixed initial observer-strip mass, and let H
be the upper observation age. Choose M0 once so that the right
side of H times B14 is below c_init/8. This may require a very
large structural M0, but it is independent of alpha and p.
The bounded quadratic first variations then pay the entire
cohort-dependent height sink.

The choice does NOT compare 1/log M0 with exp(-C M0). The initial
face is fixed before M0 is selected. Exactly as in FHK, once M0
is fixed, all surviving sources have H_I<M0; the native pair
barrier supplies their fixed phase gap and

    M_obs(t,h)<=C_(M0)[h+h^(1+sigma)].

One may now choose a fixed h0>0 so that the negative complete
current below h0 costs less than c_init/8. The forced negative
current therefore remains on h0<h<H-zeta t, for a law whose
objective was declared on that same fixed band before selection.

The order is: choose observer/time geometry; choose M0 from B14;
choose h0 from the deterministic fine estimate; declare the
one-birth-constraint fixed-band law; take its finite-stage
penalty/cutoff limits; then take alpha->0. The proof's fine
epsilon->0 does not change that law.

## B5. Resources available on this one-constraint law

B7 gives B_tot=O(p)+o(p). On every live source H_I<M0, so

    sum_i int|g_i-1_(I=i)|dM_t
                           <=C p theta M0+C alpha^p.

CAS's complete all-mark action freezing and fixed-band passive
current passage therefore apply on this law without a second
mean-height multiplier. The actual-subrow versus original-PDE
source convention remains as stated in CAS C13 until it is
separately estimated.

No normalized mean-height occupation bound is claimed. It is not
needed for this fixed-core wedge gate: the sink is paid by B7 and
the live height bound is deterministic.

The resulting exact scalar constrained dual has only the
nonnegative multiplier of B4. The unconstrained PYF selector is
still not automatically feasible for B4. Establishing a favourable
fixed-band lower bound with that one source constraint is the
remaining substantive obligation.


## B6. Match the structural feature temperature to the killing threshold

The fixed temperature may be chosen together with the fixed threshold,
before selecting the row. Take

    theta=1/M0.

Then d0/p tends to log 2, whereas the actual source debit in B7
is at most C p A T_*/M0. Consequently B14 improves to

    limsup_(alpha->0) limsup_j P(tau_height<=T_*)
                           <=C A T_*/M0.           (B15)

Thus a threshold of the same structural size as in FHK pays the
sink; an exponentially larger threshold from fixing theta=1 is
unnecessary. Choose M0 large enough for H times B15 to lie below
c_init/8, set theta=1/M0, then choose h0 and the law in the same
order as B4. All constants depending on M0 and theta are now fixed
before alpha,p and the classical approximations vary.

If a positive allowance is retained, its actual extra price is
C d_B/p because d0~p log 2. In particular d_B=o(p) is harmless;
an allowance D p does not acquire the additional factor 1/M0.
The natural exposed multiplier scale in the normalized core
coefficient is p tau_B/M0. This is still a genuine global source
multiplier, not a proof that the favourable unconstrained Young
row satisfies the constraint.
