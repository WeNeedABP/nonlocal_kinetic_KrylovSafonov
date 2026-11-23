# HAT35 — Tight height activity and the normalized vertical generator

20 November 2026. Author: /root/duality_alternative.
**Finite-stage activity-tail theorem and normalized-characteristic closure
lemma; independent audit requested.** The unrestricted target is open.

Inputs: the actual source/target identities and legal exhaustion of HMC35,
alternative_height_moment_current_and_stopping_budget.md,
71b4c8b63ac6e978b3a0ada7558c23f3e35d3d7d; and the single-height-clock
identities in HCL35,
envelope_concave_height_mixed_features_and_single_clock.md.
The Kurtz--Stockbridge application is being written separately by
/root/original_law. This note does not assume that a singular control
measure is automatically local to an individual particle state.

## A1. Source data, activity, and exact coordinate assumptions

Use F_n>=0, P_n F_n<=A, A>=0, actual source probabilities mu_n,
and ORIGINAL rows lambda<=k_n<=Lambda, even in the physical mark w.
Let

    c_n=F_n/(1+F_n),
    S_(n,R)=A-P_n phi_R(F_n)>=0,
    phi_R(h)=Rh/(R+h),       S_n=S_(n,1).              (A1)

Retain the exact targets for phi_R(F_n), every fixed integer R>=1,
and the physical-height mixed tests used below. Their mismatch from
actual source moments tends to zero in L1 of the time supremum at
each fixed coordinate. This is HMC H4, or the corresponding HCL
penalty diagonal. All time integrals carry the genuine live source
indicator; true exit values are retained before freezing.

Assume, with Q_h=H_0+AT,

    limsup_n E int_0^T <mu_n,S_(n,R)>dt<=Q_h
                                                   (fixed R), (A2)

and physical/height probability tightness from FMC/HMC. Define the
EXPECTED activity measure

    Pi_n(dt,da,dh)
       =E[1_live (1+S_n(t,a)) mu_n(t,da)dt
                                      delta_(F_n(t,a))(dh)]. (A3)

It has bounded mass T+Q_h+o_n. Claims below are about this expected
measure. They do not assert pathwise uniform densities or conditional
control compactness. Random-measure tightness follows from expected
tail bounds by Markov when needed, but retaining the common-noise
filtration is an additional choice.

## A2. Physical infinity is paid by an actual mixed target

Fix a smooth chi on R^(2d), 0<=chi<=1, chi=1 on B_1 and chi=0
outside B_2. On the finite strip [0,T] set

    L_t(x,v)=(x-tv,v),
    chi_L(t,a)=chi(L_t a/L),       a_L=1-chi_L.        (A4)

The material derivative vanishes EXACTLY:

    (partial_t+v.grad_x)chi_L=0.                     (A5)

The original row bounds and increment evenness give, globally,

    |L_(k_n)chi_L|+Gamma_(k_n)chi_L
                                  <=C_T L^(-sigma). (A6)

Indeed a physical mark changes L_t a by (-tw,w). The paired
second difference and the square of the first difference are bounded
by C_T min(|w|^2/L^2,1); integration against the COMPLETE stable
measure gives A6. No far receiver is dropped.

Include the target for chi_L c_n for each fixed integer L, together
with that for c_n. Their difference is the exact target for the
NONNEGATIVE actual source moment <mu_n,a_L c_n>. One may equivalently
approximate the time-dependent chi_L in the fixed physical graph
core: on [0,T] it has compact physical support, and the product
generator approximation is controlled by 1+S_n as in HCL H11.
The exact coordinate or this graph-norm argument is required.

The full source product rule is

    P_n(a_L c_n)
        =a_L(A-S_n)+c_n L_(k_n)a_L
                                  +Gamma_(k_n)(a_L,c_n). (A7)

Taking its actual target expectation, using the nonnegative source
moment at the true terminal state, and applying Cauchy--Schwarz gives

    E int_0^T <mu_n,a_L S_n>dt
       <=E<mu_n(0),a_L c_n>
          +A E int_0^T<mu_n,a_L>dt
          +C_T T L^(-sigma)
          +C_T L^(-sigma/2)
                 sqrt(T E int_0^T<mu_n,S_n>dt)
          +o_n(1).                                  (A8)

Here Gamma c_n<=S_n is the literal original source inequality.
The error o_n(1) is for fixed L and comes only from the paid target
mismatch and declared finite-stage errors.

The right side tends to zero after n tends to infinity and then
L tends to infinity: c_n<=1 makes the entrance term a physical
probability tail, the ordinary occupation is physically tight, and
A2 pays the cross term. Since a_L=1 outside |L_t a|<2L,

    lim_(L->infty) limsup_n
         Pi_n{|L_t a|>=2L}=0.                         (A9)

