# Full exit heights pay receivers on the entire operational occupation

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **TAR35**.
Status: **proved full-tail compensation corollary; independent audit requested**.

The original unbounded exit-height ledger of HSC35 has a useful
consequence that does not require a sampled-to-continuous energy
comparison. It pays a prescribed common receiving velocity on the
ENTIRE operational occupation, including frozen-calendar auxiliary
time. The receiver is chosen outside the actual velocity guard, so
each such jump is a true terminal jump whose full height is already
paid. This gives a native logarithmic spatial comparison for these
literal operational measures. With the inherited asynchronous sharp
modulus, it also passes to arbitrary weak limits without a false
same-calendar coupling approximation.

It does not give a positive lower overlap or a receiving trace at a
selected spatial crossing time.

## 1. Exact law and exit assumptions

Use HSC35,
`contact_full_height_stable_obstacle_and_natural_clock.md`, frozen
`0e8249ad3d1424af7cec8284c31d0acd452aa368`, audited at
`395a0b5dd3c73faa00e961fa54b896e65350b6ad`.
NHC35 (`contact_native_full_height_clock_instantiation.md`) supplies
its original native fields and structural constants. The argument
below first states its literal finite-law premises.

Let u denote OPERATIONAL time and let tau be the actual terminal
operational time. Calendar time t_u and position X_u are continuous;
on physical pieces dt/du=1 and dX/du=V, while on auxiliary pieces
both t and X are frozen. Every preterminal velocity satisfies
|V_(u-)|<2R, calendar time lies in [0,T], and |X_u|<R.

The actual velocity jump compensator at every operational time has
the full density

    a_u(w)|w|^(-d-sigma) dw du,       a_u(w)>=lambda_*>0.       (TA1)

The upper bound, increment evenness, and the finite-row construction
are supplied by HSC/NHC, but only the LOWER bound is used in the
compensation step below. The original full height is nonnegative at
every receiver and obeys the actual terminal estimate

    E F(t_tau,X_tau,V_tau)<=K,       E tau<=C_clock<infinity.    (TA2)

All velocity receivers outside |v|<2R terminate the ENTIRE law, whether
they occur on a physical or an auxiliary interval. This is exactly
the HSC outer auxiliary guard and the stronger physical guard. The
terminal value in TA2 is the actual unbounded original F value, not
a clipped feature or a cemetery value.

Define the finite operational phase occupation by

    mu(dt,dx,dv)=E int_0^tau delta_(t_u,X_u,V_(u-))(dt,dx,dv) du,
    m(dt,dx)=int mu(dt,dx,dv).                                  (TA3)

Thus m contains BOTH physical occupation and paused auxiliary
occupation, with its literal calendar times. In particular it can
have calendar-time atoms. No observation-endpoint measure replaces
this continuous operational occupation.

## 2. A terminal receiving ball and the exact compensation inequality

Choose a fixed ball U=B_1(u_*) with

    |u_*|=4R+4,       L=4R+5.

Then |u|>2R on U, and |u-v|<=L+2R for u in U and every live v.
Every actual jump with postvelocity in U is a true terminal jump.
There can consequently be at most one such jump before or at tau.
For its nonnegative original reward,

    sum_(s<=tau) 1_(V_s in U) F(t_s,X_s,V_s)
                       <=F(t_tau,X_tau,V_tau).                 (TA4)

The sum is over actual velocity jumps from preterminal sources. If
termination occurs by another exit, or continuously, the sum is zero.
This convention includes the actual terminal jump; it is not a sum
over s<tau that would omit the relevant receiver.

The compensation formula for a nonnegative predictable mark
integrand, first truncated and then by monotone convergence, gives

    E int_0^tau int_U F(t_s,X_s,u)
                  a_s(u-V_(s-)) |u-V_(s-)|^(-d-sigma) du ds
       =E sum_(s<=tau) 1_(V_s in U) F(t_s,X_s,V_s)
       <=K.                                                     (TA5)

