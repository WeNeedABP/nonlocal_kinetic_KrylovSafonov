# Nonlinear scalar phase occupation for the full kinetic kernel class

Version NPO1, 2026-10-24. **New auxiliary theorem, author reconstructed;
independent review requested.** This strengthens single-frequency
cancellation to an arbitrary-set estimate for the scalar image of
stopped occupation under a smooth nonlinear phase. It uses the exact
kinetic transport and the terminal affine bound. It does not establish
uniform integrability of the full time-position occupation measure.

Work in any d>=1, with 0<sigma<2 and fixed lambda,Lambda. The processes
are the actual global finite-remainder cutoff laws: full additive
lambda-stable velocity noise, arbitrary Borel increment-even residual
coefficients between the stable bounds, and exact `dX=V dt`.
Constants below are uniform in the physical cutoff and all coefficient
oscillations. Let tau_D be first exit from a fixed bounded phase-space
rectangle D, and let T<=1. Put R=sup{|v|:(x,v) in D}.

The load-bearing input is TAB5.3 in `terminal_affine_barrier.md`, frozen
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`, independently reviewed
in `terminal_affine_barrier_audit.md`,
`529d2f51b0a15b689ec3491a262a765b19c80666`. The last-window argument
below extends TNG3 in `terminal_nonlinear_graph_bound.md`, frozen
`fcf2fc5957e6124e56b687d773763916b551e28f`; its complete separate
review is `terminal_nonlinear_graph_audit.md`,
`f892fce7c95acd16528603ff6d8336231b821f87`. The oscillatory corrector
is the one used for affine chirps in RRP2. The arbitrary-set primitive
proof extends AP1 in `averaging_probe.md`, frozen
`4f11e8a0970433da58810c17ad0a5ed2713cc84f`, from affine moving
projections to the nonlinear phases below. It is written out here
and does not assume a general Fourier-decay-to-density implication.

## NPO1 — A nonlinear spatial covector can be frozen in the last window

Fix one exponent `1/(1+sigma)<p<=1`. Let
`a(t,x) in R^d` and `c(t,x) in R` be deterministic Borel fields such that

\[
 |a(t,x)|\ge a_*>0,
 \quad |a(t,x+y)-a(t,x)|\le H_a|y|^p,
 \quad |c(t,x+y)-c(t,x)|\le H_c|y|^p
 \tag{NPO1.1}
\]

for every t,x,y, with fixed constants. No time regularity is required.
Choose the structural TAB exponent 0<alpha<1 and put

\[
 b_0=\frac{\sigma(\alpha+1/p)}{1+\sigma+\alpha},
 \qquad
 \kappa_p=\frac{\sigma\alpha(1+\sigma-1/p)}
                         {1+\sigma+\alpha}>0.
 \tag{NPO1.2}
\]

For every deterministic start in D, every terminal time t>0 in the
available window, and 0<r<=1 with `r^b0<=t`,

\[
 \mathbb P\{t<\tau_D,
       |a(t,X_t)\cdot V_t+c(t,X_t)|<r\}
       \le C r^{\kappa_p}.
 \tag{NPO1.3}
\]

The constants depend on d,sigma,lambda,Lambda,a_*,p,H_a,H_c,R.
In particular they do not require an upper bound on a or a bound on c
itself. Integrating over a horizon at most one gives

\[
 \mathbb E\int_0^{T\wedge\tau_D}
 1_{\{|a(t,X_t)\cdot V_t+c(t,X_t)|<r\}}\,dt
       \le C r^{\kappa_p}.
 \tag{NPO1.4}
\]

The same statements hold after any deterministic time translation.

**Proof.** For a last window of length delta<=t, condition on the past
at s=t-delta and set `x_c=X_s+delta V_s`. The stable upper bound and
evenness give the conditional centered displacement tail

\[
 \mathbb P\{|X_t-x_c|>L\mid\mathcal F_s\}
       \le C\min\{1,\delta^{1+\sigma}L^{-\sigma}\}.
 \tag{NPO1.5}
\]

This follows by the larger-jump count and conditional small-jump
martingale maximal inequality, then exact integration of V-V_s;
it is the full calculation in TNG2 and needs no first velocity moment.

On survival, |V_t|<=R, so

\[
 |a(t,X_t)\cdot V_t+c(t,X_t)
       -a(t,x_c)\cdot V_t-c(t,x_c)|
       \le (R H_a+H_c)|X_t-x_c|^p.
 \tag{NPO1.6}
\]

The frozen covector and center are known after conditioning.
Normalize the covector by its length, which is at least a_*.
TAB5.3 with affine slope zero gives a terminal slab bound of at most
`C r^(sigma alpha) delta^(-alpha)`, uniformly in the frozen values
and starting state. If `H=R H_a+H_c>0`, choose
`L=(r/H)^(1/p)` in NPO1.5. A union bound gives

\[
 \mathbb P\{t<\tau_D,|a(t,X_t)\cdot V_t+c(t,X_t)|<r\}
 \le C r^{\sigma\alpha}\delta^{-\alpha}
       +C H^{\sigma/p}\delta^{1+\sigma}r^{-\sigma/p}.
 \tag{NPO1.7}
\]

If s>=tau_D the event is empty; otherwise conditional restart of the
actual process supplies these same bounds. Future survival is not
used to modify the law. With delta=`r^b0`, both powers on the right
equal kappa_p. If H=0, the frozen expression is exact and the same
conclusion follows using only its first term.

For time integration, discard the initial layer t<r^b0. Its length
is at most r^b0. In the stated range p<=1 and alpha<1,

\[
 b_0-\kappa_p
 =\frac{\sigma[(1+\alpha)/p-\alpha\sigma]}
          {1+\sigma+\alpha}>0,
\]

because sigma<2. Thus this layer is at most r^kappa_p. Applying
NPO1.3 at all remaining times proves NPO1.4, including horizons
shorter than the removed layer by the trivial time bound.

## NPO2 — Arbitrary scalar receiving sets for a nonlinear phase

Let psi(t,x) be real C2 on the observation strip, with

\[
 |\nabla_x\psi|\ge a_*>0,
\]

and with all first and second derivatives bounded by A_* there.
For a simple global formulation, assume these bounds on the whole
space for the relevant time interval; psi itself need not be bounded.
Only a fixed neighborhood of the stopped spatial rectangle is used,
so smooth extensions give the corresponding local formulation when
the same derivative and nonvanishing-gradient bounds hold on that
neighborhood and on the possible ballistic centers in NPO1.

Set

\[
 \kappa=\frac{\sigma^2\alpha}{1+\sigma+\alpha},
 \qquad m=\max\{2,1+\sigma\},\qquad
 \eta=\frac{\kappa}{\kappa+m}>0.
 \tag{NPO2.1}
\]

For every Borel E subset R,

\[
 \boxed{\quad
 \mathbb E\int_0^{T\wedge\tau_D}
          1_E(\psi(t,X_t))dt
       \le C\min\{1,|E|^\eta\}.
 \quad}
 \tag{NPO2.2}
\]

The constant depends only on the structural parameters, D,a_*,A_*.
It is uniform over all deterministic starts in D, all time windows
of length at most one, and all admissible coefficients and cutoffs.
For sets of infinite measure the assertion is the trivial time bound.

**Proof for smooth scalar data.** Put

\[
 D\psi=\psi_t+\nabla_x\psi\cdot v.
\]

NPO1 with p=1, a=grad_x psi and c=psi_t gives

\[
 \mathbb E\int_0^{T\wedge\tau_D}
          1_{\{|D\psi|<2\delta\}}dt\le C\delta^\kappa
 \quad(0<\delta\le1),
 \tag{NPO2.3}
\]

after adjusting constants when 2delta>1. Choose a smooth even chi,
zero on [-1,1] and one outside [-2,2], and let

\[
 b_\delta(z)=\chi(z/\delta)/z,
 \quad b_\delta(0)=0.
\]

It satisfies the derivative bounds `C delta^(-1-j)` for j=0,1,2.
Let g be a nonnegative smooth compactly supported scalar function
with 0<=g<=1, and define the bounded primitive

\[
 H(y)=\int_{-\infty}^y g(z)dz,
 \qquad \|H\|_\infty\le\|g\|_1.
\]

Use the test `F(t,x,v)=H(psi(t,x)) b_delta(D psi(t,x,v))`.
The exact transport derivative is

\[
 TF=g(\psi)\chi(D\psi/\delta)
       +H(\psi)b_\delta'(D\psi)T(D\psi),
\]

where

\[
 T(D\psi)=\psi_{tt}+2v\cdot\nabla_x\psi_t
                           +v^T D_x^2\psi\,v.
\]

This last quantity is bounded before exit. At a fixed t,x, D psi is
affine in v and H(psi) is independent of v. Projection of the stable
upper measure onto grad_x psi, or a direct linear change of increments,
therefore gives

\[
 |L F|\le C\|g\|_1\delta^{-1-\sigma}.
\]

The fixed function b_1 has uniformly bounded absolute stable second-
difference integral, so this bound uses only A_* and the stable upper
comparison. No coefficient derivative is involved. Stopped endpoint
values are bounded by `C||g||_1 delta^(-1)`, including velocity exit
overshoots. Dynkin and these bounds imply

\[
 \mathbb E\int_0^{T\wedge\tau_D}
      g(\psi)\chi(D\psi/\delta)dt
       \le C\|g\|_1\delta^{-m}.
\]

The complementary integral is at most C delta^kappa by NPO2.3.
Hence

\[
 \mathbb E\int_0^{T\wedge\tau_D}g(\psi(t,X_t))dt
       \le C\delta^\kappa+C\|g\|_1\delta^{-m}.
 \tag{NPO2.4}
\]

The bounded test is C1 in transport variables and C2 in velocity.
Localization first on compact phase space justifies Dynkin; all
transport remainder bounds are used only before exit. Neither the
original stable tail nor an exit overshoot is assigned a fictitious
zero test value.

**Passage to measurable sets.** For a finite-measure open O choose
smooth compactly supported functions g_n in [0,1], supported in O,
converging pointwise to 1_O, with integral at most |O|. Such a sequence
is obtained by a compact exhaustion of O and smooth cutoff functions.
Dominated convergence in occupation proves NPO2.4 for 1_O. Enclose
any Borel E in open sets of measure decreasing to |E|; positivity of
occupation gives the same bound for E. Optimize
`delta=|E|^(1/(kappa+m))` when 0<|E|<=1. For |E|=0 use the open
approximation and send its measure to zero; for |E|>1 use the time
bound. This proves NPO2.2 without presupposing that the scalar image
law already has a density.

## NPO3 — Density and conditional square-function consequences

The deterministic expected scalar image occupation measure

\[
 \nu_\psi(E)=\mathbb E\int_0^{T\wedge\tau_D}
                              1_E(\psi(t,X_t))dt
\]

is absolutely continuous. Its density belongs uniformly to weak
L^q with

\[
 q=\frac1{1-\eta}>1.
\]

Indeed apply NPO2.2 to the superlevel set of its density: if its
Lebesgue measure is finite, `lambda |E|<=C|E|^eta` bounds that
measure by `(C/lambda)^q`. Finite-measure truncations and monotone
convergence remove that restriction. Since the total mass is at most
one, integration of the superlevel bounds also gives a uniform strong
L^r norm for every 1<r<q. Thus NPO2 is stronger than a bound on
individual Fourier coefficients of this scalar image.

The same corrector with the bounded primitive
`H(y)=exp(i n y)/(i n)` gives, for every integer n>=1,

\[
 \left|\mathbb E\int_0^{T\wedge\tau_D}
                   e^{in\psi(t,X_t)}dt\right|
       \le C n^{-\eta}.
 \tag{NPO3.1}
\]

To verify this directly, bound the near-resonance contribution by
C delta^kappa and the remaining corrector terms by
`C n^(-1)delta^(-m)`, then choose
`delta=n^(-1/(kappa+m))`. The same estimate holds conditionally
from each deterministic time/state, with the phase restricted to the
remaining time interval and exit from the same rectangle.

This conditional uniformity yields a genuinely quadratic statement
for the random occupation integral itself. If

\[
 A_n=\int_0^{T\wedge\tau_D}e^{in\psi(t,X_t)}dt,
\]

then

\[
 \mathbb E|A_n|^2\le C T n^{-\eta}.
 \tag{NPO3.2}
\]

Expand the square into the two time-ordered integrals. At a time s
before exit, condition on the actual full state and apply NPO3.1 to
the remaining future integral. The factor
`exp(-in psi(s,X_s))` has modulus one, and the integral of the
survival indicator in s is at most T. The diagonal has zero
two-dimensional time measure. This proves NPO3.2. Only conditional
restart of the actual law is used; the phase need not be Markov.

Neither NPO3.1 nor NPO3.2 is used to infer NPO2. The latter was
proved with nonnegative arbitrary-set tests and outer regularity.

## NPO4 — What remains uncontrolled

The receiving set in NPO2 is a set of values of one fixed deterministic
smooth scalar phase. It is not an arbitrary set in (t,x). The
derivative and nonvanishing-gradient bounds on the phase are uniform
parameters, and a test phase adapted to finer receiving sets would
have to retain those bounds before this result could be applied.

The weak-L^q density is a density of the one-dimensional image
measure, not of the full projected occupation. Bounds for scalar
images or individual frequencies do not by themselves justify
summing all time-position frequency modes. No such summability
estimate or nonlinear reconstruction of arbitrary receiving sets
has been proved here. The result retains exact transport, so the
small-adapted-transport counterexample QTO is neither used nor
contradicted. Conditional-mean regularity and the original target
remain unresolved.
