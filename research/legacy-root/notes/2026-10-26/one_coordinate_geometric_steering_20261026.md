# All-dimensional near-meeting with one controlled coordinate and logarithmic entropy

Date: 2026-10-26. Author: `/root/crossing_geometry`.
Status: complete written auxiliary argument; author checked; independent review pending.
The exact unrestricted Holder target remains unresolved.

This strengthens `adaptive_geometric_steering_20261026.md`: only the low
coordinate is reset, supergeometric scales reduce total relative entropy
to O(1+log(1/l)), and the unchanged high coordinate keeps its original
O(delta) energy. It proves a uniform positive probability of full spatial
near-meeting after a fixed positive age. The required comparison of the
SAME actual observation records in space remains open.

## OCG1. Actual-law scope and reference pair

Fix d>=1 and sigma=2s in (0,2). Write c_d=|S^{d-1}|. The original
backward kinetic pair has X_i'=-V_i and velocity jump compensators

    k_i(r,w) dw dr,
    lambda |w|^(-d-sigma)<=k_i(r,w)<=Lambda |w|^(-d-sigma),
    k_i(r,w)=k_i(r,-w),    i=0,1.

For the PDE application these are the original kernels evaluated at
physical time t_star-r and the respective actual states. The reference P
is an independent pair before controls. All original kernels remain
active under the controlled laws. We assume a realization with the
usual compensated small-jump martingales; no existence or uniqueness
theorem for general measurable-kernel martingale problems is asserted.
The proof uses only predictable compensators and therefore also applies
to already-constructed approximating laws. OCG8 specifies microscopic
cutoff compatibility without hiding the PDE consistency interface.

Initially t_star>=1/2, |x_i|<=1/2, |v_i|<=1/2. Both paths are stopped
at their common first exit from |X_i|<3/4 or |V_i|<3/4, retaining the
exit-triggering jump, or at the deterministic endpoint below.

## OCG2. Structural constants and the fixed positive observation age

Set

    e=1/1024,    c=1/512,    beta=1/(2 sigma),
    C_base=Lambda c_d [2/sigma+8/(2-sigma)].

Choose the structural number r_0>0 so small that

    r_0<=1/520,
    r_0^beta<=1/4,
    65 C_base e^(-sigma) r_0<=1/16,
    64 C_base c^(-sigma) sqrt(r_0)<=1/16.             (OCG2.1)

For definiteness take the minimum of the four positive upper bounds
displayed by these inequalities. Assume |x_0-x_1|<=r_0/2. Define

    r_k=r_0^((1+beta)^k),    e_k=c r_k^beta,
    G=32 sum_{k=0}^infinity r_k,    T_star=65r_0.

Then r_{k+1}=r_k^(1+beta)<=r_k/4, e_k<=e/2, and

    32r_0<=G<=128r_0/3<64r_0,
    T_star<=1/8.

Let 0<l<=r_0/256 and let n be the least integer with r_n<=l/4.
Thus r_{n-1}>l/4. Set

    t_0=32 sum_{k=n}^infinity r_k,
    t_{k+1}=t_k+32r_k,    0<=k<n.

Then t_n=G exactly, for every l, and

    t_0<=128r_n/3<=32l/3<=r_0/24.

The pair initially follows the original laws until t_0. There are n
steering stages, each of length 32r_k. Final observation will occur on
[G,G+l/4], which is contained in [0,T_star]. Although the stages depend
on l, their endpoint G is fixed and positive.

## OCG3. Only coordinate 0 receives preliminary resets

Let H_k be the uniform probability density on B_{e_k}. In stage k use
the first interval [t_k,t_k+r_k] for at most one tagged reset of
coordinate 0 at constant total rate

    q_k=((k+5)log2)/r_k.

Its receiving density at time r is H_k(u-a_k(r)), with predictable
center

    b_k(r)=Pi_{B_{1/8}}((X_0(r)-X_1(r))/(t_{k+1}-r)),
    a_k(r)=Pi_{B_{2/3}}(V_1(r-)+b_k(r)).