Calendar time and position have no jumps, so the receiving F in the
integrand is evaluated at their actual predictable values. The
preterminal stochastic interval includes the jump at tau in the
usual compensated counting identity. No source equation is used
on paused auxiliary time.

By TA1 and the fixed velocity bounds,

    int m(dt,dx) int_U F(t,x,u) du
       <= ((L+2R)^(d+sigma)/lambda_*) K.                         (TA6)

In terms of the probability density psi_U=1_U/|U|, put

    C_R=(L+2R)^(d+sigma)/(lambda_* |U|).

Then the common-velocity receiver measure satisfies

    int m(dt,dx) int psi_U(u) F(t,x,u) du<=C_R K.                 (TA7)

This is an UNSCALED first-height estimate. Its constant does not
contain the height guard H, the physical mesh count, the auxiliary
observation length, or a native derivative. It does retain the fixed
source/velocity radius R. The full original tail is essential: there
would be no such terminal receiver if it had been truncated away.

More generally the same proof applies to any prescribed bounded
receiving density supported in a fixed bounded set outside the
outer velocity guard, with its explicit lower-channel constant.

## 3. Native same-calendar logarithmic comparison

Apply TA7 separately to the two NHC original fields
F_(0,alpha,j), F_(1,alpha,j), with their own actual policies and
occupations m_0,m_1. They need not share an auxiliary Markov policy.
Use the same R and receiver ball U. Their terminal budgets are K_0,K_1.

On each fixed relevant receiver box, ZBU gives

    F_i=[i+(1-2i)W_j+B_i+E_j]/alpha,
    B_i>=-c_0 alpha,             E_j>=0,                         (TA8)

and W_j approximates the exact native W with error at most delta_j.
The exact coefficient-one same-time modulus is the one in BSS35/SCM35.
Hence at a common calendar time and the SAME receiving velocity u,

    Phi_alpha(|x-y|^(1/(1+sigma)))
       <=F_0(t,x,u)+F_1(t,y,u)+2c_0+2delta_j/alpha,              (TA9)
    Phi_alpha(r)=(1-r^alpha)_+/alpha,
    Phi_alpha(0)=1/alpha.

Let pi be any finite nonnegative subcoupling of m_0,m_1 which retains
the same calendar time: its two marginals are dominated by m_i, and
its points have the form ((t,x),(t,y)). Give both receivers the same
independent u with density psi_U. Marginal domination, TA7, and TA9 give

    int Phi_alpha(|x-y|^(1/(1+sigma))) d pi
       <=C_R(K_0+K_1)+(2c_0+2delta_j/alpha) pi(total).            (TA10)

This holds for arbitrary subcouplings of the actual POOLED physical
and auxiliary spatial occupations. Neither a generic adjoint density
nor a source trace on a meeting surface appears in the proof.

For example let theta be any common submeasure of m_0 and m_1 and
put it on the exact spacetime diagonal in TA10. If
1-2c_0 alpha-2delta_j>0, then

    theta(total)<=alpha C_R(K_0+K_1)
                         /(1-2c_0 alpha-2delta_j).              (TA10a)

Thus even the PRELIMIT common mass of the pooled operational
spacetime projections is O(alpha), at the declared fixed radii.
This conclusion needs only the same-time native modulus.

## 4. An asynchronous version that legitimately passes to weak limits

A same-calendar condition cannot simply be imposed after taking weak
limits: different prelimit time atoms can converge to the same time.
TA10 alone does not justify approximation of every time-respecting
limiting coupling by time-respecting prelimit couplings.

For the native fields, MAP29 supplies the additional sharp spacetime
modulus on the fixed time strip,

    |W(t,x,v)-W(s,y,w)| <=(1+C_s alpha) d_ST^alpha,
    d_ST^8=|t-s|^(8/sigma)+|v-w|^8
        +|x-y-(t-s)(v+w)/2|^(8/(1+sigma)).                       (TA11)

Its exact source is
`research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`, with audit
`a58028c2d0efe333b45b133ed3beffce84c4996d`.

