# Compatible-envelope source laws with subcritical receiving growth

Date: 2026-11-19 UTC. Author: `/root/native_law`.
Identifier: **UGL32**, version 1.
Status: written auxiliary extension; independent audit requested.
The unrestricted target remains open. No communication estimate is asserted.

## 1. Exact inputs and conclusion

This extends the bounded-input RAP31/LAP31 construction to the actual
small-power native barriers. Sources read in full are RAP31 v2, blob
`fb217c8fcd68b05fd27c8e870c62a6fc3f8f8e52`, LAP31 v1,
`f86919b4500f1b71a0b01f14761f04677d1db563`, their matching audits,
and UFP31 v2, `3c7b0c4feb6bbfe45f813eb5892458b80ad6003f`.
The new obligation is uniform integrability of the unbounded literal
receiving value. It is proved below, before optional stopping.

Fix a finite physical strip, a finite number of fields h_i, and
0<p<beta<min(1,sigma), 0<sigma<2. Assume each h_i is nonnegative,
C1 in time and position and C2 in velocity, with those derivatives
continuous and locally bounded, and

    h_i(t,y,v) <= C_h(1+|y|^p+|v|^p).                    (UGL1)

The constant C_h may depend on the fixed classical stage. Assume on
an open original source region O that

    (T+L_ki)h_i <= A-R_i,
    lambda <= k_i(t,y,v,w)=k_i(t,y,v,-w) <= Lambda,
    A>=0, R_i>=0 continuous.                            (UGL2)

The k_i may be merely measurable and may differ. All velocity
receivers in (UGL2) are the globally prescribed original h_i.
The source inequality is pointwise at original senders. Put

    Q_t(x,c;y,v)=|x-y-(t-T_*)(c-v)|^2/(2delta)+b|c-v|^2,
    U(t,x,c)=min_i inf_(y,v)[h_i(t,y,v)+Q_t(x,c;y,v)],
    A_hi(t,y,v)=int |delta_w^2 h_i(t,y,v)| nu(dw),
    A_U(t,x,c)=int |delta_w^2 U(t,x,c)| nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.                            (UGL3)

The paired generator is L_k=(1/2)int k delta_w^2 nu.
Choose fixed epsilon>0 and r_0(w)=min(|w|^2,1), and define

    q_U=(Lambda+lambda)/2
       -(Lambda/2)delta_w^2 U/
         sqrt((delta_w^2 U)^2+epsilon^2 r_0(w)^2).

Thus lambda/2<=q_U<=q_+:=Lambda+lambda/2. Let M(t,x,c) be
the finite union of true contact triples (i,y,v), and set

    ell(t,x,c)=min_(i,y,v in M(t,x,c))
                           [R_i(t,y,v)+(lambda/8)A_hi(t,y,v)].

Let K be a compact center region such that every true contact over
a neighborhood of K belongs to O. Its entrance support is in int K.
There is an actual full kinetic center law up to its HONEST exit
tau from int K, with physical X'=C and full row q_U, such that

    E U(tau,Z_tau)
     +E int_0^tau [ell+(lambda/8)A_U](t_0+s,Z_s)ds
       <=E U(t_0,Z_0)+(A+C_epsilon)E tau,               (UGL4)
    C_epsilon=(Lambda epsilon/4)int r_0 nu.

The stop is bounded by the prescribed horizon. Literal exit
overshoots are retained. One Borel true contact realizing ell is
used predictably at each sending state. In particular

    E int_0^tau (A_hJ+A_U)ds <=(8/lambda) B,
    E sum_(0<s<=tau) G_(Delta C_s) <=(4q_+/lambda) B,
    B=E U(t_0,Z_0)+(A+C_epsilon)T,                     (UGL5)

where G_w is the complete original same-penalty receiving gap.
The conclusion is for an actual law constructed below, not an
assertion that every solution of its martingale problem has the
source property. No uniqueness or density statement is used.

## 2. Continuity, contacts and the necessary receiving integrals

Nonnegativity and the zero-penalty competitor imply

    0<=U(t,x,c)<=min_i h_i(t,x,c)
                         <=C_h(1+|x|^p+|c|^p).         (UGL6)

At a center in any fixed compact, a true minimizing candidate has
Q bounded by this finite competitor. Coercivity therefore confines
all contacts to a common compact. The infimum is attained, U is
continuous and locally Lipschitz, and its contact set is locally
bounded, compact and upper hemicontinuous. The same applies to a
finite union of fields. No global bound on h_i is needed here.

On a compact original sender set, local velocity Hessian bounds
dominate the small-mark second differences. For large marks,
(UGL1) dominates their absolute values by C(1+|w|^p), integrable
against nu because p<sigma. Thus A_hi is finite and continuous
at all original sender points. The minimum defining ell is lower
semicontinuous by the compact-contact subsequence argument.

The same tail bound and continuity of U show that every
A_U^(>rho), rho>0, is finite and continuous, locally uniformly.
It need not be bounded globally. After multiplication by a
compactly supported center cutoff it is bounded and continuous.
The full A_U may be infinite at corners; it is obtained only as
a monotone nonnegative cost under the constructed law.

## 3. A direct upper-row maximal estimate

We record the moment argument used for the receiving passage.
For any velocity semimartingale with predictable increment-even
row 0<=q<=q_+ and no extra drift or continuous martingale part,
split its marks at r/2. The probability of a mark larger than r/2
before time T is at most C q_+ T r^(-sigma), by its compensator.
The compensated small-mark martingale has quadratic variation
expectation at most C q_+ T r^(2-sigma). Doob's inequality gives
the same bound C q_+ T r^(-sigma) for its maximal displacement
exceeding r/2. Evenness cancels the annular drift. Consequently

    P(sup_(s<=T)|C_s-C_0|>r)
                     <=min(1,C q_+ T r^(-sigma)).       (UGL7)

