# Full-dimensional reset proximity by geometric steering

Date: 2026-10-26. Author: `/root/crossing_geometry`.
Status: written auxiliary proof; author checked; independent review pending.
The exact unrestricted Holder target remains unresolved.

This proves a positive-success geometry for a new actual record protocol,
with full |X_0-X_1|<=l in every dimension, a fixed positive observation
age, and O(log(1/l)) added resets. All original jumps remain active.
It is not a spatial translation estimate for these records. The increasing
reset count is essential to the stated all-dimensional construction.

## AGS1. Actual laws, domains, and explicit constants

Let d>=1, sigma=2s in (0,2), and c_d=|S^{d-1}|. The backward kinetic pair
satisfies X_i'=-V_i. Original velocity jumps have compensators

    k_i(r,w) dw dr,
    lambda |w|^(-d-sigma)<=k_i(r,w)<=Lambda |w|^(-d-sigma),
    k_i(r,w)=k_i(r,-w).

The original kernels may depend measurably on physical time and current
position/velocity; the proof also permits arbitrary predictable pair
dependence. We assume an actual law with these compensators and its
usual compensated small-jump martingales. For PDE comparison the
uncontrolled reference is the independent pair of original laws.
No martingale-problem existence/uniqueness result is inferred here.

Initially t_star>=1/2, |x_i|<=1/2, |v_i|<=1/2. Stop at the first exit
from |X_i|<3/4 or |V_i|<3/4, or at the deterministic final time below;
retain any exit-triggering jump. Put

    e=1/1024,
    C_noise=Lambda c_d e^(-sigma)
                         [2/sigma+8/(2-sigma)],
    r_0=(1/264) min(1,1/C_noise),
    G=32 r_0,    T_star=33 r_0<=1/8.

Assume |x_0-x_1|<=r_0/2. The constants are structural and independent
of the final proximity scale. The smallness of r_0 is only quantitative;
no additional kernel regularity is imposed.

Let 0<l<=r_0/128 and define

    n=ceil(log_2(4r_0/l)),    r_k=2^(-k)r_0.

Then n>=9 and l/8<r_n<=l/4 (the strict lower endpoint can be replaced
by a weak one without consequence). Set t_0=32 r_n and recursively

    t_{k+1}=t_k+16r_k,    0<=k<n.

The geometric sum gives t_n=32r_0=G exactly. Thus the final observation
starts at one fixed positive age G, for every l. Initially wait with
the original laws until t_0; since t_0<=8l<=r_0/16 this does not impair
the initial relative-position bound on the good event below.

## AGS2. Adaptive, sequential finite-rate resets

Let H_e be the uniform probability density on B_e. For each k, use
two nonoverlapping single-tag stages and no other controls in that stage:

1. On [t_k,t_k+r_k], reset coordinate 1 at rate q_k into H_e(u).
2. On [t_k+r_k,t_k+2r_k], reset coordinate 0 at rate q_k into
   H_e(u-c_k(r)), where

       c_k(r)=Pi_{B_{1/4}}((X_0(r)-X_1(r))/(t_{k+1}-r)).

Here Pi is radial projection onto the closed ball of radius 1/4.
The center is predictable, since X is continuous and the denominator is
at least 14r_k on the second window. After a stage's first tag, disable
that stage. Set

    q_k=((k+5)log 2)/r_k.

There are at most 2n preliminary tags. Each fixed-l rate is finite and
bounded. All receiving velocities have norm <=1/4+e, and the clipping
keeps this true even on bad paths. The original K kernels remain active
at every time. Let R_l denote this preliminary controlled law up to
G+l/4, before the final observation reset is added.

## AGS3. One uniform noise-and-tag event

Let M_i be each original compensated |w|<=e martingale up to the common
stop, and N_i^big count original |w|>e jumps, including a stopping jump.
Increment evenness cancels the small-jump compensation drift on every
symmetric annulus. The bounds yield

    E sum_i N_i^big <=(2 Lambda c_d/sigma)T_star e^(-sigma),
    E|M_i(T_star)|^2
                      <=Lambda c_d T_star e^(2-sigma)/(2-sigma).

Doob's L2 inequality and the union bound give probability at least 7/8
to the event E_noise that there are no original big jumps and
sup_{r<=T_star}|M_i(r)|<=e for both i. This calculation is under R_l;
the predictable dependence caused by the resets does not change the
compensator bounds.

On E_noise, before its first reset a coordinate has norm <=1/2+e.
After its last reset at theta to a velocity u it has

    V_i(r)=u+M_i(r)-M_i(theta),

until its next reset, so all velocities have norm <=1/2+3e<3/4.
Consequently all positions satisfy

    |X_i(r)|<=1/2+(1/2+3e)T_star<3/4.

