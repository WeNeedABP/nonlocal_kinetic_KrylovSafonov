# Terminal spatial uniform integrability for one affine spacetime phase

Version APT1, 2026-10-24. **Complete auxiliary candidate, author
reconstructed; whole independent review requested.** This consequence
is stronger than integrated projected occupation but remains confined
to the one-affine-spacetime-phase class. It does not contradict the
repository's full-class fixed-terminal focusing examples.

The dependency is the complete all-dimensional theorem
`affine_phase_occupation_all_dimensions.md`, frozen
`e7a88741b6391056a79111948bcbe9cafe9cc1c4`, reviewed in
`affine_phase_occupation_all_dimensions_audit.md`, frozen
`abfe405c531b11cc48cf560e50499221f6bd9f06`. It in turn uses the frozen
scalar source APO71593f11664fcca8abe8ee32dc977b33d26ca108. The author
of this note also authored those sources; a separate reviewer is
requested for the new terminal-time passage.

## APT1 — Statement for the actual custom cutoff family

Use APOD's actual laws in any d>=1, 0<sigma<2, with the original
coefficient

\[
 k(t,x,v,w)=A(at+b\cdot x,v,w),
 \quad a^2+|b|^2=1,
 \quad \lambda\le A\le\Lambda,
 \quad A(y,v,w)=A(y,v,-w).
\]

Use exactly the fixed all-offset dyadic a0 and the physical increment
cutoff k_delta of APOD1.2–3. The actual bounds are lambda/2,Lambda.
Let tau_D be exit from a fixed bounded spatial-velocity domain whose
velocities have |v|<=R. The coefficient profile is globally extended
as in APOD, so the process exists beyond any observation horizon.

For each fixed T0>0 there is a nondecreasing modulus omega_T0(m)->0
as m decreases to zero such that for every T0<=T<=1 and Borel
spatial set E,

\[
 \boxed{\quad
 \mathbb P_{t_0,x_0,v_0}
   \{T<\tau_D,\ X_T\in E\}\le\omega_{T_0}(|E|).
 \quad}
 \tag{APT1.1}
\]

It is uniform in delta, theta=(a,b), offset, coefficient A, the initial
state in D and the initial physical time. Constants depend only on
d,sigma,lambda,Lambda,T0 and the fixed domain. The domain stop can
only reduce the measure. No uniform joint endpoint density in (x,v)
is asserted, and no limiting rough process is assumed.

## APT2 — A killed good band has a physical terminal spatial density

Rotate spatial coordinates so b=B e1, as in APOD3. Fix one velocity
band J in v1 on which

\[
 0<d_J\le|a+Bv_1|\le D_J,
 \qquad a_0(v)=c_J|a+Bv_1|.
\]

Start at a deterministic state in this band, at elapsed time zero.
Stop at sigma_J, the first of its band exit and tau_D. The increasing
band clock is q=epsilon(y-y0), with epsilon=sign(a+Bv1), and z is
the d-dimensional transverse coordinate of APOD3. For every q>0
the killed joint endpoint measure in (z,v) has a density h_q(z,v),
with

\[
 \int h_q(z,v)dv\le C_J q^{-Q_d}
 \quad\hbox{for a.e. }z,
 \qquad Q_d=d(1+\sigma)/\sigma.
 \tag{APT2.1}
\]

The joint density is provided by APOD2–3; endpoint killing includes
BOTH the band and original comparison exit. A jointly measurable
version in (q,z,v) can be obtained by the Radon–Nikodym derivative
of the integrated endpoint kernel. Its marginal bound holds for
almost every (q,z), which is all the following occupation argument
requires.

Physical time has weight `dt=dq/|a+B V1|`, and the transformation
from (q,z) to (t,x) is affine with absolute Jacobian one. Thus the
physical joint occupation density is

\[
 H(t,x,v)=
 \frac{h_{q(t,x)}(z(t,x),v)}{|a+Bv_1|}
 \tag{APT2.2}
\]

on its surviving support, with zero elsewhere. Pathwise before exit,

\[
 q=\int_0^t|a+B V_{1,s}|ds\ge d_J t.
\]

Consequently the physical projected occupation density satisfies

\[
 \int H(t,x,v)dv
 \le C_J d_J^{-1-Q_d}t^{-Q_d}
 \quad\hbox{for a.e. }(t,x),\quad t>0.
 \tag{APT2.3}
\]

This is more informative than discarding a q-layer, because it retains
the pathwise relation between clock time and physical elapsed time.

It implies the same bound for EVERY positive deterministic terminal
time, not merely almost every time. Let g>=0 be continuous with
compact spatial support. Since X is continuous,

\[
 1_{\{T<\sigma_J\}}g(X_T)
 =\lim_{h\downarrow0}\frac1h
          \int_T^{T+h}1_{\{t<\sigma_J\}}g(X_t)dt
 \quad\hbox{almost surely}.
 \tag{APT2.4}
\]

