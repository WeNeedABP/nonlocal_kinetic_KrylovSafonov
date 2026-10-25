# One annular emission: exact receiving control and the remaining cone thickening

**Status.** Author-checked finite-scale probe. It uses the audited CDG/DGE
whole-solution budgets and retains all actual jumps after the distinguished
emission. It proves a receiving-velocity statement and a spatially thickened
cone statement, not a positive Lebesgue fraction for the unthickened high
set. The precise missing transfer is stated in AEG4.

## AEG1 — Actual high receiving points from a baseline annulus

Use the finite-cutoff setup of CDG/DGE, with `0<=u<=M`, a causal envelope
`u<=Gamma<=M`, and a pointwise source bound `H`. Write

\[
 H_\epsilon=H+C\Lambda M_2\epsilon^{2-\sigma}.
\]

Assume the spatial and velocity stopping boundary has `u=0`, as for a
compact obstacle stopped on a larger cylinder. Start at a point with
`u(z_0)>=M-eta`; a genuine high contact is a special case. Take an annular
radius `r` smaller than the fixed velocity margins and with
`r<=R/64`, and let `epsilon<r`. The obstacle support is contained in a
central ball of radius at most `R/2`, so CLM1 gives
`|D_v Gamma|<=2M/R` in the supergradient sense.

Split the truncated kernel exactly into an independent baseline Poisson
channel

\[
 \lambda\mathbf1_{r<|w|<2r}|w|^{-d-\sigma}\,dw
\]

and the nonnegative remainder. Its constant rate is
`b_r=c_(d,sigma)lambda r^{-sigma}`. Let `E` be its first emission time.
The emission mark is independent of the pre-emission history and has a
density bounded by `C_d r^{-d}` on the annulus.

Put `a=M/16`. Before the original label deficit `M-u` reaches `a`, one
has `D=Gamma-u<a` and `Gamma>=15M/16`. A baseline jump changes velocity
by at most `2r`; hence its envelope receiver value is at least `14M/16`.
If its receiving defect is less than `2a=M/8`, its original receiver value
is consequently at least `3M/4`.

The same optional-stopping argument as DGE2, applied directly to `M-u`,
gives

\[
 \mathbb P\{M-u\hbox{ reaches }a\hbox{ by time }T\}
 \le(\eta+H_\epsilon T)/a.
\]

DGE3 bounds bad receiving jumps, before this earlier stop, by
`(eta+H_epsilon T)/(2a)`. Therefore

\[
 \mathbb P\{E\le T,\ E\hbox{ occurs before domain exit},
                         u(Z_E)\ge3M/4\}
 \ge 1-e^{-b_rT}-24\frac{\eta+H_\epsilon T}{M}.
 \tag{AEG1.1}
\]

Events at the label stopping jump are included; overcounting them in the
failure bounds only weakens the displayed lower bound. The stopping
boundary has zero obstacle value, so a domain exit is also a label failure.

For `T=c r^sigma`, the first term is a structural positive constant.
If `eta+H_epsilon T` is sufficiently smaller than that constant times
`M`, (AEG1.1) supplies a structural positive mass of genuine high original
receiving points. Their spacetime location is the **actual pre-emission
spacetime location**, not Lebesgue measure in a transported cone.

## AEG2 — All subsequent actual jumps and a uniform free-flight error

After a good emission, continue the original truncated process, with all
of its actual remaining jumps. Outside the comparison cylinder it may be
extended by any admissible even kernel; the original equation is used
only until its stopping boundary. For any `0<p<sigma` and any lag `ell`,
the conditional martingale estimate is

\[
 \mathbb E\left[\sup_{0\le q\le\ell}
           |V_{E+q}-V_E|^p\mid\mathcal F_E\right]
 \le C_{d,\sigma,p}(\Lambda\ell)^{p/\sigma}.
 \tag{AEG2.1}
\]

This is uniform in the cutoff and in all predictable state dependence.
For a direct proof, split jumps at size `z/2`. The chance of a larger jump
is at most `C Lambda ell z^{-sigma}`. The remaining even compensated
jumps have second moment at most `C Lambda ell z^{2-sigma}`; Doob's
inequality gives the same upper bound for a maximal displacement of size
`z`. Integrating `min(1,C Lambda ell z^{-sigma})` against `p z^{p-1}`
proves (AEG2.1).

Since backward position transport is `X'=-V`,

\[
 \mathbb E\left[
 |X_{E+q}-(X_E-qV_E)|^p\mid\mathcal F_E\right]
 \le C\Lambda^{p/\sigma}\ell^{p(1+1/\sigma)}
 \qquad (q\le\ell).
 \tag{AEG2.2}
\]