These strict inequalities preclude domain exit on E_noise, including
exit by a small original jump or continuous spatial motion. Physical
time stays positive since t_star-T_star>=3/8.

Supply independent rate-q_k clocks for the two assigned length-r_k
windows, whether or not the stopped system would still be alive. They
realize the added intensities whenever alive. On E_noise all clocks
are effective. A particular stage has no ring with probability

    exp(-q_k r_k)=2^(-k-5).

Thus the union bound over all 2n stages costs at most

    2 sum_{k=0}^{n-1}2^(-k-5)<=1/8.

No independence between these clock events and E_noise is asserted or
needed. Let E_good be E_noise intersect the event that every assigned
clock rings. Then

    R_l(E_good)>=3/4, uniformly in l.                 (AGS3.1)

This is an event of the actual controlled law; no original noise has
been deleted, frozen, replaced by free flight, or conditioned away.

## AGS4. Full-vector contraction at deterministic times

Write Y=X_0-X_1, W=V_0-V_1. On E_noise, |W|<=1+6e. During the initial
wait,

    |Y(t_0)|<=r_0/2+(1+6e)r_0/16<r_0.

We prove inductively on E_good that |Y(t_k)|<=r_k. Suppose it holds.
Let theta_1 be the first stage's tag, and theta_0 the second stage's
tag in this k-th pair. Both occur in their assigned windows, with
theta_1<=theta_0. Up to theta_0,

    |Y(theta_0)|<=r_k+(1+6e)2r_k=(3+12e)r_k.

Since t_{k+1}-theta_0>=14r_k,

    |Y(theta_0)/(t_{k+1}-theta_0)|
                              <=(3+12e)/14<1/4.

The clipping is therefore inactive on the good event. At theta_0 the
first coordinate is reset to c+zeta_0, where

    c=Y(theta_0)/(t_{k+1}-theta_0),    |zeta_0|<=e.

The second coordinate was reset to zeta_1 with |zeta_1|<=e. From theta_0
until t_{k+1} there are no further tags, and the original martingales give

    W(r)=c+E(r),    |E(r)|<=6e.

Using X_i'=-V_i and the actual random center c,

    Y(t_{k+1})
       =Y(theta_0)-c(t_{k+1}-theta_0)
                         -integral_{theta_0}^{t_{k+1}}E(r)dr,
    |Y(t_{k+1})|<=6e(16r_k)=96e r_k<r_k/2=r_{k+1}.  (AGS4.1)

This is a vector inequality, not a scalar crossing argument. It follows
that |Y(G)|<=r_n<=l/4. From G to G+l/4 there are no preliminary tags;
on E_noise, |W|<2, so

    |Y(r)|<=l/4+2(l/4)=3l/4<l
                    for every r in [G,G+l/4].        (AGS4.2)

The whole interval fits within T_star because l<=r_0/128.

## AGS5. Same-clock, full-position final observation

Let H be a fixed bounded probability density supported in B_{1/2}.
After G add to coordinate 0, until its first final tag, the kernel

    j_final(r,u)=1_no_final_tag (kappa/l)
                    1_{G<=r<=G+l/4}1_{|Y(r)|<=l}H(u).

Stop and record that tag, or stop unsuccessfully at the domain/time
endpoint. Denote the resulting law Q_l, its final tag time by S in
physical time, and its receiving velocity by U. The total final rate is
at most kappa/l. Before its first final tag Q_l follows exactly R_l,
with the displayed additional hazard. The Cox formula gives

    Q_l(success)=E_{R_l}[1-exp(-A_l)],
    A_l=(kappa/l)integral_G^{G+l/4}1_alive1_{|Y(r)|<=l}dr.

On E_good, AGS4.2 yields A_l=kappa/4. Hence

    Q_l(success)>=(3/4)(1-exp(-kappa/4))=:c_*>0.      (AGS5.1)

The successful joint record (S,X_0(S),X_1(S),U) has a common physical
clock, one and the same receiving velocity, and |X_0-X_1|<=l in the
Euclidean norm of R^d. Its clock lies in the fixed-age interval
[t_star-G-l/4,t_star-G]. The final tag is admitted and retained.

This final hazard is normalized by the time spent in the ball, 1/l;
it is not the spatial probability-density normalization l^(-d).
No such normalization is required by the entropy or common-U argument.
There is no second-moment or local-time premise in AGS5.1.

## AGS6. Exact entropy and energy costs as l decreases

On the comparison cylinder, |v|<3/4 and |u|<=1/4+e for preliminary
marks, so |u-v|<3/2. If H_e,max=1/|B_e|, then each preliminary stage has

    j/K <=M_k=C_0 q_k,
    C_0=H_e,max lambda^(-1)(3/2)^(d+sigma).

