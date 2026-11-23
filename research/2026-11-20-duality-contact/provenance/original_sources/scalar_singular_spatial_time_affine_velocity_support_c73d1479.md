# Singular spatial-time occupation has an affine velocity constraint

**MSR30 v2, 18 November 2026.** For any genuine kinetic law in the original
increment-even stable-comparable class, the singular part of its
`(t,x)`-occupation measure has conditional velocity supported on one
affine hyperplane. In one spatial dimension that conditional law is a
Dirac mass. This is an auxiliary structural theorem at every order and
contrast. It does **not** assert that the singular part vanishes.

Status: **recovered and independently reconstructed inherited result**, not new
mathematical progress. The exact theorem and Gaussian-weighted current proof
already appear in PSH, `projected_singular_velocity_hyperplane_20261027a.md`,
frozen blob `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`. Its quantitative
compensated-integrability extension is PWI,
`projected_weighted_compensated_integrability_20261027a.md`, frozen blob
`1d762b3b0f152ea96e8d4ef8a0125599f144223c`. Both were recovered and read
completely after the present independent reconstruction. The source interface
below was checked directly against the primary paper; this note preserves
that reconstruction and the precise unresolved jump-to-occupation boundary.
Independent root audit is pending. No formal verification is claimed.

## 1. The external theorem and its precise use