If sigma_J=T the right side is zero; if sigma_J>T, survival persists
for a path-dependent positive interval. Bounded convergence and
APT2.3 therefore give

\[
 \mathbb E[1_{\{T<\sigma_J\}}g(X_T)]
       \le C_J d_J^{-1-Q_d}T^{-Q_d}\int g(x)dx.
\]

The law is defined past T, so no artificial terminal killing is used
in this time average. Approximation of Borel sets yields a spatial
density bound for the physically killed terminal law:

\[
 \mathbb P\{T<\sigma_J,X_T\in E\}
       \le C_J d_J^{-1-Q_d}T^{-Q_d}|E|.
 \tag{APT2.5}
\]

This holds uniformly from every starting state inside the band;
from outside, the killed event at positive time is taken to be empty.
It is also valid conditionally from a later starting time with the
same bounds.

## APT3 — Last-window localization uses only a forward maximal estimate

Fix T>=T0, choose h<=T0/2, and put s=T-h. Let I be the band J trimmed
by distance eta in v1. On the event

\[
 T<\tau_D,\quad V_{1,T}\in I,\quad
 \sup_{s\le t\le T}|V_t-V_s|\le\eta/4,
 \tag{APT3.1}
\]

the entire last window remains in J: for all such t,
`|V1,t-V1,T|<=eta/2`. This elementary implication does NOT condition
the dynamics backward from V_T. The complement of the maximal bound
has probability at most

\[
 C h\eta^{-\sigma},
 \tag{APT3.2}
\]

by the usual forward larger-jump count and small-jump martingale
maximal inequality, conditionally at time s. Its constant is uniform
in every initial state and the actual cutoff coefficient. Extending
the law globally allows this unconditional forward estimate even on
paths that later leave the comparison domain.

On (APT3.1), apply the band-killed estimate APT2.5 over duration h,
conditional on the actual state at s. Multiplying by survival up to
s and integrating that starting law gives

\[
 \mathbb P\{T<\tau_D,X_T\in E,V_{1,T}\in I\}
 \le C_J d_J^{-1-Q_d}h^{-Q_d}|E|
                                  +C h\eta^{-\sigma}.
 \tag{APT3.3}
\]

No endpoint density or independence of that incoming state is needed.
If it lies outside J, the window-confined contribution is empty.

## APT4 — Uniform removal of the bad terminal velocities

If b=0, the usual spatially homogeneous Fourier theorem gives the
stronger bound `C T^(-Q_d)|E|`, so suppose B=|b|>0. For any fixed
small r<=1/4, use the same finitely many dyadic bands as APOD4 which
meet |v|<=R and `|a+Bv1|>=r`. Their number is
`N_r<=C(1+|log r|)`, their lower clock speed is at least r/2, and
their upper clock speed is at most 2(1+R), uniformly in theta and
offset. Choose eta small compared with r, and trim them as above.

Use the TERMINAL TVB estimate, with the fixed actual bounds
lambda/2,Lambda. For T>=T0 its exponent kappa= sigma alpha>0 yields

\[
 \mathbb P\{T<\tau_D,|V_{1,T}-v_*|<\varepsilon\}
       \le C_{T_0}\varepsilon^\kappa
 \tag{APT4.1}
\]

for every center v_* and small epsilon. If the resonance region
`|a+Bv1|<r` intersects |v|<=R, then
`B>=3/[4(R+1)]`; otherwise its contribution is zero. Thus the
terminal resonance probability is at most `C_T0 r^kappa`.
The terminal boundary layers of velocity width eta cost at most
`C_T0 N_r eta^kappa`. Their centers can be arbitrary; TVB is uniform
in the center.

Apply APT3.3 to each of the remaining inner bands. All its density
constants are bounded by a finite structural C_r, independent of
theta, offset, delta and A. Consequently

\[
 \mathbb P\{T<\tau_D,X_T\in E\}
 \le C_{T_0}r^\kappa+C_{T_0}N_r\eta^\kappa
       +N_r C_r h^{-Q_d}|E|+C N_r h\eta^{-\sigma}.
 \tag{APT4.2}
\]

Given an accuracy epsilon>0, choose r, then eta, then
`0<h<=T0/2`, and finally a receiving-volume threshold. Each choice
is uniform in T>=T0 and all the stated parameters. The infimum of
these bounds and the trivial bound one defines omega_T0 and proves
APT1.1. The a0 function and law are fixed throughout; only this
analysis changes with epsilon or E.

In particular each killed terminal spatial measure is absolutely
continuous, and the whole family is uniformly integrable away from
the initial time. This asserts neither a uniform joint (x,v) density
nor a theorem for arbitrary measurable dependence on both t and x.
The previously constructed full-class terminal focusing kernels do
not have one fixed affine spacetime phase, so no contradiction with
those examples is inferred.