For `ell=theta r^sigma`, this error scale divided by the free cone's
spatial radius `r ell` is `C theta^{1/sigma}`. It can be made a small
fixed fraction by choosing a fixed small `theta`, without suppressing
subsequent jumps. This is a transport-distance statement, not a density
bound for the actual endpoint.

## AEG3 — What the positive free-cone density really implies

Independently sample a lag `q` uniformly in `[ell/2,ell]`. Conditional on
the pre-emission state and emission time, the free endpoint is

\[
 (t_E-q,\ X_E-q(V_{E-}+w)).
\]

The map `(q,w)` to these `(t,x)` variables has Jacobian `q^d`. Thus its
free-cone distribution has density bounded by

\[
 \frac{C_d}{\ell(r\ell)^d}.
 \tag{AEG3.1}
\]

The same upper bound holds after mixing over the random pre-emission base.
Restricting to any event, including a good receiver and subsequent
survival, produces a subprobability measure dominated by this free
distribution. No inverse Jacobian for the actual rough evolution is used.

Suppose the good-emission probability in (AEG1.1) is at least `p_0>0`,
and choose `H_epsilon ell<=M/8`. Starting with value at least `3M/4`,
the whole-equation submartingale inequality gives, at every such lag,
an expected stopped value at least `5M/8`. Since exit has value zero
and `u<=M`, the probability of an alive value at least `M/2` is at least
`1/4`. Consequently the original high set

\[
\mathcal H=\{(t,x):\exists v\ \text{such that }u(t,x,v)\ge M/2\}
\]

is the projection of `{(t,x,v):u(t,x,v)>=M/2}`: the actual endpoint belongs to this projected
set with probability at least `p_0/4` on the good-emission submeasure.

For its spatial-only thickening

\[
 \mathcal H^{\delta,x}
 =\{(t,y):\exists x,\ |y-x|<\delta,\ (t,x)\in\mathcal H\},
\]

coupling the actual endpoint to its free counterpart using the same mark
and lag, then applying (AEG2.2), yields

\[
 \mathbb P\{\hbox{free endpoint}\in\mathcal H^{\delta,x}\}
 \ge\frac{p_0}{4}
      -C\Lambda^{p/\sigma}
           \frac{\ell^{p(1+1/\sigma)}}{\delta^p}.
 \tag{AEG3.2}
\]

Choosing `delta=C_(p_0,d,sigma,p) Lambda^(1/sigma)ell^(1+1/sigma)`
makes the right side positive. Combining with (AEG3.1) gives

\[
 |\mathcal H^{\delta,x}|
 \ge c_{p_0,d}\,\ell(r\ell)^d.
 \tag{AEG3.3}
\]

This is an exact positive Lebesgue statement about the thickened
projected high set. It does not assert that the unthickened set has
positive uniform measure, or that an entire original velocity fiber is
high at each of its points.

## AEG4 — The precise obstruction to the requested cone transfer

DGE's receiving measure is

\[
 \mathbb E\int dq\int
   \mathbf1_{\{\text{receiving defect is bad}\}}
      k(Z_q,w)|w|^{-d-\sigma}\,dw.
\]

Its spatial base is the actual `X_q`. Annular emission makes the velocity
receiver absolutely continuous on that same fiber. Subsequent actual
jumps move the spatial base, and the available comparison with free
transport is (AEG2.2). Neither estimate compares the original function
at `X_actual` and `X_free`. Removing `delta` from (AEG3.3) would require
exactly such a spatial comparison or an additional nonconcentration
argument. Arbitrarily fine unions of thin spatial strips can have
vanishing measure while their fixed spatial thickening fills the cone;
this elementary diagnostic is not asserted to solve the target PDE.

One can force exact free flight after the emission in a finite-cutoff
model by demanding no further upper-bound proposals. That construction
pays a factor of the form

\[
 \exp[-C\Lambda\ell\epsilon^{-\sigma}].
 \tag{AEG4.1}
\]

It vanishes as the cutoff is removed at fixed intrinsic lag. Even the
actual no-jump event has probability at most
`exp[-c lambda ell epsilon^{-sigma}]` while the full ellipticity bounds
apply, because its total truncated rate has that lower bound. Moreover,
the pathwise label/gap error probabilities must be smaller than that
rare-event factor to ensure a positive high-value intersection. The
cutoff error `M_2 epsilon^(2-sigma)` cannot supply a structural balance
when the original solution's Hessian is unrestricted. Thus the no-jump
replacement does not repair the uniform estimate.

The proved result retains all subsequent actual jumps and records exactly
where the remaining spatial thickening enters. It is substantive
whole-solution progress, but it does not close the target or the
unthickened transported-cone lemma.