Pi denotes radial projection onto the indicated closed ball. The
denominator is at least 31r_k on the reset window. After the first
tag disable this stage, and add no further reset before t_{k+1}.
All receiving velocities have norm <=2/3+e_k. The clipping ensures
this even on bad paths. There are at most n preliminary resets, none
to coordinate 1. Let R_l be this preliminary law through G+l/4.

All stage windows are deterministic and disjoint. Every fixed-l law
has finite n and finite bounded added rates. No original jump is
suppressed or conditioned away, and coordinate 1 keeps its original
generator under R_l and under the final controlled law.

## OCG4. A uniform event retaining every original noise component

For a threshold a>0, a pair over a deterministic interval of length D
has original-jump tail and martingale bounds

    E sum_i N_i^{>|a|} <=(2 Lambda c_d/sigma)D a^(-sigma),
    E|M_i^a(end)-M_i^a(start)|^2
                         <=Lambda c_d D a^(2-sigma)/(2-sigma).

Here M_i^a is the compensated original |w|<=a martingale, stopped at
the common domain/time stop; a stopping jump is retained. Increment
evenness cancels compensation drift on every symmetric annulus.
Doob's L2 inequality and a union bound show that the probability of
either an original jump larger than a, or one of the two martingales
moving by more than a from its interval-start value, is at most

    C_base D a^(-sigma).                             (OCG4.1)

Apply this first to [0,T_star] at threshold e. By OCG2.1, the global
good-noise event E_global has probability at least 15/16. On it,
coordinate 1, which never resets, satisfies |V_1|<=1/2+e. Coordinate
0 has norm <=1/2+e before its first reset, and after a reset to u has

    V_0(r)=u+M_0^e(r)-M_0^e(theta)

until its next reset. Thus |V_0|<=2/3+3e and

    |W|=|V_0-V_1|<=7/6+4e<2.

All velocities remain strictly below 3/4, while

    |X_i(r)|<=1/2+(2/3+3e)T_star<3/4.

Consequently domain exit is impossible on E_global. The same estimates
at a hypothetical first exit, including its jump, prove this assertion
without assuming beforehand that the process remains alive. Physical
time is positive since t_star-T_star>=3/8.

For each stage k, apply OCG4.1 on the whole [t_k,t_{k+1}] at threshold
e_k. Its bad-event probability is at most

    32 C_base r_k e_k^(-sigma)
                  =32 C_base c^(-sigma) sqrt(r_k),

because beta sigma=1/2. Since r_{k+1}<=r_k/4,
sum_k sqrt(r_k)<=2sqrt(r_0); OCG2.1 makes the union of all stage
bad-noise events have probability at most 1/16, independently of n.

Finally supply an independent rate-q_k clock on each assigned reset
window. The probability its window has no ring is 2^(-k-5), whose
sum over k is at most 1/16. On E_global the whole windows are alive,
so these rings are effective tags. Such clocks are one realization
of the added intensities; no independence from the noise events is
needed for the union bound.

Let E_good be E_global, all stage good-noise events, and all stage
clock successes together. Then

    R_l(E_good)>=13/16>=3/4.                         (OCG4.2)

The probability estimates concern the actual R_l law and its original
compensators. There is no free-flight replacement of original jumps.

## OCG5. Full-vector contraction and positive final success

On E_global the initial waiting time gives

    |Y(t_0)|<=r_0/2+2t_0<=7r_0/12<r_0,
    Y=X_0-X_1.

Suppose inductively that |Y(t_k)|<=r_k on E_good, and let theta be
the k-th stage's reset time, in [t_k,t_k+r_k]. Then

    |Y(theta)|<=r_k+2r_k=3r_k,
    |Y(theta)/(t_{k+1}-theta)|<=3/31<1/8.

