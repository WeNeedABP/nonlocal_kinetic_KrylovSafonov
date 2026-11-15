# Logarithmic native velocity work leaves the hidden spatial covariance

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **NPC**, version 1.
Status: exact native decomposition and a scoped frozen-impulse test.
The test excludes a pointwise deduction from the new velocity-work
quantities alone. It does NOT exclude a native time-integrated proof.

## 1. The new native input and the exact term to be paid

Use NGE version 1, blob `fa9b71519c264f56d6206990bc5db9434f018dae`,
and EGB version 1, blob `a02cad54e21abbcb7efa8b671d65d4f724f5f842`.
On the same actual NLA law write

    P_0=F, P_1=1-F^-, S=P_0+P_1=1+G, pi_i=P_i/S.

NGE pays logarithmically weighted full natural centered curvature and
the actual jump entropy S_+ D_Bern(pi_+|pi), with total source-averaged
budget C d_src log(e M_src/d_src). EGB transfers the Bellman pair to
bounded shifted velocity grounds with a linear fidelity loss. Neither
result changes the spatial state or the actual full physical marks.

For the immutable bit I, the exact elementary identity is

    |I-pi_0|=P_I/S <= P_I=H_I.                       (NPC1)

Thus pi_0 is a native near-bit field. This is useful, but it is a
different assertion from a conditional decoder of a mixed observation.

Let Y=(H,O) be the history and noisy ballistic observation used in
PPH/OGC, and retain the original marked sender coefficient q_w.
OGC13, blob `19af158e6c82c6628b7865235bf3d174c91ade3b`, contains

    C_q[u]=2 int p(Y) int Cov(I,q_w|Y) E_w u(Y) nu(dw)dY.

The exact decomposition, for every mark before any integration, is

    Cov(I,q_w|Y)=Cov(pi_0,q_w|Y)
                    +Cov(I-pi_0,q_w|Y),
    |Cov(I-pi_0,q_w|Y)|
            <=(Lambda-lambda) E[H_I|Y].             (NPC2)

The second bound uses |q_w-E[q_w|Y]|<=Lambda-lambda and NPC1.
It is a conditional coefficient bound, not a claim that multiplying
by an arbitrary observation curvature and integrating all marks is
already paid. In particular, the first covariance in NPC2 has no
small factor supplied by NPC1.

NGE's new entropy contains pi_0 at the SAME physical phase before
and after a velocity jump. NPC2's first covariance instead compares
different hidden spatial phases compatible with one observation.
No chain rule equates these two objects.

## 2. A frozen common-row test, including full positive receivers

The following diagnostic reuses the parity-fold mechanism in the
archived RSF note
`research/legacy-root/notes/2026-10-27a/residual_jump_shooting_folds_20261027a.md`,
blob `e91a160582fe0935900730cb1d8eba53aae7b48a`.
The new point here is to test the precise NGE quantities against it.

Fix d=1, tau>0, distinct spatial centers x_0,x_1, and equal positive
color masses. Conditional on I=i take X=x_i and the SAME smooth,
strictly positive integrable full velocity receiver r(v)dv. A Student
or exponentially decaying receiver is allowed. Let phi be a smooth
[0,1]-valued spatial function with phi(x_i)=i. For 0<delta<1 set

    P_0(x,v)=delta+(1-delta)phi(x),
    P_1(x,v)=1-(1-delta)phi(x).                      (NPC3)

Then G=delta, P_I=delta on the two source fibers, and pi_0 is the
affine function [delta+(1-delta)I]/(1+delta) there. Every physical
velocity increment of P_i, G and pi is exactly zero. Hence BOTH
ground curvatures A_gP_i and every normalized-pair jump entropy
S_+ D_Bern(pi_+|pi) vanish, for any full physical row and any positive
velocity ground. There is no singular log(0) convention in this test.

For a fixed unsigned proposal w>0, observe F=X+tau V and define

    b_w(F)=floor(F/(tau w)) modulo 2.

At a phase with X=x_i, accept the residual proposal exactly when
b_w(F) differs from i; on acceptance choose +w or -w with equal
probability. This is one common state-dependent acceptance rule:
the color is read from the spatial state, not supplied as a second
coefficient field. Extend it measurably to other x. Both accepted
signs flip b_w, so the outgoing observation satisfies b_w(F_+)=I.

The rule can be imposed for all unsigned w in any fixed positive
annulus, using |w|, and extended by zero residual acceptance elsewhere.
Thus q=lambda+(Lambda-lambda)a is an increment-even comparable full
row. This is exactly the conditional residual impulse in PPH; the
constant core is retained in its between-impulse evolution.

Before the impulse, both color densities of F are strictly positive
on every compact interval. Its Brier Bayes risk therefore has a
strictly positive lower bound. After the impulse the two colors have
disjoint parity supports and its noiseless risk is zero. The same
conclusion holds with the exact PPH ground receiver factors
g(v+/-w)/g(v), which alter positive masses but not supports.

For F+epsilon Z with independent Gaussian Z, the incoming risk stays
bounded below as epsilon tends to zero. The outgoing risk tends to
zero: the parity decoder fails only when the noise crosses a cell
boundary, and dominated convergence applies because the outgoing
law has a density and finite mass. All full velocity tails remain
present. No tail truncation or compact velocity atom is used.

At epsilon=0 the coefficient covariance is especially explicit:

    Cov(pi_0,a|F=z)
       =[(1-delta)/(1+delta)] (-1)^(b_w(z))
                                      Var(I|F=z).   (NPC4)

It is nonzero on the mixed observation region although every native
velocity-work quantity listed above vanishes. Small positive noise
does not remove the strict reverse-risk loss. Smooth approximations
of the acceptance rule preserve that strict loss by dominated
convergence; NPC3 remains independent of v throughout.

This is an actual common Markov impulse and an exact frozen full
receiver construction. NPC3 is NOT asserted to be the Bellman pair
of the full kinetic problem over a nonzero physical-time interval.
Its unaccounted transport derivative is precisely the limitation.
Consequently this is no PDE counterexample and no obstruction to
using a genuinely native transport identity. It excludes a pointwise
absorption into a bound tending to zero with the NGE velocity work
and source error, using only those quantities and bounded ground
ratios. A bound retaining an order-one observation-risk debit is
not excluded; that is exactly the unresolved clock problem.

## 3. Consequence for the active route

The complete PPH ledger remains the one in blob
`7b28e51238b3b3fef6635d59c58a5cc2c73c907d`: its unnormalized history
mass reaction, two exact receiving refits, source faces and actual
physical row are all retained. NGE gives a stronger native work
budget, but the replacement I by pi_0 in its impulse/OGC current
leaves the same-state spatial covariance in NPC2.

A successful next step must use the actual kinetic evolution of
that covariance, or a joint prior/receiver refit identity that pays
it using the same native population. It cannot follow from the
new velocity entropy budget alone. This probe supplies no improved
small-noise power clock and claims none. The exact native
time-integrated covariance/transport estimate remains open.