This applies equally to deleted-inner-annulus rows and to rows
multiplied by a cutoff between zero and one. Integration of the
tail yields a uniform beta moment for every beta<sigma.
Since |X_s-X_0|<=T sup|C_s| also for a slowed physical clock,
compact initial support gives

    E sup_(s<=T)(1+|X_s|+|C_s|)^beta <=C_T.             (UGL8)

At every fixed stage, (UGL6), p<beta and (UGL8) imply uniform
integrability of U evaluated at ANY bounded stopping time,
uniformly over the inner-annulus cutoff. This is the missing
unbounded-receiver input. Its constants may depend on C_h;
the fixed classical stage is held fixed during this passage.

## 4. Construction first, honest stopping second

As in LAP31, choose a smooth cutoff 0<=chi<=1 equal to one near K,
compactly supported in the open all-contact-valid center region.
Introduce physical time Theta, and use the entire slowed generator

    A_chi=chi(Theta,X,C)
                 [partial_Theta+C.grad_X+L_qU].         (UGL9)

Its finite-annulus approximation deletes only marks |w|<=r.
The free-flight ODE and bounded-rate thinning give an actual law.
The physical clock and position both freeze where chi=0. The
generator is therefore bounded on compact smooth tests. A finite
time interval with an entrance on its left endpoint causes no
problem: Theta is nondecreasing; use the original source on a
strict future buffer and a cutoff vanishing before that future
buffer ends. The law never asks for a negative physical time.

Along each finite-annulus free flight U is absolutely continuous.
At its directional differentiability times all active original
branches have the same derivative, namely chi T h_i at the true
contact. The exact receiver identity is

    delta_w^2 h_i=a_w+G_w+G_-w,
    a_w=delta_w^2 U,
    G_w=h_i(Theta,Y,V+w)+Q_pre-U(Theta,X,C+w)>=0.

The scalar margin calculation from RAP, applied to each active
field and its own original row, gives

    drift U <=chi(A+C_epsilon)
       -chi ell-(lambda/8)chi A_U^(>r)+C_K r^(2-sigma).
                                                               (UGL10)

The only inner-mark omission is the ORIGINAL smooth h_i integral
on a compact contact set and its small receiving neighborhood.
Its Hessian bound is finite there. No envelope Hessian is used.
Multiply costs by chi and extend them by zero outside the safe
region. The ell cost is nonnegative lower semicontinuous; the
fixed-annulus A_U cost is bounded continuous.

For the finite-annulus law, the usual jump formula for U is valid:
its free derivative is bounded on the active compact, and all
large receiving jumps are integrable by (UGL1), p<sigma. Outside
the active region the entire state freezes. Equivalently localize
first and remove localization using (UGL8). Thus (UGL10) yields
the same conditional source supermartingale as LAP at this level.

The upper-row bounds give tightness through (UGL7) and the
corresponding stopping-time increment estimate. For a smooth
compact test, the generator error is O(r^(2-sigma)); the full
generator is continuous. A tight limit therefore has exactly
(UGL9), the full q_U nu jump compensator, the asserted time and
position drifts, and no extra Brownian part. The vanishing uniform
small-jump bracket bound proves the last assertion. There are no
fixed deterministic-time jumps.

Pass the bounded nonnegative past-cylinder tests in the conditional
finite-annulus inequalities. At deterministic times the U terms
converge in expectation by continuity plus the uniform integrability
proved in Section 3. For a fixed rho>0 retain only the rho-annulus
cost and use bounded continuity there, Fatou for ell, and then
monotone convergence rho down to zero. This proves the full
conditional inequality. Monotone class and right-continuity give
the actual source supermartingale

    U(Theta_s,Z_s)+int_0^s chi[ell+(lambda/8)A_U]du
                         -(A+C_epsilon)int_0^s chi du. (UGL11)

It is of class D: the U values at stopping times are uniformly
integrable by (UGL8), and the nonnegative increasing cost is
bounded by its integrable terminal value. Only now take the
honest exit tau from int K. Before tau, chi=1, so Theta=t_0+s
and X'=C. Optional stopping proves (UGL4), including the literal
unbounded receiving U at a jump exit. No approximation of exit
times has been passed through a weak limit.

## 5. Full original gaps and extension after the true exit

At ordinary occupation where A_U is finite, the receiver identity
and nonnegative gaps give

    int G_w nu <=(A_hJ+A_U)/2.

Positive compensation for all actual marks up to and including
the exit jump proves (UGL5). This is the same source reserve,
not a second budget. The complete original receiver remains
`h_J(receiver)+Q_pre=U_post+G_w` even when it is arbitrarily large.

A fixed admissible constant-row kinetic continuation can be pasted
from the actual exit state. It preserves all pre-exit conclusions
and uniform upper-row moments, but is not asserted to retain q_U
after exit. Mixing the constructions for two tagged entrance
populations yields a joint law with one state-only row q_U on the
live region. It does not by itself imply a common transition
density or positive overlap.

## 6. Scope and next use

The new result removes the bounded-input/capping obstacle for
small-power native deficits at each fixed classical stage. It
retains source validity at every true contact, the honest exit,
the full original curvature, and every receiving tail.

Its constants and limits must be used in this order: fix the
classical stage and metric, remove the inner annulus, take the
actual exit, and only then make a native/classical diagonal.
Uniformity of the final source bound is determined by the actual
entrance and A, not by derivative norms or C_h, which occur only
in passages already completed at that stage.

The accompanying native instantiation verifies those entrance,
source-region and exit hypotheses. Neither result establishes
communication between the tagged populations or resolves the
unrestricted Hölder estimate.