For a common receiving u in U define the continuous BASE comparison

    D_R((t,x),(s,y))
       = [|t-s|^(8/sigma)
           +(|x-y|+L|t-s|)^(8/(1+sigma))]^(1/8).                (TA12)

It vanishes exactly on the diagonal. It dominates d_ST for every
common receiver u in U. If d_ST<=1, TA8 and TA11 imply

    (1-d_ST^alpha)/alpha
       <=F_0(t,x,u)+F_1(s,y,u)+2c_0+C_s+2delta_j/alpha.

If D_R>1 the clipped cost below is zero; otherwise d_ST<=D_R<=1.
Thus, for every common receiver, and now at possibly DIFFERENT
calendar times,

    Phi_alpha(D_R)
       <=F_0(t,x,u)+F_1(s,y,u)+C_nat+2delta_j/alpha,
    C_nat=2c_0+C_s.                                             (TA13)

Consequently EVERY subcoupling pi of the actual spacetime base
measures, without a same-time restriction, obeys

    int Phi_alpha(D_R) d pi
       <=C_R(K_0+K_1)+(C_nat+2delta_j/alpha) pi(total).           (TA14)

Calendar time has not been erased: mismatched times enter the
explicit distance TA12. This distinction is what permits the
following weak-limit argument.

Suppose, at the fixed R,H,T, the classical/finite errors are first
removed at each fixed alpha, and then alpha tends to zero along a
subsequence. The operational clocks are uniformly integrable in
mass only to the extent stated by their uniform expectations; weak
compactness of the finite m_i on the compact base nevertheless follows
from their bounded masses. Write limiting measures m_i^* and let
K_i^* bound the limsup terminal budgets. Every finite subcoupling
pi^* of m_0^*,m_1^* can be approximated by subcouplings of the prelimit
measures, allowing negligible mass loss if needed. One may add a
cemetery point to make the masses equal, couple the weakly converging
marginals to their limits, and disintegrate against pi^*. No
time-diagonal restriction is demanded of those approximations.

For each M<infinity, min(Phi_alpha(r),M) converges uniformly for
r>=0 to min(log_+(1/r),M). The elementary bound

    0<=L-(1-exp(-alpha L))/alpha<=alpha M^2/2,  0<=L<=M,

and comparison with L=M for L>=M prove this uniform convergence.
Apply TA14 to these bounded costs, first pass the fixed-alpha stage
with delta_j/alpha tending to zero, then the native limit, and finally
let M increase. This yields

    int log_+(1/D_R) d pi^*
       <=C_R(K_0^*+K_1^*)+C_nat pi^*(total).                    (TA15)

In particular m_0^* and m_1^* have no nonzero common submeasure:
the diagonal subcoupling of any such submeasure would give infinite
left side. This is a rigorous mutual-singularity conclusion for the
limiting SPACETIME projections of the full operational occupations.
It is not a contradiction: the required positive common component
has not been proved.

## 5. Scope, relation to previous receivers, and remaining step

SAE35 pays bounded original annular squared increments on auxiliary
occupation after its explicit fixed-stage quadrature requirement.
TAR35 instead uses one fixed TRUE EXIT channel and the stronger
unbounded terminal-height resource. It needs no continuous auxiliary
source inequality, no finite receiver variance, and no convergence
of sampled squared increments. It does not claim the full tiny-mark
auxiliary energy.

ZLC32 (`d23872f480152c99aa8d4c422cbd7185b41868a7`), Section 6,
already gives logarithmic spatial comparisons from ordinary-time
receiving curvature. TA7 extends the available first-height receiver
measurement to the literal paused occupation by exploiting HSC's
actual full-tail exit values. The asynchronous passage in Section 4
keeps the calendar coordinate and its finite-stage chronology explicit.

NHC supplies scalar spatial crossings of completed bounded-height
paths. Such a crossing is still not a positive common component of
the operational spacetime occupations. A point or curve can have
zero measure for both occupations, and TA7 cannot be evaluated at
an arbitrary selected crossing time. The next obligation is to
derive positive operational spatial overlap, or another subcoupling
with logarithmic gain exceeding TA14/TA15, from these actual laws.