The final stage has j/K<=C_1/l by the same lower bound and bounded H.
Only one added stage is active at a time; every stage has at most one
tag. Thus the compatible marked likelihood of SRE/BCE gives

    H(Q_l|P)<=2 sum_{k=0}^{n-1}log(1+M_k)+log(1+C_1/l)
             <=C(1+n^2).                            (AGS6.1)

For the last inequality, q_k=((k+5)log2)2^k/r_0, so
log(1+C_0q_k)<=C+k log2+log(k+5), whose sum is O(n^2).
This is the growing-count use of BCE, made explicit in GRC1--3 of
`clock_variance_20261026.md`. Every individual l uses a finite law and
finite intensities; no assertion of a finite limiting reset count is made.

Suppose 0<=f<=1 and the low/high starting PDE gaps g_0=f and g_1=1-f
are <=epsilon, with original backward drift bounded in absolute value
by eta. Put delta=epsilon+eta T_star and

    d_delta=delta(1+log(1/delta)),
    b_l=min{1,[C(1+n^2)+log2]/log(1/d_delta)}

when d_delta<1. The original maximal-supermartingale argument and
entropy transfer give E_Q sup g_i<=b_l. Coordinate 1 has at most n tags,
all preliminary. Its original-K square identity gives

    E_Q integral Gamma_K(f)(r,X_1,V_1)dr
                                <=(1+n)b_l+2eta T_star. (AGS6.2)

At the final tag the conditional receiving density is H and the hazard
is at most kappa/l. On the bounded source/receiving ranges H<=C K_1.
The exact marked compensator therefore implies

    E_Q[1_success |f(S,X_1,U)-f(S,X_1,V_1)|^2]
                        <=(C/l)[(1+n)b_l+2eta T_star]. (AGS6.3)

The first coordinate's actual post-tag low gap and the second's actual
high gap have expectation at most b_l each. Consequently

    E_Q[1_success {f(S,X_1,U)-f(S,X_0,U)}]
       >=c_*-2b_l-sqrt((C/l)[(1+n)b_l+2eta T_star]).  (AGS6.4)

This is a positive lower bound for a mean full spatial increment of the
actual solution at a common clock and receiving velocity. It uses both
controlled coordinates' actual source/energy bounds; no energy is
assigned to an auxiliary unobserved coordinate.

To see the uniform rate, let L=log(1/delta) and set l=L^(-a0), with any
fixed 0<a0<1. For sufficiently small delta, l<=r_0/128,
n=O(log L), b_l=O((log L)^2/L), and

    [(1+n)b_l+2eta T_star]/l
         =O((log L)^3/L^(1-a0))+O(exp(-L)L^a0) ->0.  (AGS6.5)

Thus the right side of AGS6.4 tends to c_*. The geometry, entropy and
energy costs are fully compatible at these scales.

## AGS7. Microscopic cutoffs and exact unresolved obligation

If the original kernel is truncated to |w|>epsilon_cut, an added mark
must be admitted by that reference. In each preliminary stage replace
its probability density H_c(u) by

    H_c(u)1_{|u-V_i|>epsilon_cut}
          /integral H_c(z)1_{|z-V_i|>epsilon_cut}dz.

For epsilon_cut<=e/4 the removed mass is at most 4^(-d), so the
normalization is uniformly bounded and the receiving support is
unchanged. Keep the total rate q_k. In the final stage exclude BOTH
|u-V_0|<=epsilon_cut and |u-V_1|<=epsilon_cut, then normalize H. For
epsilon_cut small enough depending on ||H||_infinity this loses at most
one half of its mass; the conditional density is bounded by 2||H||_infinity.
The final rate remains kappa/l, and AGS6.3 then compares only marks
admitted by coordinate 1's cutoff energy. All geometry and limiting
rate bounds above hold with uniformly enlarged constants. Original
small-jump quadratic variations only decrease under cutoff.

This does not silently supply the PDE consistency/limit interface:
eta must include the actual generator consistency error on the classical
solution, and the cutoff must be chosen in a justified order. Existence
and source consistency remain as in the repository's original framework.

The decisive remaining mathematical estimate is an upper bound tending
to zero for the SAME signed spatial increment in AGS6.4, for this actual
gated record law. A uniform spatial translation modulus of its two joint
(S,X_i,U) marginals would suffice by RTB. Such a modulus is not proved
here. The ungated initial-atom obstruction in `reset_translation_20261026.md`
does not apply directly because G>0 is fixed, but that does not establish
the required modulus. No Holder estimate or target counterexample is claimed.
