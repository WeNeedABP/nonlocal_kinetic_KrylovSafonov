# Subcritical stable-obstacle contacts do not pay vertical gradients

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **SGC35-contact**.
Status: **exact auxiliary countertest; independent audit requested**.

For every `0<sigma<1`, the full HSC35 height/source/curvature resources
and genuine stable-obstacle contact geometry do NOT imply vanishing
vertical-gradient action of a native exponential feature. This statement
is restricted to that proposed inference. The example has one height,
not two sharp opposite anchors, and is not a counterexample to the
kinetic Holder target.

## 1. A globally smooth original height with zero anchor birth

Work in one velocity dimension and take a field independent of t and x.
Normalize the bare stable measure as `nu(dw)=|w|^(-1-sigma)dw`, and put

    c_sigma=int_R (1-cos w) nu(dw)>0.

For an arbitrary fixed running cost q>0 and residual upper row M>0,
let

    epsilon_K=q/(M c_sigma K^sigma),
    F_K(v)=epsilon_K [1+sin(Kv)],
    v_K=-pi/(2K).                                  (SG1)

Then F_K is smooth, globally nonnegative and bounded by `2epsilon_K`,
and `F_K(v_K)=0`. It meets every finite-stage sub-sigma growth and full
receiving-continuity requirement in HSC. There is no exterior cutoff.

For every source-even row a(w) in `[eta_0,M]`,

    delta_w^2 F_K(v)
       =-2epsilon_K sin(Kv)[1-cos(Kw)],

    L_a F_K(v)
       =-epsilon_K sin(Kv) int_R [1-cos(Kw)]a(w)nu(dw).

The integral lies between `eta_0 c_sigma K^sigma` and
`M c_sigma K^sigma`. In particular

    L_a F_K>=-q                                    (SG2)

at every v, for EVERY allowed residual row. This calculation also
applies to the finite stable-floor rows used by HSC, with no mark or
observation error.

For an original constant row k in `[lambda,Lambda]`,

    (Y+L_k)F_K=-(k/M)q sin(Kv)<=(k/M)q.             (SG3)

Thus the original full-height source upper bound is structural and
independent of K. The original material derivative is exactly zero.
The complete paired curvature satisfies

    P_(F_K)+N_(F_K)
       =epsilon_K c_sigma K^sigma |sin(Kv)|
       =(q/M)|sin(Kv)|<=q/M.                       (SG4)

In particular its full physical occupation is uniformly bounded on
every fixed horizon, without using a source-law comparison.

## 2. Every point is an actual stable-obstacle contact

Fix the HSC outer domain `|v|<2R, F_K<H`; for K large the height condition
is inactive, since `2epsilon_K<H`. At any source use the same actual
full-tail killed interval `theta=h wedge tau_D` as HSC. Stopped Dynkin
for this bounded smooth original F_K and SG2 gives, for every allowed
constant row,

    E F_K(V_theta)+q E theta>=F_K(v).               (SG5)

The HSC iteration starts at S_0=F_K and takes the minimum of F_K with
these continuation values. SG5 shows that S_1=F_K. Induction gives

    S_n=S=F_K                                     (SG6)

on the entire domain, with equality at the actual exterior receivers
as well. Every source is therefore a GENUINE attained obstacle contact.
The selected optimal policy is immediate stopping and its auxiliary
clock is zero. This is stronger than checking only the necessary
sender inequality `M N-eta_0 P<=q`.

The physical law is consequently just the untouched constant c-stable
kinetic reference from v_K, stopped at its actual source box exit.
Its operational clock is at most T. Every live and terminal height is
bounded by `2epsilon_K`, including all far stable overshoots. The full
height ledger, true-receiver convention and natural-clock bounds of
HSC all hold with uniform constants and zero height birth.

At senders where `sin(Kv)=0`, SG4 even gives `P_F=N_F=0`, while

    |partial_v F_K|=epsilon_K K
                  =[q/(M c_sigma)]K^(1-sigma).     (SG7)

