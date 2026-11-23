# DSP36 — A sublinear-height receiver potential from the diagonal clock

21 November 2026 UTC. Author: `/root/height_particles`.
The power-reservoir proposal is due to `/root/contact_current`.
**New conditional actual-law estimate; independent audit requested.**

On DCP36's fixed terminal strip and fixed receiving centre, the
uniform conditional count bound pays a power-height occupation
weight. A concave power reservoir therefore gives one actual
receiving-height potential growing only like (1+H)^a, for any
fixed 0<a<1. Its negative source keeps the larger sender factor
a(1+H)^(a-1). The unchanged actual row, receiving heights, and
future are retained throughout.

This does not lower-bound its normalized posterior mass, repair
unequal two-colour tangent-source weights, or eliminate the
fixed-centre rate loss at distant output velocities.

## 1. A conditional count-Carleson estimate proved by stopping

Let J be a continuous adapted increasing process on [s0,T], with

    E[J_T-J_S | F_S]<=K                              (S1)

for every honest stopping time S in this strip. The constant K
is deterministic. In the intended application

    dJ_t=j_t^z(V_(t-))dt,       K=C_diag c,            (S2)

with the fixed-centre diagonal rate and full actual law of DCP36.
This is the integrated BASE channel rate; additional height
thinning is kept separate below.

For every nonnegative adapted cadlag X for which the right side
is meaningful, layer cake and first level-hitting times give

    E[int_S^T X_t dJ_t | F_S]
          <=K E[sup_(S<=t<=T) X_t | F_S].            (S3)

Indeed for level l>=0 let tau_l be the first t>=S with X_t>l,
stopped at T. All times where X_t>l occur after that first hit,
so, pathwise,

    int_S^T 1_(X_t>l)dJ_t
       <=1_(tau_l<T)(J_T-J_(tau_l)).

Continuity of J means that the initial hitting instant contributes
no atom. Conditional optional sampling of S1 at tau_l bounds the
expectation by K P(tau_l<T|F_S). Integrating in l and using
conditional Tonelli proves S3. Endpoint suprema only enlarge the
right side, so terminal conventions cause no loss.

This proof uses the stopping-time conditional bound, not merely
an unconditional first moment of J. It asserts no independence
of X and the clock.

## 2. Pay the concave power of the original height

Let the original nonnegative finite cadlag actual HSP height have
source at most A>=0. Put

    U_t=1+H_t+A(T-t).

On its genuine optional interpretation U is a nonnegative
supermartingale, with the usual original finite-mean-component
localization if necessary. Conditional Doob weak-L1 gives

    P(sup_(S<=t<=T) U_t>l |F_S)
                         <=min(1,U_S/l).

Consequently, for each fixed exponent 0<a<1,

    E[(sup_(S<=t<=T)U_t)^a |F_S]<=U_S^a/(1-a).        (S4)

One verifies the constant by integrating
a int_0^infinity l^(a-1) min(1,U_S/l)dl. If H_S is only
finite almost surely, first condition on its bounded original
initial components; the resulting conditional inequality has
the displayed finite right side.

Apply S3 to X=U^a, and use (1+H_t)^a<=U_t^a. Then

    E[int_S^T j_t^z(V_-)(1+H_-)^a dt |F_S]
       <=K [1+H_S+A(T-S)]^a/(1-a).                  (S5)

Left limits and values agree dt-almost everywhere. This is the
desired conditional power-height count estimate. In particular
it does not replace Doob's weak-L1 statement by a nonexistent
finite first moment of the running height supremum.

## 3. A power reservoir pays the actual receiving height

Define

    phi_a(h)=(1+h)^a-1,
    w_a(h)=a(1+h)^(a-1),       0<w_a<=a<1.             (S6)

For x=1+h, y=1+h', r=y/x, its exact concavity debit is

    D_a(h,h')=x^a[1-a+a r-r^a]>=0.                   (S7)

There is a constant C_a<infinity such that for all h,h'>=0,

    w_a(h)h'<=2D_a(h,h')+C_a(1+h)^a.                (S8)

To see this, w_a(h)h'<=a x^a r. Since 0<a<1, Young's elementary
power bound gives r^a<=(a/2)r+C'_a for all r>=0. Substituting
in S7 gives a r<=2[D_a/x^a]+C_a after enlarging C_a.
This proves S8 without restricting large receiving marks.

Select DCP36's genuine base channel j_t^z rho_t^z, further thinned
by the predictable ORIGINAL sending factor w_a(H_-). Its actual
receiving-height compensator is

    B_a,t^z=j_t^z(V_-)w_a(H_-)
          int rho_t^z(v') E[H_post|F_(t-),receiver v']dv'. (S9)