Thus the HEIGHT ACTIVITY, not only the ordinary source probability,
is tight in physical phase. At a fixed bounded point entrance the
initial term in A8 is exactly zero for all sufficiently large L.
The same argument works up to any honest bounded stop for which
the moment/source hypotheses hold.

## A3. Source height infinity is also excluded

Write B_F=A-P_n F_n>=0. The exact decomposition is

    S_(n,R)=A(1-phi_R'(h))+phi_R'(h)B_F
                                      +int D_R(h,h')k_n nu, (A10)

where D_R is HMC's nonnegative rational concavity defect.
For h>=R>=1 and EVERY receiving height h'>=0,

    phi_R'(h)/phi_1'(h)
       =R^2(1+h)^2/(R+h)^2 >=R^2/4,

    D_R(h,h')/D_1(h,h')
       =R^2(1+h)^2/(R+h)^2 * (1+h')/(R+h')
                                            >=R/4.  (A11)

The second inequality is read directly by continuity when D_1=0.
Since the A terms are nonnegative and 1-phi_1'<=1, A10--A11 imply

    1_(h>=R) S_n
       <=1_(h>=R) A+(4/R) S_(n,R).                  (A12)

Therefore

    limsup_n Pi_n{h>=R}
       <=(1+A)limsup_n E int_0^T mu_n{F_n>=R}dt
                                             +4Q_h/R. (A13)

The source first-height bound, or the fixed-R truncated moment
estimate before sending R upward, makes the first term O(1/R).
In particular

    lim_(R->infty) limsup_n Pi_n{h>=R}=0.              (A14)

The limit order matters: first fix R and include its actual target,
then make its mismatch small, and only afterward increase R.
No estimate uniform in all coordinate weights at a finite stage
is assumed. A9 and A14 give joint tightness of the finite activity
measures on physical phase times FINITE height.

This removes both a phase-infinity and a source-height-infinity
activity defect. Activity may still concentrate in time or on
ordinary-source-null sets with finite phase and finite height.

## A4. The exact normalized extended generator

Compactify the height only:

    r=c_n=F_n/(1+F_n) in [0,1),
    q_n=1/(1+S_n),       b_n=q_n P_n r
                             =(A+1)q_n-1.             (A15)

At a source a=(x,v), the original joint jump is (w,zeta), where

    zeta=r_receiver-r in [-r,1-r].

Its normalized measure is

    J_n(dw,dzeta)=q_n k_n(a,w)nu(dw)
                         delta_(r_receiver-r)(dzeta). (A16)

Choose a smooth radial even chi_0(w), equal to one near zero and
zero outside a fixed ball. Use the NONRADIAL joint truncation

    H(w,zeta)=(chi_0(w)w,zeta)                         (A17)

on |zeta|<=1, extended boundedly and smoothly outside that strip.
This is a legitimate bounded continuous Levy truncation: it equals
the joint increment in a neighborhood of zero. It need not vanish
for large physical w. Changing the original physical symmetric
truncation to chi_0 changes its drift by a finite integral of an odd
function against the even original row, hence by zero. Compensating
height zeta on all physical marks is legitimate: the far physical
mark mass is finite and |zeta|<=1.

For a smooth test Phi(x,v,r), the exact normalized generator is

    C_n Phi
       =q_n v.grad_x Phi+b_n partial_r Phi
        +int [Phi(x,v+w,r+zeta)-Phi(x,v,r)
             -chi_0(w)w.grad_v Phi-zeta partial_r Phi] J_n.
                                                               (A18)

There is no hidden joint-truncation drift correction in A18.
The drift b_n already includes the FULL original height generator,
not merely its material derivative. The formula follows by applying
the original chain rule to Phi(a,r_n(t,a)).

The normalized source bounds are

    integral zeta^2 J_n <= q_n S_n=1-q_n,
    J_n(dw,R)=q_n k_n(w)nu(dw)  for w!=0,              (A19)

and for every fixed R>=1,

    C_n f_R(r)<=A q_n,
    f_R(r)=Rr/[R-(R-1)r]=phi_R(h(r)).                  (A20)

Each f_R has a smooth bounded extension from [0,1] for testing A20;
all actual source and receiving heights lie in that interval.
For finite R the extension does not alter the formula.

## A5. Closure retains a positive Levy generator and only vertical defects

Consider any convergent sequence of finite source states with
r_n->r<1, q_n->q, and normalized generators A18. Extract the original
rows weak-star in their fixed even ellipticity interval. The bounds

    int min(|w|^2,1) J_n <=C,
    int zeta^2 J_n<=1,
    J_n{|w|>L}<=C L^(-sigma),                         (A21)

give compactness of joint Levy characteristics, with a possible
small-jump diffusion limit. This can be checked directly: extract
the measures outside each joint ball of radius delta; Taylor-expand
inside that ball; retain the limiting small-jump covariance; then
let delta decrease. The continuous bounded truncation A17 makes
the drift convention consistent throughout this passage.

The physical small-jump covariance is uniformly vanishing:

    int_(|w|<delta) |w|^2 J_n <=C delta^(2-sigma).     (A22)

Every mixed physical-height covariance on a shrinking joint ball is
at most the square root of A22 times int zeta^2 J_n. It also vanishes.
Consequently the only possible new diffusion coefficient is a
nonnegative VERTICAL coefficient a_rr. The limiting generator is

    C Phi=q v.grad_x Phi+[(A+1)q-1]partial_r Phi
        +(a_rr/2)partial_rr Phi
        +int [Phi(a+(0,w),r+zeta)-Phi(a,r)
              -chi_0(w)w.grad_v Phi-zeta partial_r Phi] J. (A23)

Here J may additionally charge w=0,zeta!=0. Those are vertical
height jumps, not physical velocity jumps. The bound is

    a_rr+int zeta^2 J<=1-q,                            (A24)

and on every physical annulus w!=0 the marginal is exactly
q k(w)nu(dw), with k still even and between lambda and Lambda.
The original receiving constraint r+zeta in [0,1] is closed.

The tail bound in A21 also controls the nonvanishing height component
of the truncation at large physical w. No first physical velocity
moment is needed anywhere in A18--A24.

For fixed frozen control (q,b,a_rr,J), A23 is the generator of an
affine kinetic Levy process on the ambient Euclidean state space.
It satisfies the positive maximum principle and is a pre-generator.
Use the AMBIENT real height coordinate for this assertion; source
and receiving admissibility in [0,1] are separate closed constraints.
It would be incorrect to infer the pre-generator property on a
half-line merely from a formal negative drift at its endpoint.

At q=0 all physical jump marginals disappear, physical transport
vanishes, and the limiting operator B is entirely vertical:

    B psi(x,v)=0   for every physical test psi.        (A25)

Its height drift is -1 in convention A17, and it may have vertical
diffusion and compensated vertical jumps. Thus it is not in general
a deterministic downward translation.

The inequalities A20 pass to the limit for every fixed R, since
their smooth bounded test extensions are compatible with Levy
triplet convergence:

    C f_R<=Aq;       in particular B f_R<=0 at q=0.   (A26)

These inequalities, rather than a claim that every vertical jump
is downward, are the correct favorable height structure.

## A6. No jump directly to infinite height from a finite-height source

There is a useful additional closed constraint. At a finite source
r<1, suppose J assigned mass m>0 to zeta=1-r. Then f_R(r+zeta)=R,
while f_R(r), f_R'(r), and f_R''(r) stay bounded as R increases.

For R>=1, f_R is increasing and convex on [0,1]. In the height-only
generator, its compensated jump integrand

    f_R(r+zeta)-f_R(r)-zeta f_R'(r)

is nonnegative for every admitted receiving height. The diffusion
term is nonnegative too. The drift contribution is bounded below
uniformly in R at this fixed r<1. Consequently C f_R would tend
to +infinity as R tends to infinity, contradicting A26.
Therefore

    J{r+zeta=1}=0 whenever r<1.                       (A27)

This argument concerns the limiting ORIGINAL/vertical receiving
kernel from a finite source. It does not alone exclude a continuous
height path reaching r=1; that stronger exclusion follows only if
one constructs a particle law with the all-R supermartingale
budgets and then applies optional sampling. A14 already excludes
source activity mass at r=1.

## A7. Relation to the singular superposition interface

For this step attach q_n and the actual normalized characteristic
control to Pi_n before taking its subsequence. Pi below denotes that
MARKED activity measure, not only the marginal in A3. Because q_n Pi_n
has exactly the ordinary source occupation as its state/time marginal,
the expected limiting measures satisfy

    q Pi = rho_t(da,dr)dt.                            (A28)

Thus q>0 controls can be read as ordinary generators C/q, whose
physical marginal is an original stable kinetic row. The q=0 part
is a finite singular activity with a purely vertical generator B.
Its cost need not be absolutely continuous in physical time.
A9 and A14 ensure the activity has finite physical and height source
coordinates, so there is no lost source at an artificial boundary.

For compact smooth physical psi and smooth bounded height f,
the normalized core test psi f has |C(psi f)|<=C_(psi,f),
using the original product bounds and the bounded normalized
height drift/variance. This is the per-test domination needed for
a control-space formulation. It does not require E|V|<infinity
when sigma<=1.

Kurtz--Stockbridge's singular forward-equation framework allows
such a separate activity measure. Its additional hypotheses and
the actual core equation must still be verified. Their relaxed
singular control measure is not automatically local to the particle
state. The two properties that can be used without that extra
locality are A25 (no physical singular action) and A26 (a favorable
height action). An exact identification of singular height marks
with physical jump receivers would require more.

The mathematically new estimate in this note is the activity
tightness A8--A14. The normalized generator calculations state the
precise closure structure needed by the separate superposition
argument and preserve all possible vertical noise.
