# Scalar stable barriers with bounded predictable drift

Version BDS1, 2026-10-24. **New auxiliary candidate, author reconstructed;
independent review requested.** Root proposed extending the scalar
barrier to bounded drift, including the critical order sigma=1. This
note proves that extension and its nonlinear-phase consequence. The
critical-order proof uses a fixed-core square completion. A separate
counterexample explains why the generic bounded-drift assertion does
not extend below order one. No full projected occupation theorem is
claimed.

The scalar profile facts used below are those of TVB1 in
`terminal_velocity_barrier.md`, frozen
`46ebd30b42b974c06cb65a1b933ec09c62d2e3bf`, reconstructed in the
complete TAB audit `terminal_affine_barrier_audit.md`,
`529d2f51b0a15b689ec3491a262a765b19c80666`. The nonlinear primitive
interface is NPO2–NPO3 in `nonlinear_phase_occupation.md`, frozen
`08972a5d854e4b7884cec3529deb61c41c15024b`; that newer theorem has a
separate whole review in progress at the time of writing.

## BDS1 — Exact scalar process class and terminal conclusion

Fix 1<=sigma<2, 0<ell<=L, and B<infinity. Let Y be an actual scalar
pure-jump semimartingale, with zero continuous martingale covariance,
whose characteristics before a stopping time tau have drift beta_t
and predictable jump density k_t(z)|z|^(-1-sigma), satisfying

\[
 |\beta_t|\le B,\qquad
 k_t(z)=k_t(-z),\qquad \ell\le k_t(z)\le L.
 \tag{BDS1.1}
\]

Drift is measured under symmetric compensation. The coefficient may
depend on the whole underlying state and past; Y need not be a closed
Markov process. Assume the bounded C1-time/C2-space test Dynkin formula,
as holds for the actual cutoff processes and their projected coordinates
used below. No new existence theorem for a general rough scalar process
is asserted.

There are alpha>0 and C<infinity depending only on sigma,ell,L,B,
with alpha<1, such that for every 0<T<=1, 0<r<=1, deterministic
center c, and initial value,

\[
 \boxed{\quad
 \mathbb P\{T<\tau,\ |Y_T-c|<r\}
       \le C\left(\frac{r^\sigma}{r^\sigma+T}\right)^\alpha.
 \quad}
 \tag{BDS1.2}
\]

The analogous assertion holds conditionally from any starting time
when the same characteristic bounds hold after that time. The exponent
can be decreased if needed. For sigma>1 it can be chosen to be the
drift-free TVB exponent, with only C depending additionally on B; for
sigma=1 the construction below allows alpha also to depend on B.

## BDS2 — A fixed-core construction valid at order one

Let beta_0=1/2 and

\[
 \psi(z)=(1+z^2)^{-\beta_0/2}.
\]

There are a fixed z0>0 and positive structural constants c0,C0 such
that

\[
 \mathcal M^+_{\ell,L}\psi\le-c_0\ell\psi
                      \quad(|z|\le z_0),
 \qquad
 |\mathcal M^+_{\ell,L}\psi|\le C_0 L\psi
                      \quad(z\in\mathbb R).
 \tag{BDS2.1}
\]

For the core bound one can take z0=1/10: all centered second
differences there are nonpositive, and those with increment magnitude
between one and two are uniformly strictly negative. For the global
bound, split the absolute second-difference integral at increment one
and, for a large base point, at half its magnitude. The local Hessian
and the tail integral of `(1+z^2)^(-1/4)` give C psi(z). These are the
explicit TVB1 profile estimates; no drift or kernel continuity is used.

Put q=r^sigma+t and consider

\[
 U_r(t,y)=C_*\left(\frac{r^\sigma}{q}\right)^\alpha
                    \psi\left(\frac{y}{R q^{1/\sigma}}\right),
 \quad z=\frac{y}{R q^{1/\sigma}}.
 \tag{BDS2.2}
\]

To prove `partial_t U-M^+U-B|U_y|>=0`, after division by its positive
factor it is enough to show

\[
 -\alpha\psi-\frac z\sigma\psi'
       -R^{-\sigma}\mathcal M^+\psi
       -\frac B R q^{1-1/\sigma}|\psi'|\ge0.
 \tag{BDS2.3}
\]

For 1<=sigma<2 and r,t<=1, q<=2 and
`q^(1-1/sigma)<=2^(1-1/sigma)`. Denote
`B_*=2^(1-1/sigma)B` and b=B_*/R. Since
`psi'/psi=-beta_0 z/(1+z^2)`, completing the square gives

