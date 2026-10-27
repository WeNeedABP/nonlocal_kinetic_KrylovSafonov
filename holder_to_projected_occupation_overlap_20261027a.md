# Conditional Holder regularity forces uniform projected occupation overlap

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete conditional theorem, author checked; independent review requested.
This does not prove Holder regularity at an unproved order. It identifies
a converse interface to the canonical same-clock reduction, and supplies
an unconditional overlap consequence in the already established near-local band.

Inputs: the exact target in launch_message.txt; the audited TVA/TRC
classical-to-continuous-viscosity transfer; the finite-proposal actual
process construction in steering_classical_interface_20261026.md (SCI);
PH2 of projected_hitting.md; and canonical_same_clock_overlap_reduction_20261027a.md
(CSO). The strong Feller and viscosity arguments needed here are proved
below rather than assumed uniformly in the proposal rate.

## HPO1. Conditional theorem and its parameters

Fix \(d\geq1\), \(0<\sigma<2\), and physical ellipticity parameters
\(0<\lambda_0\leq\Lambda_0\). Assume the EXACT classical estimate in the
saved target is true for these parameters, with Euclidean exponent
\(\beta\in(0,1)\) and constant \(C_H\). By TVA it then holds, with the
same allowed parameter dependencies, for bounded continuous viscosity
Pucci sandwiches with bounded two-sided source.

Fix a compact initial-position ball \(B_{C_0}\) and a common initial
velocity probability law \(\varrho\), supported in \(B_{R_0}\).
For this conditional direction \(\varrho\) need not have a density.
There are fixed \(T,V_*,L_*,\kappa>0\), depending only on the displayed
data, such that the following is true.

Let \(K\) be any increment-even actual finite-proposal kernel with

\[
 \lambda_0|j|^{-d-\sigma}\leq K(t,x,v,j)
                  \leq\Lambda_0|j|^{-d-\sigma}.                \tag{HPO1.1}
\]

More precisely, a sufficient process class is

\[
                  K(t,x,v,j)=\mu_0(j)+D(t,x,v,j),              \tag{HPO1.2}
\]

where \(\mu_0\) is a state-independent even Levy density bounded above
and below by positive stable densities, \(D\geq0\) is Borel and even,
and its statewise rates have one finite upper bound \(N\).
An integrable dominating proposal density for \(D\) is assumed, as in
the SCI/TVA kernels. No constant in the conclusion depends on \(N\)
or on the small-jump cutoff. A baseline of the form
\(\lambda|j|^{-d-\sigma}-J(j)\), as in CSO, is allowed.

