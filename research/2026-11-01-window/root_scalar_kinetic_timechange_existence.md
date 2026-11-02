# A causal time-change construction for scalar kinetic rows

Date: 2026-11-02. Author: /root.
Status: proved existence lemma; independent audit requested.
This is a construction of an actual law, not a Holder result.

## STC1. Hypotheses and conclusion

Let L be a real symmetric sigma-stable Levy process, 0<sigma<2,
with its natural completed filtration and generator L_sigma.
Let a(d,y) be Borel with 0<lambda<=a<=Lambda<infinity. Suppose

    b(d,y)=y/a(d,y)

is continuous in d for every fixed y and jointly Borel. This hypothesis
holds in particular for the proposed angular feedback a(u), u=sgn(d)y/
(k|d|)^(1/k), if a is continuous and equals the SAME constant in both
sufficiently distant tails: define a(0,y) by that constant for y!=0,
and choose any admissible value at (0,0). The product b extends
continuously at (0,0) because |b(d,y)|<=|y|/lambda.

For every deterministic initial (d0,y0) there exists an adapted weak
kinetic law (D_t,Y_t) with continuous D, cadlag Y, and generator

    Y partial_D+a(D,Y)L_sigma.                    (STC1)

In particular the row is an actual scalar stable-comparable,
increment-even row. No uniqueness is asserted.

## STC2. A causal scalar Caratheodory solution

Work first in stable clock s with Ybar_s=y0+L_s. For positive integers n
put

    b_n(d,y)=inf_(z in R) [b(z,y)+n|d-z|].

The infimum may be taken over rational z by continuity. Therefore b_n
is jointly Borel, globally n-Lipschitz in d, bounded between
-|y|/lambda and |y|/lambda, and nondecreasing in n. For each fixed y it
increases to b(d,y), locally uniformly in d. The latter fact follows
either from uniform continuity on compacts and the bound on b, or from
monotone convergence of continuous functions to continuous b.

The random ODE

    Dbar_n(s)=d0+integral_0^s b_n(Dbar_n(r),Ybar_r)dr

has a unique adapted continuous solution by Picard iteration on short
intervals followed by continuation. The coefficient is progressively
measurable in r; no future path of L is selected. Scalar ODE comparison
gives Dbar_n<=Dbar_(n+1), because b_n<=b_(n+1).

On each finite clock interval, every Ybar path is bounded and all
Dbar_n have a common Lipschitz bound sup|Ybar|/lambda and a common
range bound. Their increasing pointwise limit Dbar is continuous and
the convergence is uniform. For every fixed r, local uniform convergence
of b_n(.,Ybar_r), together with Dbar_n(r)->Dbar(r), gives

    b_n(Dbar_n(r),Ybar_r)->b(Dbar(r),Ybar_r).

The common bound |Ybar_r|/lambda permits dominated convergence in r.
Thus Dbar is adapted and solves Dbar'=Ybar/a(Dbar,Ybar) almost everywhere.
This avoids an anticipative subsequence or an unspecified measurable
selection of Peano solutions.

## STC3. Physical clock and the actual compensator

Define the continuous adapted strictly increasing clock

    t(s)=integral_0^s 1/a(Dbar_r,Ybar_r)dr,

and its inverse tau(t). Its slopes lie between 1/Lambda and1/lambda,
so it is globally bi-Lipschitz and tau(t) is a stopping time in the
stable-clock filtration. Define

    D_t=Dbar_(tau(t)),   Y_t=Ybar_(tau(t)).

Absolute-continuous change of variables gives D_t=d0+integral_0^t Y_r dr.
The time-changed jump measure has compensator

    a(D_t,Y_(t-)) nu_sigma(dw)dt,

up to immaterial dt-null jump-time versions. Indeed tau'(t)=
a(Dbar_(tau(t)),Ybar_(tau(t))) almost everywhere, and the predictable
version uses the left limit of Y. Symmetric compensation is preserved.
For every localized smooth test the usual compensated stable
martingale, stopped at tau(t), therefore has generator STC1.
The bounded clock rates pay all finite-horizon stopping/localization
steps. This proves existence of an actual weak kinetic martingale law.

The scalar ODE construction uses no diffusion in D and introduces no
extra transport drift. It applies equally to a bounded-jump symmetric
Levy driver with the corresponding constant generator. It does not
justify any singular Lyapunov formula; that is a separate obligation
for a proposed phase-origin hitting argument.

