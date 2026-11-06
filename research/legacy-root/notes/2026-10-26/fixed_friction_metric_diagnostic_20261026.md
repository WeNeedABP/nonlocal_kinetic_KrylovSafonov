# Fixed friction does not repair the quadratic corrected-position metric

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: elementary checked calculation (self-review); a parked-method
diagnostic, not a no-coupling theorem or target counterexample.

Let D=X_0-X_1 and W=V_0-V_1 in d=1, with forward transport D'=W.
Consider the formal fixed-friction model

    dW=-qW dt+dM,   q>0 fixed,
    Y=D+W/q.

Then Y has no deterministic drift, and a velocity-difference jump z changes
`(Y,W)` by `z e`, where `e=(1/q,1)`. The proposed smooth homogeneous metric
is

    F(Y,W)=(Y^2+aW^2)^(alpha/2),   a>0, 0<alpha<min(1,sigma).

This note grants the drift only as an algebraic probe. A continuous drift
is NOT asserted to be absolutely continuous relative to the original pure
jump law, and no finite-reset realization is being claimed here.

## FFD1. The two basic matching jumps ask for incompatible weights

At W=0,Y!=0, the jump that sets Y to zero leaves W=-qY. It lowers F only
if `a<q^(-2)`. At Y=0,W!=0, the jump that sets W to zero leaves Y=-W/q.
It lowers F only if `a>q^(-2)`. Thus these two direct matching rules do
not give a simultaneous contraction for any single a.

The infinitesimal curvature gives the stricter versions of the same
conflict. At (Y,W)=(r,0),

    D_e^2 F=alpha r^(alpha-2)[a+(alpha-1)q^(-2)],

so it is negative only if `a<(1-alpha)q^(-2)`. At (0,r),

    D_e^2 F=alpha a^(alpha/2-1)r^(alpha-2)
                                [q^(-2)+(alpha-1)a],

so it is negative only if `a>q^(-2)/(1-alpha)`. Both conditions cannot hold.

## FFD2. A whole stable residual channel has a strictly positive angle

Take a nonzero phase vector z_*=(Y_*,W_*) satisfying

    Y_*/q+a W_*=0.

This is orthogonality to the noise direction in the quadratic metric.
Writing `Q_*=Y_*^2+aW_*^2>0`, one has for every real h

    F(z_*+h e)=[Q_*+(q^(-2)+a)h^2]^(alpha/2)>=F(z_*),

with strict inequality for h!=0. Therefore any nontrivial symmetric
stable residual jump channel acting in this direction has positive
generator at z_*. Its integral is finite because alpha<sigma at infinity
and sigma<2 near zero.

At the rescaled point r z_*, the full stable integral scales exactly as

    L_res F(r z_*)=c_* r^(alpha-sigma),   c_*>0.

The fixed friction contribution is

    -q W partial_W F(r z_*)
          =-q alpha a W_*^2 Q_*^(alpha/2-1) r^alpha.

Hence the positive residual term dominates as r decreases to zero.
Increasing one FIXED q cannot change this conclusion.

This refutes closure by this metric when the chosen coupling leaves such
a nonzero stable residual channel. It does not show that every possible
same-kernel coupling must leave that channel; that would be an additional
claim requiring its own proof.

## FFD3. Why substituting a scale-dependent q is a different problem

The displayed cancellation Y'=0 used q constant. If q depends on (D,W)
or on the intrinsic distance, transport differentiates q and jumps change
q as well. Both corrections must be included in a new generator.
Moreover q of order r^(-sigma) acts at the same scale as the original
stable jumps; a finite-rate realization requires a separate count,
likelihood and stopping calculation. The preceding algebra does not
provide one. The fixed-friction attempt is parked at this precise
small-scale angular obstruction.