Take \(0\leq qT\leq1\). From either \(x^-,x^+\in B_{C_0}\), start at
the SAME physical time \(0\), with \(V_0\sim\varrho\), use backwards
drift \(X'=-V\), and kill at exit \(\eta\) from

\[
                         D_*=B_{L_*}\times B_{V_*}.
\]

The two discounted projected occupation measures

\[
 \nu^\pm(B)=\mathbb E_\pm
   \int_0^{T\wedge\eta}e^{-qs}{\bf1}_B(-s,X_s)\,ds             \tag{HPO1.3}
\]

obey

\[
                    (\nu^-\wedge\nu^+)
                       ([-T,0]\times B_{L_*})\geq\kappa.       \tag{HPO1.4}
\]

The same ONE kernel is used for the two starts. It is enough to specify
it on a neighborhood of the killed region and extend it admissibly
outside; the killed law is independent of the extension.

The hypothesis concerns the actual parameters \((\lambda_0,\Lambda_0)\).
For CSO's coarse residual class these are \((\lambda/2,\Lambda)\);
one must not silently assume the estimate at the smaller contrast
\((\lambda,\Lambda)\) instead.

## HPO2. Qualitative continuity of bounded occupation potentials

The initial purpose of (HPO1.2) is only to justify an actual process
and a continuous potential at each fixed finite \(N\). Its continuity
constants may depend on \(N\).

Let \(S_h\) be the additive kinetic semigroup with generator

\[
                         A_0=-v\cdot D_x+L_{\mu_0}.
\]

For each \(h>0\) it has an integrable phase density. Indeed the centered
kinetic increment has characteristic function

\[
 \exp\left[-\int_0^h\psi_0(\eta-r\xi)\,dr\right],
 \qquad
 \psi_0(\zeta)=\int(1-\cos(\zeta\cdot j))\mu_0(j)\,dj.
                                                               \tag{HPO2.1}
\]

The stable lower bound gives
\(\psi_0(\zeta)\geq c|\zeta|^\sigma\). For fixed \(h>0\),

\[
 \int_0^h|\eta-r\xi|^\sigma\,dr
                         \geq c_h|(\xi,\eta)|^\sigma.
\]

To see the strict positive constant, minimize the integral of a
nonzero affine function on the compact unit sphere in \((\xi,\eta)\).
Fourier inversion therefore gives a continuous phase density of
total mass one. Translation continuity in \(L^1\) implies that \(S_h\)
maps bounded Borel functions to uniformly continuous functions of
\((x,v)\). The affine free-transport shift in the starting coordinates
does not affect this conclusion for fixed \(h\).

For \(h\) in a compact positive interval, these density translation
moduli are uniform. One justification is dominated Fourier inversion,
continuity of the densities in \(h\), and Scheffe's lemma; the resulting
family is compact in \(L^1\). No claim of a modulus uniform as \(h\downarrow0\)
is needed.

Define the bounded Borel jump operator

\[
 B_t g(x,v)=\int[g(x,v+j)-g(x,v)]D(t,x,v,j)\,dj,
 \qquad \|B_t\|_{\infty\to\infty}\leq2N.
\]

Interlacing the additive process with the finite proposals constructs
the actual inhomogeneous law. Its bounded-perturbation insertion series
converges absolutely on every finite interval: the \(k\)-th norm bound
has the factor \((2Nt)^k/k!\). Equivalently this is the unique bounded
solution of the corresponding pointwise Borel Volterra equation.
This proves the Duhamel formulas below without requiring continuity of
\(D\) or a strongly continuous semigroup on all bounded Borel functions.

Fix a bounded Borel projected reward \(b(t,x)\in[0,1]\), supported in
physical times \([-T,0]\), and extend the coefficients admissibly to a
slightly larger time strip. Define, for \(t\geq-T\),

\[
 U(t,x,v)=\mathbb E_{t,x,v}
  \int_0^{t+T}e^{-qs}b(t-s,X_s)\,ds,\qquad U=0\quad(t<-T).
                                                               \tag{HPO2.2}
\]

The reward is zero outside its stated time support, so \(0\leq U\leq T\),
also for \(t>0\). Pointwise Duhamel gives

\[
 U(t)=\int_{-T}^t S_{t-r}
             [b(r)+B_rU(r)-qU(r)]\,dr.                         \tag{HPO2.3}
\]

Its integrand before the semigroup is bounded by
\(1+(2N+q)T\). To prove spatial/velocity continuity at a positive time,
split off \(t-\delta<r<t\). This part has norm at most
\(\delta[1+(2N+q)T]\). On the remaining part, the preceding positive-time
kernel translation modulus applies uniformly. First send the starting
phase displacement to zero, then send \(\delta\downarrow0\).
This proves uniform phase continuity for each \(t\), and uniformly for
\(t\) in a compact positive-elapsed-time interval.

For \(h>0\), (HPO2.3) also gives

\[
 U(t+h)=S_hU(t)+
   \int_t^{t+h}S_{t+h-r}[b(r)+B_rU(r)-qU(r)]\,dr .
\]

On compact phase sets \(S_hU(t)\to U(t)\) as \(h\downarrow0\), and the
integral tends uniformly to zero. The analogous comparison gives
left continuity. Only LOCAL uniform time continuity is asserted:
unbounded free transport in \(v\) would make global BUC time continuity
an unnecessary extra claim. At \(t=-T\), the bound \(U(t)\leq t+T\)
supplies continuity directly. Thus \(U\) is continuous on the required
whole-velocity time/spatial strip.

The same proof permits a bounded Borel reward depending also on \(v\).
The projected form is retained because that is the observation in CSO.

## HPO3. A viscosity sandwich for Borel coefficients and Borel rewards

Dynamic programming for the actual process gives, for every small
bounded stopping time \(\tau\),

\[
 U(z)=\mathbb E_z\left[
 e^{-q\tau}U(Z_\tau)+\int_0^\tau e^{-qs}b(Z_s)\,ds\right],
                                                               \tag{HPO3.1}
\]

where physical time decreases along \(Z_s\).
Consequently \(U\) is a continuous patched-test viscosity sandwich with

\[
     M^-_{\lambda_0,\Lambda_0}U-qU
                  \leq TU
                  \leq M^+_{\lambda_0,\Lambda_0}U+1-qU .
                                                               \tag{HPO3.2}
\]

Here the nonlocal extremals use the physical densities of (HPO1.1).
In particular the symmetric source bound is

\[
                              H\leq1+qT.                      \tag{HPO3.3}
\]

A direct stopped-test verification avoids evaluating a discontinuous
coefficient or reward at the touching point. Suppose a smooth \(\phi\)
touches \(U\) from above locally at \(z_0\), with a velocity neighborhood
\(B_r(v_0)\) on which \(U\leq\phi\). Patch the receiving test by \(\phi\)
inside this ball and by the actual \(U\) outside. Stop the process at
a small deterministic time or exit from a strictly smaller local phase
neighborhood, with velocity radius at most \(r/2\).

Apply discounted Dynkin to a smooth bounded extension of \(\phi\).
At a continuous exit, or a jump exit whose receiver is still in
\(B_r(v_0)\), the terminal difference \(U-\phi\) is nonpositive and
may be dropped in the upper inequality. At a jump receiver outside
\(B_r(v_0)\), retain the EXACT difference \(U-\phi\).
Such a jump has size at least \(r/2\) before the stop. Its finite-rate
Levy compensator therefore combines with the collision term for
\(\phi\) to give exactly the patched receiving test. No regularity
of \(U\) outside the ball is needed.

Use the upper ellipticity extremal at each occupied base and \(b\leq1\).
After division by the small deterministic time, the stopped interval
has relative length tending to one. The patched extremal converges to
its value at \(z_0\): near zero use the smooth test; away from zero use
continuity of \(U\), its bound, and dominated tail convergence. The
fixed patch boundary has zero receiving Lebesgue measure and is away
from the singular diagonal. This gives the upper inequality in
(HPO3.2). A lower test, retaining the same exact exit correction and
using \(b\geq0\), proves the lower inequality.

Thus neither continuity of \(K\) nor continuity of \(b\) is used.
The finite-proposal construction justifies the actual dynamic programming
and compensators. The source bound (HPO3.3) has no dependence on \(N\).

Apply the audited TVA transfer to (HPO3.2)--(HPO3.3). The assumed
classical Holder constants \(C_H,\beta\) now hold for \(U\), uniformly
over all the bounded Borel rewards and finite proposal rates.
An admissible extension beyond time zero permits an ordinary compact
TVA time neighborhood; it changes none of the values at times \(t\leq0\).

## HPO4. Scaling gives almost full overlap before killing

Write \(p=1+\sigma\). Let \(R\) be large, and set

\[
                              T=R^\sigma.
\]

Assume \(qT\leq1\). For every reward \(b\) as above, \(0\leq U\leq T\)
and \(H\leq2\). Apply the assumed estimate after the exact kinetic
rescaling

\[
 g(\tau,y,w)
       =U(-3T/4+T\tau,\ R^p y,\ Rw),\qquad 0\leq\tau\leq1 .
                                                               \tag{HPO4.1}
\]

The physical kernel keeps the same bounds \(\lambda_0,\Lambda_0\)
because \(T R^{-\sigma}=1\); the source scales by \(T\).
The times after zero use the extension of HPO2--HPO3 and zero reward.
The globally bounded potential remains at most \(T\).

If \(R\geq2R_0\) and \(R^p\geq2C_0\), both initial positions and every
initial velocity lie in the estimate's inner phase cylinder at
\(\tau=3/4\). Hence, for \(D_0=\max(1,2C_0)\),

\[
 \begin{split}
 |U(0,x^+,v)-U(0,x^-,v)|
 &\leq 3C_H T
                 \left({|x^+-x^-|\over R^p}\right)^\beta\\
 &\leq 3C_H D_0^\beta R^{-p\beta}T
                          =:\varepsilon_R T .                 \tag{HPO4.2}
 \end{split}
\]

This uses the Euclidean exponent in the original target directly;
no kinetic exponent conversion is hidden. Averaging over the SAME
initial velocity law keeps the bound unchanged.

Let \(\bar\nu^\pm\) be the UNKILLED projected occupation measures on
\([-T,0]\times\mathbb R^d\). Both have the same total mass

\[
                 m_T=\int_0^T e^{-qs}\,ds\geq e^{-1}T.
\]

Every bounded Borel test \(0\leq b\leq1\) is covered by (HPO4.2).
For the equal-mass measures, measure duality therefore gives

\[
 \sup_{0\leq b\leq1}
       \left|\int b\,d(\bar\nu^+-\bar\nu^-)\right|
                         \leq\varepsilon_R T,
\]
\[
          (\bar\nu^-\wedge\bar\nu^+)
                ([-T,0]\times\mathbb R^d)
                        \geq m_T-\varepsilon_R T.             \tag{HPO4.3}
\]

This is a TOTAL VARIATION statement about the actual common kernel,
not a weak-convergence or fixed-coarse-cell comparison.

Choose one fixed \(R\) large enough that

\[
 R\geq2R_0,\quad R^p\geq2C_0,\qquad
                   3C_H D_0^\beta R^{-p\beta}\leq{1\over4e}.
                                                               \tag{HPO4.4}
\]

All choices are now structural under the conditional Holder hypothesis.

## HPO5. Remove exits with a fixed larger domain

Choose a fixed \(A\geq4\) so large that

\[
                    C_{d,\sigma}\Lambda_0 A^{-\sigma}
                                                        \leq{1\over8e},
\]

with the PH2 constant, and put

\[
                  V_*=AR,\qquad
                  L_*=2(C_0+TV_*)+1.                         \tag{HPO5.1}
\]

The initial velocity support is inside \(B_{V_*/2}\).
If the velocity stays in \(B_{V_*}\) up to time \(T\), the position
cannot exit \(B_{L_*}\). PH2 gives for each initial law

\[
                  \mathbb P(\eta\leq T)
                 \leq C_{d,\sigma}\Lambda_0 T V_*^{-\sigma}
                 \leq{1\over8e}.                             \tag{HPO5.2}
\]

The killed occupation measure is dominated by its full counterpart,
and its removed mass is at most \(T\mathbb P(\eta\leq T)\).
For any positive measures \(\mu_i'\leq\mu_i\), deleting mass \(a_i\)
can reduce their common mass by at most \(a_1+a_2\); this follows
immediately by pointwise minima relative to a common dominating measure.
Therefore (HPO4.3)--(HPO5.2) imply

\[
 \begin{split}
 (\nu^-\wedge\nu^+)([-T,0]\times B_{L_*})
 &\geq {T\over e}-{T\over4e}-{2T\over8e}\\
 &= {T\over2e}.
 \end{split}                                                   \tag{HPO5.3}
\]

Thus HPO1 holds with \(\kappa=T/(2e)\). All exit receivers were
accounted for by comparing the actual full and killed occupation
measures. No boundary regularity or killed Dirichlet Schauder theorem
is needed.

For a CSO testing channel, its positive amplitude \(j_0\) can be chosen
small enough that \(q_JT\leq1\), while retaining the same nonzero
constant value on the required receiving increment annulus. This only
changes fixed constants in SAC's \(O(\alpha)\) upper bound.

## HPO6. Relation to CSO, the near-local theorem, and the remaining problem

CSO used horizon one for a definite canonical statement. Its proof works
with ANY prescribed finite horizon \(T\): WCR supplies the required fixed
backward strip, the clipping and joint TVA choices remain fixed before
\(\alpha\downarrow0\), PH2 is paid by a larger fixed velocity/domain
radius, and SAC's source debit is \(H_\alpha T=O_T(\alpha)\).
Thus HPO's large but fixed horizon is compatible with the failure
reduction. One must choose it before taking the zero-exponent limit.

At orders in the established near-local band for
\((\lambda_0,\Lambda_0)\), the Holder assumption is already a theorem.
HPO consequently proves an actual uniform positive same-clock overlap
for every finite-proposal kernel in that class, regardless of its
proposal rate. In particular this does not contradict the AVF terminal
focusing examples: common occupation overlap is a different statement
from a terminal Lebesgue density lower bound.

At an arbitrary lower order, HPO is a converse interface, not a new
proof of the missing estimate. Assuming Holder regularity at that
order to establish the CSO overlap and then citing the overlap to prove
the same regularity would be circular. The still open analytic task is
to obtain a uniform overlap bound independently, or to exploit the
extra structure of the failure-generated laws beyond general finite
proposal dynamics.

The qualitative Duhamel continuity alone cannot do this: its modulus
depends on \(N\), and the TVA cutoffs can make \(N\) arbitrarily large.
The conditional Holder estimate is exactly what removes that dependence
in HPO4.