Primary source: G. De Philippis and F. Rindler, *On the structure of
A-free measures and applications*, Annals of Mathematics 184 (2016),
1017–1039, [arXiv:1601.06543v2](https://arxiv.org/abs/1601.06543).
The [author-hosted manuscript](https://cvgmt.sns.it/media/doc/paper/2912/AfreeMeasures.pdf)
was inspected on 18 November 2026. Corollary 1.13, on printed page 5,
states the following applicable form: a matrix-valued Radon measure
on an open subset of `R^n` whose row divergence is a Radon measure has
singular polar matrix of rank at most `n-1`. The measure-valued
right-hand-side extension is also explained in Remark 1.3, printed
page 2. No constant-rank hypothesis for the differential operator is
needed.

Below `n=d+1`, the matrix is a positive velocity-moment matrix, its
divergence is calculated explicitly using bounded classical velocity
tests, and its variation is equivalent to the `(t,x)`-occupation.
Those checks are essential: the result is not applied directly to a
phase-space measure or to a conjectured density.

## 2. Genuine laws and bounded moment currents

Let `I=(a,b)` be a finite open time interval. Let `(X_t,V_t)` be a
genuine conservative kinetic semimartingale with `X'=V`, no continuous
velocity martingale characteristic, zero velocity drift under symmetric
truncation, and predictable compensator

\[
 q_t(\omega,w)|w|^{-d-\sigma}\,dw\,dt,\qquad
 q_t(w)=q_t(-w),\quad 0\le q_t(w)\le\Lambda,\quad 0<\sigma<2.
 \tag{1}
\]

The lower ellipticity bound is not needed for this structural conclusion.
The row may depend on the entire original predictable history.
Define finite positive occupation measures

\[
 \mu(dt,dx,dv)=dt\,\mathbb P((X_t,V_t)\in dx\,dv),\qquad
 \rho(dt,dx)=dt\,\mathbb P(X_t\in dx).
 \tag{2}
\]

Disintegrate `mu=\rho(dz)\nu_z(dv)`, `z=(t,x)`, with `nu_z`
probability measures. Write `rho=rho^a+rho^s` relative to Lebesgue
measure on `I\times R^d`.

Choose a single strictly positive Gaussian weight

\[
 \chi(v)=e^{-|v|^2},\qquad a(v)=(1,v)\in\mathbb R^{d+1},
 \qquad \psi_j(v)=\chi(v)a_j(v),\quad j=0,\ldots,d.
 \tag{3}
\]

All `psi_j`, their first and second derivatives, and `v_k psi_j`
are bounded. The actual paired generator therefore satisfies

\[
 |L_{q_t}\psi_j(v)|
 \le C_{\psi_j,d,\sigma,\Lambda}
 \left(\int_{|w|\le1}|w|^{2-d-\sigma}\,dw
       +\int_{|w|>1}|w|^{-d-\sigma}\,dw\right)
 \le C_j
 \tag{4}
\]

uniformly over the phase and predictable history; constants can absorb
the displayed finite radial integrals. Symmetric pairing is retained
at small marks. The same boundedness makes the martingale formula
legitimate without any first or second velocity moment of the law.

Define the symmetric positive matrix-valued measure on spacetime

\[
 M(dz)=\int_{\mathbb R^d}
          \chi(v)a(v)\otimes a(v)\,\mu(dz,dv).
 \tag{5}
\]

It is finite because `chi(v)(1+|v|^2)` is bounded. For a compactly
supported smooth spacetime scalar test `phi`, the product martingale
formula for `phi(t,X_t)psi_j(V_t)` gives

\[
 \int \psi_j(v)
    [\partial_t\phi(t,x)+v\cdot\nabla_x\phi(t,x)]\,d\mu
 +\int_I\mathbb E[
       \phi(t,X_t)L_{q_t}\psi_j(V_t)]\,dt=0.
 \tag{6}
\]

Time faces are absent because `phi` has compact support in `I`.
In the ordinary-time integrals one may use `V_{t-}` or `V_t`.
The velocity factors multiplying spatial derivatives are bounded by
(3), so no hidden moment assumption is used.

Consequently, with rowwise spacetime divergence,

\[
 \operatorname{Div}_{t,x}M=B,\qquad
 B_j(dz)=dt\,\mathbb E[
       L_{q_t}\psi_j(V_t)\,\delta_{X_t}(dx)],
 \qquad |B_j|\le C_j\rho.
 \tag{7}
\]

The conditional value of the row need not be a function of `(t,x,v)`:
the expected signed measure in (7) is well defined directly from the
original law and its predictable compensator. In particular (7)
is a finite Radon measure and meets the source theorem's hypothesis.

## 3. The singular conditional velocity law

The density of `M` with respect to `rho` is

\[
 A(z)=\int\chi(v)a(v)\otimes a(v)\,\nu_z(dv).
 \tag{8}
\]

This is a finite positive matrix and `A_{00}(z)=int chi dnu_z>0`
at `rho`-almost every point. Hence `|A(z)|>0`, and

\[
 |M|=|A|\rho
\]

has exactly the same null sets as `rho`. Its singular part is
`|A|rho^s`, and its polar matrix is `A/|A|`.
Apply De Philippis–Rindler Corollary 1.13 to (7), with `n=d+1`:
for `rho^s`-almost every `z`,

\[
                  \operatorname{rank}A(z)\le d.
 \tag{9}
\]

Choose any nonzero vector `(c,b)\in ker A(z)`, where
`c\in R`, `b\in R^d`. Positivity of (8) gives

\[
 0=(c,b)\cdot A(z)(c,b)
       =\int\chi(v)(c+b\cdot v)^2\,\nu_z(dv).
 \tag{10}
\]

Since `chi>0` everywhere, `nu_z` is supported on
`{v:c+b\cdot v=0}`. Necessarily `b\ne0`: otherwise (10) forces
`c=0`, contradicting the choice of the null vector. Thus this is
a proper affine hyperplane, and it contains the **full** conditional
velocity support. A single positive Gaussian weight avoids a compact
exhaustion and any compatibility issue between cutoff-dependent
normal vectors.

For `d=1`, (9) has rank exactly one because `A_{00}>0`, and

\[
 \nu_{t,x}=\delta_{\bar v(t,x)}
       \quad\text{for }\rho^s\text{-a.e. }(t,x),\qquad
 \bar v(t,x)=\frac{A_{01}(t,x)}{A_{00}(t,x)}.
 \tag{11}
\]

The displayed ratio is a finite measurable representative on this
set; no regularity is asserted for it. Equivalently, the Gaussian
weighted conditional velocity variance vanishes on the singular part.

More generally, the portion of `rho` where the conditional velocity
support has full affine span is absolutely continuous in `(t,x)`.
This is a qualitative implication. It supplies neither a quantitative
density norm nor a uniform conditional covariance lower bound.

## 4. What the jump lower bound still has to prove

For the original class `q>=lambda>0`, actual jumps from any sender
have a receiving density in every nonempty open velocity set. It is
tempting to combine this with (11) and conclude `rho^s=0`.
That step has **not** been justified here.

An equality such as `V_t=bar v(t,X_t)` on a singular occupation
carrier holds at ordinary almost-every time. It does not automatically
hold at selected jump times. Nor does it imply that a jump landing
outside the graph spends a uniformly positive amount of ordinary time
outside the carrier. The graph may be highly irregular in both
physical time and position. A predictable-graph singleton argument
would silently replace an occupation identity by a jump-trace identity.

Even diffuse finite-rate marks do not remove all singular occupation.
For example, start at `X_0=V_0=0`, wait an exponential time of finite
rate `r`, then take a velocity jump with a smooth symmetric density.
Before that first jump there is the singular spacetime component

\[
       e^{-rt}\,dt\,\delta_0(dx),
       \qquad \nu_{t,0}=\delta_0.
\]

It obeys the structural conclusion. This toy law does not have the
original infinite-activity lower bound, and it is not a counterexample
to the original problem. It identifies the specific extra mechanism
the full lower bound must supply.

For a finite-rate increment process with diffuse marks, a smooth
initial velocity cohort has absolutely continuous spatial marginals
at positive times: condition on its finite list of proposal times
and increments. Every acceptance pattern is an affine free-transport
map of the initial phase, with a fixed translation on that measurable
pattern. Equivalently, after an actual first mark, the last positive
flight converts a receiving-velocity density to a position density.
The number of patterns and associated density bounds may diverge as
the inner mark cutoff is removed. The untruncated limit is precisely
where an additional argument is needed.

The next executable task is an actual-law jump-to-occupation rigidity
lemma: either prove that the infinite, nondegenerate diffuse jump
source cannot sustain the affine conditional support in (10), or
construct a genuine kinetic law showing that such singular spatial-time
occupation can persist. A proof must preserve the physical time and
the original row; replacing the continuation by an independent
translation would not settle this question.

The separate BCP30 broad-cohort potential bounds and CCD30 crossing
criterion remain valid auxiliary inputs. This rank statement does not
upgrade their Riesz estimates to densities and does not close CCD30's
critical uniform-integrability obligation.