The inner clipping in OCG3 is inactive. Also |V_1(theta-)|<=1/2+e,
so the outer center has norm <1/2+e+1/8<2/3 and the outer clipping
is inactive. Thus the actual reset is

    V_0(theta)=V_1(theta)+b+zeta,
    b=Y(theta)/(t_{k+1}-theta),    |zeta|<=e_k.

Original and added jumps are not simultaneous, so V_1(theta-)=V_1(theta)
at the reset almost surely. Between theta and t_{k+1} there are no
further tags. On the stage good-noise event there are no original
jumps larger than e_k, and each M_i^{e_k} stays within e_k of its
value at t_k. Hence its increment from theta has norm <=2e_k, and

    W(r)=b+E(r),    |E(r)|<=5e_k.

The actual backward transport identity yields

    Y(t_{k+1})=Y(theta)-b(t_{k+1}-theta)
                              -integral_theta^{t_{k+1}}E(r)dr,
    |Y(t_{k+1})|<=160r_k e_k
                     =(5/16)r_{k+1}<r_{k+1}.        (OCG5.1)

Induction gives |Y(G)|<=r_n<=l/4. Over [G,G+l/4], E_global gives
|W|<2, so |Y(r)|<=3l/4<l throughout this interval.

Now add only to coordinate 0, until its first final tag, the kernel

    j_final(r,u)=1_no_final_tag (kappa/l)
                 1_{G<=r<=G+l/4}1_{|Y(r)|<=l}H(u),

where H is a fixed bounded probability density in B_{1/2}. Stop and
record the first final tag, or stop unsuccessfully at the domain/time
endpoint. Call the law Q_l, and record its physical clock S and mark U.
The first-tag Cox formula is relative to the actual preliminary R_l law:

    Q_l(success)=E_{R_l}[1-exp(-A_l)],
    A_l=(kappa/l)integral_G^{G+l/4}1_alive1_{|Y(r)|<=l}dr.

On E_good, A_l=kappa/4. Therefore

    Q_l(success)>=(3/4)(1-exp(-kappa/4))=:c_*>0.      (OCG5.2)

The successful record (S,X_0(S),X_1(S),U) has the same physical clock,
exactly the same receiving velocity, and full Euclidean |X_0-X_1|<=l.
Its clock lies in [t_star-G-l/4,t_star-G], with G fixed and positive.
No second-moment bound or scalar-only crossing is used.

## OCG6. Logarithmic entropy, despite an increasing reset count

Before the stop, source velocities have norm <3/4 and all receiving
velocities have norm <=2/3+e<3/4. Thus |u-v|<3/2, and the stable
lower bound controls each added kernel by the original one. For a
structural C, its stage ratio satisfies

    M_k=sup(j_k/K_0)<=C q_k e_k^(-d)
                       <=C(k+5)r_k^(-1-beta d),

and the final stage ratio is at most C/l. Stages are sequential and
each tag occurs at most once, so the compatible marked entropy argument
of SRE1/BCE2 gives

    H(Q_l|P)<=sum_{k=0}^{n-1}log(1+M_k)+log(1+C/l).

Let A=log(1/r_0)>0. Then log(1/r_k)=A(1+beta)^k. Consequently

    sum_{k=0}^{n-1}log(1/r_k)
                <=[(1+beta)/beta]log(1/r_{n-1})
                <[(1+beta)/beta]log(4/l).

The remaining sums of constants and log(k+5) are bounded by a structural
multiple of this same exponential sum. Therefore

    H(Q_l|P)<=C_ent(1+log(1/l)).                    (OCG6.1)

This is a finite-law assertion for every l. The number n grows as
O(log log(1/l)); no uniform finite reset count or limiting controlled
process is assumed. The independent-clock realization for geometry and
the compatible-mark realization for entropy can be placed on the same
tagged state law by the usual interval-rescaling of each current uniform
mark on its original/tagged portion. Equality of compensators alone is
not being used to assert a new uniqueness theorem.

## OCG7. The unchanged coordinate pays the final common velocity