Every post-height is the true auxiliary height, including latent
receiving coordinates and simultaneous vertical changes. It is
not a new receiving minimizer or a prelimit control graph.

The complete actual concavity formula pays

    E[sum_(S<t<=T) D_a(H_-,H_t)|F_S]
                  <=phi_a(H_S)+a A(T-S).             (S10)

One rigorous route applies phi_a to H_M=MH/(M+H), uses phi_a'
at most a, and lets the localizations and M increase by Fatou in
the nonnegative debits. The entrance is bounded by phi_a(H_S).
Every true physical/vertical jump, continuous concavity debit,
and decreasing-compensator contribution has its original sign.

Multiplying S8 by the base-channel acceptance p0<=1 at an actual
physical jump, the debit is at most the global debit in S10.
The second term has compensator C_a j_t^z(1+H_-)^a dt.
Together with S5 this yields the exact conditional bound

    E[int_S^T B_a,t^z dt|F_S]
      <=2phi_a(H_S)+2a A(T-S)
        +[C_a K/(1-a)][1+H_S+A(T-S)]^a.              (S11)

The reservoir debit is used ONCE in S11. This is not a fresh
copy of that budget for each descendant, output, or scale.
The proof is first made before T-epsilon and then passed by
conditional monotone convergence, as in DCP36.

## 4. The single terminal potential and the source it creates

Assume E(1+H_(s0))^a<infinity for this original cohort. This follows,
in particular, from a finite original first receiving-height moment.
Then the total cost in S11 is in L1 and the ordinary potential

    P_a,t^z=E[int_t^T B_a,s^z ds|F_t]

has the cadlag class-D version

    P_a,t^z=M_t^z-int_(s0)^t B_a,s^z ds,
    dP_a,t^z=dM_t^z-B_a,t^z dt,       P_a,T^z=0.      (S12)

By S11 and a countable dense-time extension,

    0<=P_a,t^z
      <=2phi_a(H_t)+2a A(T-t)
        +[C_a K/(1-a)][1+H_t+A(T-t)]^a              (S13)

simultaneously at all times for each fixed centre z. On a fixed
finite strip this is at most C(1+H_t)^a+C, with constants depending
on the displayed parameters. For every finite eta>=0,

    Hbar_t^z=H_t+eta P_a,t^z>=H_t,
    Hbar_T^z=H_T,
    dHbar_t^z<=[A-eta B_a,t^z]dt+d(local martingale). (S14)

All original decreasing and vertical terms are retained. Therefore
the native own-height trace survives, and for decreasing convex g
the full product current has the positive source

    eta[-g'(Hbar_t^z)]K B_a,t^z.                     (S15)

The actual Hbar post-value remains in the full original row
remainder, exactly as in TRP/DCP. S15 pays the ORIGINAL receiving
height in S9. It does not assert a self-completed source paying
Hbar_post, which requires a separate fixed-point construction.

The entrance distortion is genuinely sublinear. For every fixed
delta>0 there is a finite constant C_delta with

    H_t<=Hbar_t^z<=(1+delta)H_t+C_delta              (S16)

on the fixed strip, because eta C(1+h)^a<=delta h+C_delta.
The constant depends on eta and delta and is not a source-free
gain. Compared with logarithmic thinning, w_a retains larger
high sending heights at the explicit sublinear entrance cost.

## 5. Scope and provenance

The exact actual conditional diagonal clock is DCP36,
`particle_fixed_centre_diagonal_receiving_clock_and_potential.md`,
frozen blob `0aaec6250a661941ad25659646083c50f81902da`.
Its required original full-law, fixed-terminal, fixed-centre and
native receiver legality hypotheses remain in force. An honest
exit does not supply a continued full row for free.

The potential/product construction is audited TRP36 v2,
`direct_terminal_receiver_potential_and_full_native_source.md`,
`19d876c7db0a17efe92ba46e5e345efd0ce9a63a`, and audit
`cbda69429800de2378b7138f3338932836a859bf`.
GRC36 supplies the bounded-coordinate actual concavity framework;
the unbounded power estimate S8 and the stopping proof of S3--S5
are given explicitly here.

The suggestion to use an unbounded sublinear reservoir and pay
its weighted clock by weak-L1/Carleson reasoning came from
`/root/contact_current`. This note derives the precise actual
conditional stopping argument, receiving debit, and source.

No normalized overlap lower bound follows from S11 or S16. In
particular the common-receiver source measures still contain
the actual factor j_t^z(V) and the two potentially unequal
tangent weights b_g(Hbar_i)w_a(H_i). Their common dominated
mass, and the relation of that mass to the full overlap/current,
remain separate mathematical obligations.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