\[
 -\frac z\sigma\psi'-b|\psi'|
 =\beta_0\frac{z^2/\sigma-b|z|}{1+z^2}\psi
 \ge-\frac{\beta_0\sigma b^2}{4}\psi.
 \tag{BDS2.4}
\]

On the fixed core, the negative collision term in BDS2.1 therefore
pays the drift error as soon as

\[
 R^{2-\sigma}\ge
               \frac{\beta_0\sigma B_*^2}{c_0\ell}.
 \tag{BDS2.5}
\]

Increase R if necessary so R>=1 and this inequality holds. Outside
the core,

\[
 -\frac z\sigma\psi'\ge d_0\psi,
 \quad d_0=\frac{\beta_0 z_0^2}{\sigma(1+z_0^2)}>0,
 \qquad |\psi'|\le\frac{\beta_0}{2}\psi.
\]

Increase R again so that
`beta_0 B_*/(2R)<=d0/4` and `C0 L R^(-sigma)<=d0/4`.
Choose

\[
 0<\alpha\le
 \min\{1/2,d_0/4,c_0\ell R^{-\sigma}/4\}.
 \tag{BDS2.6}
\]

On the core, BDS2.4–BDS2.6 leave a positive margin. Outside it,
the dilation term pays the drift, positive collision part and alpha.
Thus BDS2.3 holds globally. The choice is possible because sigma<2;
in particular it works at sigma=1 for every finite B.

Finally take `C_*=1/psi(1/R)<=2`. Then
`U_r(0,y)>=1_(|y|<r)` and
`0<=U_r(t,y)<=C_*[r^sigma/(r^sigma+t)]^alpha`.

For the process, test with `U_r(T-t,Y_t-c)` and stop at tau and
compact localizing times. Its combined drift is at most

\[
 -\partial_t U_r+B|\partial_yU_r|+\mathcal M^+U_r\le0.
\]

The test is bounded and nonnegative, so localization can be removed
without a first-moment hypothesis. Discarding the nonnegative exit
value gives BDS1.2. This argument uses only the actual characteristics
and the bounded-test formula, not closure of Y.

## BDS3 — Above order one the original exponent can be retained

Suppose sigma>1 and let U_r^0 be the drift-free TVB barrier with
its exponent alpha_0. Its logarithmic derivative obeys

\[
 |\partial_yU_r^0|/U_r^0
       \le C(r^\sigma+t)^{-1/\sigma}.
\]

Set

\[
 F_r(t)=CB\int_0^t(r^\sigma+s)^{-1/\sigma}ds,
 \qquad \widetilde U_r=e^{F_r(t)}U_r^0.
\]

By positive homogeneity of the extremal and the displayed derivative
bound, `partial_t U_tilde-M^+ U_tilde-B|U_tilde_y|>=0`.
The time integral is uniformly bounded for t<=1:

\[
 F_r(t)\le\frac{CB\sigma}{\sigma-1}t^{1-1/\sigma}.
\]

Thus BDS1.2 holds with alpha=alpha_0 and an additional prefactor
at most `exp(CB sigma/(sigma-1))`. This estimate is not uniform as
sigma decreases to one. At sigma=1 the same integrating factor
would be logarithmically divergent as r decreases, which is why
the separate BDS2 construction is needed there.

## BDS4 — Nonlinear scalar phase occupation for sigma>=1

Let the actual kinetic process be stopped in D, and let psi(t,x) be
a deterministic C2 phase with all first and second derivatives
bounded on the relevant strip and

\[
 0<a_*\le|\nabla_x\psi|\le A_*.
\]

Normalize the resonance coordinate by its nonvanishing velocity
covector. Set

\[
 e(t,x)=\frac{\nabla_x\psi(t,x)}{|\nabla_x\psi(t,x)|},
 \qquad c(t,x)=\frac{\psi_t(t,x)}{|\nabla_x\psi(t,x)|},
 \qquad Y_t=e(t,X_t)\cdot V_t+c(t,X_t).
\]

Then Y has, before exit, predictable drift

\[
 e_t\cdot V_t+(D_xe\,V_t)\cdot V_t
                            +c_t+\nabla_xc\cdot V_t,
\]

whose magnitude is bounded by a fixed B depending on a_*, the first
and second derivative bounds, and R. At a velocity jump w, Y jumps by
`e(t,X_t) dot w`. Its projected scalar jump measure is even and
lies between
`ell|z|^(-1-sigma)` and `L|z|^(-1-sigma)`, with

\[
 \ell=c_{d,\sigma}\lambda,
 \qquad L=c_{d,\sigma}\Lambda.
\]