Suppose 0<=f<=1 is a classical solution on the comparison domain, with
original backward drift bounded in absolute value by eta, and

    f(t_star,x_0,v_0)<=epsilon,
    1-f(t_star,x_1,v_1)<=epsilon,
    delta=epsilon+eta T_star<1.

For the original reference P, optional stopping gives expectation at
most delta for either normalized gap at every bounded pair stopping
time, including the compatible reference final-tag functional. The
bounded entropy variational inequality, with parameter log(1/delta),
and OCG6.1 show for the first coordinate's actual terminal gap

    E_Q f(tau,X_0,V_0)<=b_l,
    b_l=min{1,[C_ent(1+log(1/l))+log2]/log(1/delta)}.  (OCG7.1)

Here tau is the final tag or unsuccessful stop; the final tag is retained,
so V_0=U on success. The second coordinate never receives an added reset.
Its original generator is unchanged even though first-coordinate reset
rates and centers depend on its state. Direct optional stopping and its
square identity therefore give, under the same Q_l,

    E_Q[1-f(tau,X_1,V_1)]<=delta,
    E_Q integral Gamma_{K_1}(f)(r,X_1,V_1)dr
                              <=epsilon+3eta T_star<=3delta. (OCG7.2)

No entropy loss or growing-count factor is needed for coordinate 1.
On the admitted bounded ranges, H(u)<=C K_1(V_1,u). Since the final
hazard is at most kappa/l, the marked compensator yields

    E_Q[1_success |f(S,X_1,U)-f(S,X_1,V_1)|^2]
                                      <=C delta/l.  (OCG7.3)

Thus, with the actual common clock and receiving velocity,

    E_Q[1_success {f(S,X_1,U)-f(S,X_0,U)}]
                              >=c_*-b_l-delta-C sqrt(delta/l). (OCG7.4)

Whenever l=l_delta tends to zero and

    log(1/l_delta)=o(log(1/delta)),

the error tends to zero. In particular l_delta=exp(-sqrt(log(1/delta)))
is admissible, exactly as in the original SRE scale calculation.

This proves the geometry and actual-value/energy compatibility in all
dimensions for the displayed new protocol. The conclusion is a positive
LOWER bound on a mean spatial increment. A uniform upper bound tending
to zero for this SAME actual record remains the unresolved requirement;
ordinary continuity of each classical f does not supply it.

## OCG8. Cutoff implementation and target interfaces

For an original cutoff |w|>epsilon_cut, stage k must exclude the forbidden
receiving ball |u-V_0|<=epsilon_cut from H_k(u-a_k), then renormalize its
density to retain total rate q_k. Choosing epsilon_cut<=e_{n-1}/4 removes
at most 4^(-d) of every preliminary density, because e_k decreases.
Its support is unchanged and its density increases by at most a fixed
factor. Clipping, contraction and clock-success calculations are unchanged.

For the final mark exclude BOTH |u-V_0|<=epsilon_cut and
|u-V_1|<=epsilon_cut from H, then normalize. For cutoff small enough
depending on ||H||_infinity, the total removed mass is at most one half.
The final conditional density is bounded by 2||H||_infinity, its total
hazard remains kappa/l, and every compared mark is admitted by both
original cutoff kernels. OCG7.3 still follows with a structural constant.
All original truncated quadratic-variation/tail bounds only decrease.

The order is: fix l and its finite number of stages, then choose a
sufficiently small microscopic cutoff. The source eta in OCG7 must
include the actual generator consistency error on the classical solution.
Neither convergence of arbitrary kernels nor martingale-problem uniqueness
is smuggled into this choice. These are the pre-existing approximation
interfaces of the repository.

For the exact target, the current mathematical bottleneck is the signed
spatial upper comparison for this SAME gated record law. RTB would follow
from a uniform translation modulus of its joint (S,X_i,U) marginals, but
that premise has not been established. No unrestricted Holder conclusion
or target counterexample follows from OCG1--8 alone.
