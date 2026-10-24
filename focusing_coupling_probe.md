# Same-kernel coupling for the closed focusing family

**Status: CANDIDATE AUXILIARY RESULT.** The scalar-coupling construction used below is being independently reconstructed in `scalar_coupling_probe.md`; the kinetic calculation here is self-checked. This is a test of the N10 concentration mechanism against a same-kernel fractional-distance contraction. It is not the full target theorem: the estimate is aligned to one prescribed focusing horizon and does not supply SK1 at every later block start.

Write `sigma=2s`, in `d=1`. Fix `0<lambda<=Lambda`, a horizon `T>0`, and an increment-even scalar coefficient `b(t,y,z)` between lambda and Lambda. Assume it has a deterministic, base-independent even component `b_0(t,z)>=lambda`, with `b_0<=b`, and that the nonnegative remainder `b-b_0` vanishes for `|z|<delta_0`, for some `delta_0>0`. The actual kinetic process is then explicitly constructible from a time-inhomogeneous additive component and a finite-rate remainder. The corresponding velocity cutoff is bounded below by `delta_0/T` throughout the interval. This includes the finite-shell N10 examples: take the base-independent minimum of their coefficient over the phase y, which equals their constant additive coefficient off the finitely many microscopic shells. In the simpler special case `b=lambda` below `delta_0`, one may take `b_0=lambda` everywhere.

Consider the forward kinetic kernel

\[
k(t,x,v,w)=b(t,x+(T-t)v,(T-t)w),\qquad0\le t<T.
\tag{FC1.1}
\]

The precise coefficient at the single time T is immaterial. The coordinate

\[
Y_t=X_t+(T-t)V_t
\]

has zero transport drift and jump coefficient `(T-t)^sigma b(t,Y_t,z)` relative to `|z|^{-1-sigma}dz`. Thus it has a closed scalar Markov evolution: no hidden velocity is present in its coefficient. The N10 family has exactly this form, up to fixed structural rescaling of lambda and Lambda.

## FC1 — Scalar input and the coupling plan

The scalar input is the following cutoff-uniform coalescing coupling. For two starts of the same scalar evolution with coefficient between lambda and Lambda, there is a structural exponent

\[
0<\gamma<\min(1,\sigma)
\]

and a coupling whose difference D, until its meeting time, satisfies the Lyapunov drift

\[
\mathcal L^{\rm pair}|D|^\gamma
\le-c|D|^{\gamma-\sigma},\qquad D\ne0.
\tag{FC1.2}
\]

After meeting, identical scalar coefficients permit synchronous continuation. The construction uses a common stable baseline: from a nonzero difference a, the two shifted-minimum channels send the difference to 0 and 2a at equal rates `c_sigma lambda |a|^{-sigma}`. Their cost contribution is negative, proportional to `(2^gamma-2)|a|^{gamma-sigma}`. The unmatched even remainder contributes at most `C_sigma gamma Lambda |a|^{gamma-sigma}`, so a small structural gamma gives (FC1.2). The complete construction, not merely this generator algebra, is the scalar input.

Apply it to Y on `[0,T/2]`, including the deterministic time factor `(T-t)^sigma`. Let tau be its first meeting time and cap the scalar coupling at `T/2` if it has not met. On a meeting before that time, keep the Y increments synchronous for the rest of `[0,T]`. Because (FC1.1) depends on the phase point only through Y, the corresponding velocity increments can also be kept identical after meeting. Both kinetic marginals retain their actual laws. If no meeting has occurred by `T/2`, use any valid joint continuation, for instance independent future proposal noises.

Let `D_0=Delta x_0+T Delta v_0`, and let

\[
M_D=\sup_{0\le t\le\tau\wedge(T/2)}|D_t|.
\]

The scalar Lyapunov and stopping estimates imply, for all `p<gamma/sigma` and `q<gamma`,

\[
\mathbb P(\tau>t)
\le C\min\left(1,\frac{|D_0|^\gamma}{T^\gamma t^{\gamma/\sigma}}\right),
\qquad0<t\le T/2,
\tag{FC1.3}
\]

\[
\mathbb E(\tau\wedge T/2)^p
\le C_p\left(\frac{|D_0|}{T}\right)^{\sigma p},
\qquad
\mathbb E M_D^q\le C_q|D_0|^q.
\tag{FC1.4}
\]

The factor in (FC1.3) uses `(T-t)^sigma>=(T/2)^sigma` on this interval. If `D_0=0`, take tau=0 and synchronous scalar continuation immediately; all displayed estimates have their natural zero interpretation.

## FC2 — Exact kinetic error after an early scalar meeting

Set `a(t)=T-t`. Before meeting, `dD_t=a(t)d(Delta V_t)`. Integration by parts, valid for the cadlag semimartingales before `T/2`, gives

\[
\Delta V_t=\Delta V_0+\frac{D_t}{a(t)}
-\frac{D_0}{T}-\int_0^t\frac{D_s}{a(s)^2}\,ds.
\]