There is no continuous martingale part. The spatial coefficient has
finite variation along X, so the stated drift follows by the exact
product rule; no derivative of the kernel occurs. Changing symmetric
truncation conventions under projection adds no drift, by oddness.
The full original state may still enter the projected jump density;
the scalar theorem does not require otherwise.

The original resonance D psi equals `|grad_x psi|Y`. Thus its radius-r
slab is contained in the radius-r/a_* slab for Y. BDS1.2 and
integration in terminal time, with alpha<1, give (absorbing the fixed
a_* factor)

\[
 \mathbb E\int_0^{T\wedge\tau_D}1_{\{|D\psi(t,X_t,V_t)|<r\}}dt
 \le C\min\{T,r^{\sigma\alpha}T^{1-\alpha}\}.
 \tag{BDS4.1}
\]

Apply the bounded-primitive proof in NPO2 with
`kappa=sigma alpha` and `m=1+sigma` (which equals or exceeds two
in the present range). For every scalar Borel E,

\[
 \mathbb E\int_0^{T\wedge\tau_D}1_E(\psi(t,X_t))dt
 \le C\min\{1,|E|^{\eta_B}\},
 \quad \eta_B=\frac{\sigma\alpha}
                         {\sigma\alpha+1+\sigma}>0.
 \tag{BDS4.2}
\]

Its weak-L^q scalar-image density and conditional oscillatory
second-moment consequences follow exactly as in NPO3. For sigma>1
one may use the original projected drift-free exponent alpha_0.
For sigma=1 alpha may depend on B, so no numerical comparison with
the earlier Taylor exponent is asserted without comparing those
constants. The new mechanism uses only bounded drift and C2 phase
regularity, not a small remainder in a last-window Taylor expansion.

## BDS5 — Why generic bounded drift below order one is different

For 0<sigma<1, a bounded predictable drift can produce positive
occupation at a single point despite a full symmetric stable jump
measure. This is a scalar diagnostic, not a kinetic target example.

Let J be a symmetric sigma-stable process of intensity
`ell|z|^(-1-sigma)dz`, started at zero. It has finite variation on
each finite sample horizon. Fix B>0 and consider the dry-friction
equation

\[
 Y_t=J_t-B\int_0^t\operatorname{sgn}(Y_s)ds,
 \qquad \operatorname{sgn}(0)=0.
 \tag{BDS5.1}
\]

An explicit construction is available. Truncate J below epsilon;
between its finitely many jumps use the contraction flow
`y -> sgn(y)(|y|-Bt)_+`. For two truncations, the uniform difference
of their solutions is at most the total variation of the omitted
input jumps. That variation tends to zero almost surely, so the
solutions converge uniformly. Their drift integrals are uniformly
Lipschitz. A limit has bounded drift, equal to -B sgn(Y) off the
zero set by uniform convergence. On the zero set its absolutely
continuous derivative is zero almost everywhere, by the elementary
level-set property of a BV function; the input J has no absolutely
continuous part. Thus the drift is also zero there and BDS5.1 holds.
Monotonicity of sgn gives uniqueness for a common input. This
constructs an actual adapted scalar process with the full stable
jumps and bounded drift.

The BV chain rule for |Y| gives pathwise

\[
 B\int_0^T1_{\{Y_t\ne0\}}dt
     \le\operatorname{Var}_{[0,T]}J.
 \tag{BDS5.2}
\]

Indeed the absolutely continuous derivative is -B off zero and
zero at zero, and each jump of |Y| is bounded above by the absolute
input jump. The jump series is absolutely summable.

Choose a small fixed r0>0 so that the expected variation of the
jumps with |z|<=r0 is at most BT/4; it equals a constant times
`T r0^(1-sigma)`. With probability at least one half that variation
is at most BT/2. Independently, no jump with |z|>r0 occurs before T
with strictly positive probability. On the intersection, the full
variation is at most BT/2, and BDS5.2 leaves at least T/2 units of
time at zero. Consequently

\[
 \mathbb E\int_0^T1_{\{Y_t=0\}}dt>0.
\]

Fubini implies a positive-measure set of terminal times with a
positive atom at zero. Thus no positive-power terminal estimate
like BDS1.2 can hold uniformly for the generic bounded-drift class
when sigma<1. The drift here is a discontinuous scalar feedback;
this does not refute the separate nonlinear-phase estimates NPO or
NCT, nor the original kinetic problem with its exact zero-drift
velocity characteristics.

## Exact remaining scope

BDS supplies a terminal scalar barrier and a nonlinear scalar-image
occupation estimate at and above order one. It does not turn a
merely measurable conditional mean into a regular graph or recover
arbitrary subsets of time-position space from scalar images. The
full target remains open.