This diverges for sigma<1. Thus a contact gradient estimate using only
the sender height, q and paired curvature cannot hold uniformly in
this range, unless it retains an additional classical-scale parameter.

## 3. Failure of the proposed vanishing exponential-gradient action

Let alpha tend to zero and define

    K_alpha=alpha^(-1/(1-sigma)),
    G_alpha=exp[-alpha F_(K_alpha)/2].              (SG8)

These are genuine original exponential features. Their own birth is
exactly one, and they tend to one uniformly on the FULL receiving
space. Nevertheless

    |partial_v G_alpha(v)|
       =[q/(2M c_sigma)]G_alpha(v)|cos(K_alpha v)|. (SG9)

The amplitude in this formula is a fixed positive constant. It does
not tend to zero.

To see the same fact on the ACTUAL stopped source law, fix a nonzero
time interval `[t_0,t_1]` inside the horizon. For the unrestricted
constant stable velocity `V_t=v_K+J_t^c`, the absolutely convergent
Fourier series of |cos| and the characteristic function of J^c give

    E |cos(K V_t)| ->2/pi                           (SG10)

uniformly for t in `[t_0,t_1]`. Indeed every nonconstant Fourier mode
has modulus `exp[-c c_sigma t (2nK)^sigma]`; the shift v_K only
multiplies it by a unit complex phase. This proves SG10 without any
assumption about a terminal density of a rough controlled process.

Choose a sufficiently large fixed source box that the true constant
reference exit probability before t_1 is less than 1/pi, uniformly
for the bounded initial velocities v_K. The usual stable maximal
estimate and `sup|X-X_0|<=t_1 sup|V|` give this choice. Since |cos|<=1,
removing all times after that true exit costs at most
`(t_1-t_0)P(exit<=t_1)`. Consequently SG9--10 and the uniform
convergence G_alpha->1 imply

    liminf_(alpha->0)
      E int_0^tau |partial_v G_alpha(V_t)|dt
       >=[q/(2M c_sigma)](t_1-t_0)/pi>0.           (SG11)

Thus even an UNWEIGHTED vanishing gradient-action conclusion is false
from the HSC resource package alone. A normalized conclusion is stronger
and cannot follow either.

For comparison, all the relevant unweighted feature resources still
vanish. The complete stable chain formula and the Lipschitz bound for
`r ->exp(-alpha r/2)` on the small nonnegative range of F give

    B_(G_alpha), Gamma_k(G_alpha)
       <=C alpha^2 epsilon_K^2 K^sigma,

    P_(G_alpha)+N_(G_alpha)
       <=C alpha epsilon_K K^sigma
                   +C alpha^2 epsilon_K^2 K^sigma
       <=C alpha.                                 (SG12)

These estimates can be obtained directly by splitting marks at 1/K:
the first differences are at most
`C alpha epsilon_K min(K|w|,1)`; the second-difference chain remainder
has the square of that bound. The original feature source debit is
at most `C alpha` by SG3, the full material derivative is zero, there
are no reset squares, and maximal feature loss is bounded uniformly
by `alpha epsilon_K`. Full tails are included in each estimate.

## 4. Precise implication for further research

HSC still permits a bounded phase vector tangent to the original F
at every physical restart: that cancellation has only a fixed-stage
mesh error. What fails here is a proposed deduction that its Hamiltonian
spatial component has vanishing total variation merely because the
HSC original-height and feature resources are paid. For sigma<1,
stable-obstacle contacts lack the quadratic contact geometry used in
the independently audited CGA/TPC gradient estimate.

The example does not have a second low height complementary to the
first or the exact unit sharp anchor oscillation. Those additional
global native constraints might still force a useful tangent-control
statement. It also gives no obstruction at sigma>=1: the amplitude
`epsilon_K K` in this example is bounded at sigma=1 and decreases
when sigma>1. No positive theorem in those ranges is asserted here.