At an early meeting the value D_tau is zero, and subsequent velocity increments agree. Hence on `S={tau<=T/2}`,

\[
\Delta V_T=-\frac{\Delta x_0}{T}
-\int_0^\tau\frac{D_s}{(T-s)^2}\,ds,
\qquad
\Delta X_T=0.
\tag{FC2.1}
\]

In particular the hidden terminal velocity discrepancy is explicitly retained; scalar coalescence is not falsely identified with full phase-space coalescence.

Choose

\[
\beta=\frac{\gamma}{2(1+\sigma)}.
\tag{FC2.2}
\]

Use Holder exponents `(1+sigma)/sigma` and `1+sigma`. The powers of the two factors in `(tau cap T/2) M_D` are respectively `gamma/(2sigma)` and `gamma/2`, strictly inside the ranges in (FC1.4). Therefore

\[
\mathbb E[((\tau\wedge T/2)M_D)^\beta]
\le C\left(\frac{|D_0|}{T}\right)^{\sigma\beta}|D_0|^\beta.
\]

Using (FC2.1), subadditivity of the beta power, and `T-s>=T/2`,

\[
\mathbb E[\mathbf1_S|\Delta V_T|^\beta]
\le \frac{|\Delta x_0|^\beta}{T^\beta}
+C\frac{|D_0|^{(1+\sigma)\beta}}{T^{(2+\sigma)\beta}}.
\tag{FC2.3}
\]

## FC3 — Focus-aligned fractional-distance contraction

Let

\[
r=|\Delta v_0|+|\Delta x_0|^{1/(1+\sigma)},
\qquad T=Ar^\sigma,
\quad A\ge1.
\]

Then `|Delta x_0|<=r^(1+sigma)` and

\[
|D_0|\le(1+A)r^{1+\sigma}.
\]

On S the terminal kinetic distance is exactly `|Delta V_T|`, so (FC2.3) yields

\[
\mathbb E[\mathbf1_S d_*(Z_T,Z'_T)^\beta]
\le C A^{-\beta}r^\beta.
\tag{FC3.1}
\]

The failure probability from (FC1.3) satisfies

\[
\mathbb P(S^c)\le C A^{-\gamma/\sigma}.
\tag{FC3.2}
\]

The stable upper intensity bound and increment evenness give the usual marginal velocity maximal moments and integrated-position moments. For the coupled endpoints, without requiring independence or any special behavior on the failure event, they imply

\[
\mathbb E d_*(Z_T,Z'_T)^\gamma
\le C A^{\gamma/\sigma}r^\gamma.
\tag{FC3.3}
\]

To check the deterministic part of this estimate, subtract the common initial velocity: the velocity separation is at most r plus the two velocity noises; the deterministic terminal spatial separation is at most `r^(1+sigma)+Tr=(1+A)r^(1+sigma)`. Its kinetic root is bounded by a constant times `A^(1/sigma)r` for `A>=1`. The centered integrated stable noises have the same kinetic scale `T^(1/sigma)`. Since `gamma<sigma`, their indicated moments are finite with structural constants.

Holder's inequality, (FC3.2), and (FC3.3) give

\[
\begin{aligned}
\mathbb E[\mathbf1_{S^c}d_*(Z_T,Z'_T)^\beta]
&\le (\mathbb E d_*^\gamma)^{\beta/\gamma}
       \mathbb P(S^c)^{1-\beta/\gamma}\\
&\le C A^{(2\beta-\gamma)/\sigma}r^\beta
=C A^{-2\beta}r^\beta.
\end{aligned}
\tag{FC3.4}
\]

Together,

\[
\mathbb E d_*(Z_T,Z'_T)^\beta
\le C(A^{-\beta}+A^{-2\beta})r^\beta.
\tag{FC3.5}
\]

For a sufficiently large structural A, the coefficient is at most one half. All constants are independent of the shell number, frequencies, and microscopic cutoff in the closed focusing family. Thus N10's concentrated terminal receiving laws do not obstruct this focus-aligned same-kernel fractional-distance contraction.

## FC4 — Exact scope and missing full-class interface

The identity (FC2.1) uses two properties: Y has a closed scalar generator, and after the two Y values meet their entire future scalar kernels coincide. For a general kinetic kernel, its coefficient in Y coordinates also depends on the hidden velocity. Even at equal Y, the two coefficients can differ. Synchronous continuation then has the wrong marginal laws. OP4 in `overlap_probe.md` already gives an exact smooth scalar-increment example of this closure failure.

The contraction here is also aligned to one prescribed focus horizon T. After a block restart, the same kernel has not automatically acquired a new focus at the next planned block endpoint. Consequently (FC3.5) cannot be silently iterated as SK1, and it proves neither a full-class contraction nor the local Holder estimate with arbitrary bounded source. It is a concrete positive test of the known concentration mechanism, with its hidden terminal velocity error controlled explicitly.
