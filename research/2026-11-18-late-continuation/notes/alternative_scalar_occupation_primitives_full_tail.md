# Scalar occupation primitives: an actual refresh clock and all-inner-tail convergence

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **SOP31**, version 3.
Status: proposed complete auxiliary theorems; independent audit requested.
These concern ordinary-time integrals of scalar spatial projections,
not the joint time--position occupation density. No unrestricted
Hölder conclusion is asserted.

The refresh clock and time-erased scalar density theorem are already
proved in OST; they are not new results of this note. After the initial
draft, the complete OST, TPD and MFC antecedents were recovered and read.
The additions here are the L1 spatial **translation modulus** for
signed Lipschitz velocity moments and the **strong, quantitative
all-inner-tail comparison** of time primitives, with a common actual
stop. Those conclusions are not asserted in the inspected antecedents.

KWC/FVK block a generic projected vector endpoint even for freely
transported common sources. The present additions use the genuinely
stochastic law: its conditional nondegenerate velocity barrier and
OST's full small-jump martingale clock. No time-retaining density is
inferred from their erased-time conclusions.

Exact antecedents, all read completely at this use point:

- OST, `research/2026-11-08-endpoint-communication/notes/oscillation_partition_time_erased_spatial_density.md`,
  `c5797a8b33d7d6c8c57eddc1f406e256dc3e7277`.
- TPD, `research/legacy-root/notes/2026-10-27a/time_erased_projection_density_20261027a.md`,
  `2f18035b5d5d50bea2a50e4a7326f9326bd9c693`.
- MFC, `research/2026-10-28-continuation/source_moving_frame_coarea.md`,
  `676e0d3f6f971f02a76327051459da65298e5784`.

## 1. Setting and statements

Let `(X,V)` be an actual conservative kinetic law on `[0,H]`,
`X'=V`, with no continuous velocity martingale, zero symmetric-cutoff
drift, and predictable even jump density

\[
 q_t(w)|w|^{-d-\sigma}dw\,dt,\qquad
 0<\lambda\le q_t(w)\le\Lambda,\quad0<\sigma<2.
\tag{SOP1}
\]

Fix a unit vector e, a bounded Lipschitz function `psi:R^d->R`, a
stopping time `tau<=H`, and an `F_0`-measurable immutable initial weight
`0<=I<=1`. For a deterministic interval `J=[a,b] subset [0,H]`, put

\[
 \nu_J(B)=E\left[I\int_{J\cap[0,\tau)}
             \psi(V_t)1_{\{e\cdot X_t\in B\}}dt\right].
\tag{SOP2}
\]

All constants below are independent of the entrance law, J, tau, and
I. A stopping indicator may truncate a block; an arbitrary predictable
time weight is not silently substituted for this one stopping rule.

**Theorem A.** There are constants `kappa>0` and `C<infinity`, depending
only on the fixed tuple and H, such that `nu_J` has a density and

\[
 \|\nu_J(\cdot+h)-\nu_J\|_{\rm TV}
 \le C\|\psi\|_{\rm BL}|h|^b,
 \qquad
 b={\kappa\over(\kappa+1)(\sigma+1)}>0,
 \quad 0<|h|\le1.
\tag{SOP3}
\]

Here `||psi||_BL=||psi||_infinity+Lip(psi)`. The same exponent works
uniformly for every direction e. In dimension one this is a spatial
Besov bound for every stopped velocity moment integrated in time.

**Theorem B.** Suppose in addition that, for `0<epsilon<=1`,

\[
 q_t^\varepsilon(w)=a_0
 \quad\hbox{whenever }|w|\ge\varepsilon,
 \qquad a_0\in[\lambda,\Lambda].
\tag{SOP4}
\]

There is a coupling with the constant-row kinetic stable law
`(X^0,V^0)`, with exactly the same entrance and initial weight. Using
the **same actual stopping time tau** in both coupled occupations,

\[
 \sup_{J\subset[0,H]}
 \|\nu_J^\varepsilon-\nu_J^{0,\tau}\|_{\rm TV}
 \le C\|\psi\|_{\rm BL}\varepsilon^\theta,
 \qquad
 \theta={(2-\sigma)b\over2(1+b)}>0.
\tag{SOP5}
\]

For `tau=H`, the comparison is exactly the usual additive law with
the same entrance. For a varying physical exit, the comparison in
SOP5 retains that exit on the coupled probability space; it is not
asserted to equal an independently chosen exit of the additive path.
No number-of-shells constant occurs.

If the entrance velocity projection `e dot V_0` has a bounded density,
the direct argument in Section 6 improves SOP5 to the explicit rate

\[
 \theta_0={2-\sigma\over4\sigma+7}>0.
\tag{SOP6}
\]

That improvement uses only the bounded initial projection density,
the upper row bound, and the common-outer-jump coupling. It does not
assume a density of the actual phase law.

## 2. The actual velocity slab estimate

The projected velocity `U=e dot V` has a one-dimensional predictable
even stable-comparable row. Indeed integration in the orthogonal
mark coordinates gives bounds `c_(d,sigma) lambda` and
`c_(d,sigma) Lambda`; simultaneous reversal of all mark coordinates
gives evenness of the projected row.

Apply BCP30's nondegenerate stable barrier with deterministic mark
factor one. Its source is
`research/2026-11-18-afternoon-continuation/notes/scalar_all_order_broad_cohort_potential.md`,
blob `bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`, Sections 1--3.
For some `kappa_0>0`, uniformly in the entrance state,

\[
 P(|U_t-c|\le\delta\mid\mathcal F_0)
 \le C\min\{1,\delta^{\kappa_0}t^{-\kappa_0/\sigma}\}.
\tag{SOP7}
\]

One can read this directly from the same positive barrier with
`R_s^sigma=delta^sigma+A(t-s)`. It concerns the original conditional
law; neither a future-conditioned row nor a Lebesgue density is used.
Integrating SOP7 and choosing any

\[
 0<\kappa<\min(\kappa_0,\sigma)
\]

gives, uniformly in the level c,

\[
 E\int_0^H1_{\{|U_t-c|\le\delta\}}dt
                    \le C_H\delta^\kappa,
 \qquad0<\delta\le1.
\tag{SOP8}
\]

The strict choice avoids the harmless logarithmic endpoint. This is
the only non-elementary inherited estimate in Theorem A.

## 3. The inherited OST clock counting all coarse velocity refreshes

This is OST4--6, reproduced to specify the clock used in the new
translation and coupling estimates. OST already treats arbitrary
entrances, all stable orders, and the full predictable original law.

Fix `0<eta<=1`. Decompose the actual velocity into its compensated
small-mark martingale `M^eta`, with marks at most `eta/8`, and its
larger marks. Evenness makes the compensating drift on each finite
annulus exactly zero. Hence

\[
 E[M^\eta]_H\le C\Lambda H\eta^{2-\sigma},\qquad
 E N_{>\eta/8}\le C\Lambda H\eta^{-\sigma}.
\tag{SOP9}
\]

Start a block at zero. End it at the next larger mark or when
`|M^eta_t-M^eta_start|` first reaches `eta/2`, whichever comes first;
then restart, using the actual post-mark velocity. End the final block
at H. These are genuine stopping times. Between consecutive starts,
apart from their endpoint,

\[
                         |V_t-V_{T_k}|\le\eta.
\tag{SOP10}
\]

To count small-martingale exits, first stop after finitely many blocks.
The stopped martingale increments are orthogonal in L2. Every completed
small-martingale exit contributes squared increment at least eta^2/4,
whereas the expected sum of all squared stopped increments is at most
`E[M^eta]_H`. Adding the large-mark count and then removing the finite
block cutoff proves

\[
 E N_\eta\le1+C\Lambda H\eta^{-\sigma}.
\tag{SOP11}
\]

In particular the clock is finite almost surely. Infinite inner
activity is included in M^eta; it cannot be discarded between blocks.
The intervals are not conditioned to be quiet. SOP10 follows from
their actual stopping definition.

## 4. Monotone blocks give a spatial translation modulus

Choose `eta<=delta<=1/4`. Call block k good if
`|e dot V_(T_k)|>=2delta`. Intersect each block with the deterministic
interval J and with `[0,tau)`; the result is still an interval, possibly
empty. On a good resulting interval, `t -> e dot X_t` is strictly
monotone and has speed at least delta. Its time occupation therefore
has the ordinary one-dimensional change-of-variable density.

Write `v_k=V_(T_k)`, `u_k=e dot v_k`, and let `I_k` be the exact spatial
image of this truncated interval. Approximate its weighted occupation
by the step density

\[
                      {\psi(v_k)\over|u_k|}1_{I_k}(x).
\tag{SOP12}
\]

Changing variables back to time bounds the L1 approximation error by

\[
 C\|\psi\|_{\rm BL}{\eta\over\delta}
                  \times\hbox{length of the interval}.
\tag{SOP13}
\]

For example the denominator error is exactly bounded by the integral
of `|1-|e dot V_t|/|u_k||`, and the numerator error by
`Lip(psi)|V_t-v_k|`. No derivative with respect to a birth mark, an
entrance state, or a rough physical coefficient is taken.

On a bad block SOP10 implies `|e dot V_t|<=3delta`, so the expected
total bad occupation costs at most `C||psi||_infinity delta^kappa` by
SOP8. Each good step in SOP12 has spatial BV seminorm at most
`C||psi||_infinity/delta`. SOP11 consequently gives an expected BV
seminorm at most `C||psi||_infinity eta^(-sigma)/delta`.

The initial weight I may be inserted pathwise throughout: it is
constant on each path and bounded by one. Combining these observations,

\[
 \|\nu_J(\cdot+h)-\nu_J\|_{\rm TV}
 \le C\|\psi\|_{\rm BL}
 \left[\delta^\kappa+{\eta\over\delta}
             +{|h|\eta^{-\sigma}\over\delta}\right].
\tag{SOP14}
\]

The same approximations, first with delta small and then eta/delta
small, show that nu_J is a total-variation limit of densities. Thus it
is itself absolutely continuous; that fact was not assumed in writing
SOP14. Choosing

\[
 \eta=\delta^{\kappa+1},\qquad
 \delta=|h|^{1/[(\kappa+1)(\sigma+1)]}
\]

proves Theorem A. This construction also explains why an arbitrary
live time weight is excluded: on a monotone block it could select an
arbitrarily irregular subset of the spatial interval.

## 5. Coupling the entire inner tail

Under SOP4 the actual marks with size at least epsilon have the
deterministic constant-row compensator. On an enlargement, keep those
same outer marks and add an independent constant-row compensated
small-jump process with marks below epsilon. The resulting velocity
`V^0` is the additive stable velocity with the same V_0. This follows
either from the Poisson characterization of the deterministic outer
compensator or directly from its exponential characteristic
martingales; the increments are independent of the initial sigma
field. The construction is valid even if the original inner row is
only predictable.

The difference `M=V^epsilon-V^0` is a square-integrable martingale
containing only marks below epsilon. Doob's inequality gives

\[
 E\sup_{t\le H}|M_t|^2\le C_H\varepsilon^{2-\sigma},
 \qquad
 \sup_{t\le H}|X_t^\varepsilon-X_t^0|
                  \le H\sup_{t\le H}|M_t|.
\tag{SOP15}
\]

Both laws remain adapted to the enlarged filtration. In particular
the same actual tau is a stopping time for that filtration, and the
constant-row velocity still has its original characteristics there.
This is why Theorem A applies to both stopped occupations in SOP5.

Let `varphi_rho` be a scalar smooth probability mollifier. The common
stopping indicator and common initial weight allow the direct bound

\[
 \|\varphi_\rho*\nu_J^\varepsilon
          -\varphi_\rho*\nu_J^{0,\tau}\|_1
 \le C\|\psi\|_{\rm BL}
       (1+\rho^{-1})\varepsilon^{(2-\sigma)/2}.
\tag{SOP16}
\]

This uses only the Lipschitz change of psi and the L1 translation
bound for varphi_rho. The two unsmoothed errors cost C rho^b by SOP3.
Optimizing rho proves SOP5. Every constant treats the full set
`|w|<epsilon` together, including infinitely many shells.

## 6. A sharper direct rate for a bounded entrance velocity density

Assume the scalar entrance velocity density is bounded by D. The
additive projection has density at most D at every later time.
Partition `[0,H]` into deterministic cells of length at most h. Use
the global coupling-good event `sup|M|<=zeta`; its complement has
probability at most `C epsilon^(2-sigma)/zeta^2`.

A cell with left endpoint t_k is good if

\[
 |e\cdot V^0_{t_k}|\ge2\delta,\qquad
 \sup_{t\text{ in cell}}|V^0_t-V^0_{t_k}|\le\eta,
 \qquad \zeta\le\eta\ll\delta.
\tag{SOP17}
\]

Expected bad-cell length is bounded by
`C_H[D delta+h eta^(-sigma)]`. This is the additive density bound
and the stable conditional maximal bound, respectively. On a good
cell both scalar positions are monotone. Their weighted occupation
densities are close to constant-slope interval densities. The two
initial positions differ by at most H zeta and their endpoint errors
by at most `H zeta+C h eta`. Coarea therefore gives a per-cell
comparison at most `C||psi||_BL[h eta/delta+zeta/delta]`.

The same proof works when a cell is truncated by J and tau: the two
coupled time intervals are identical, and their endpoints retain the
same bounds. Summing cells and paying the complement of the global
coupling-good event yields

\[
 \sup_J\|\nu_J^\varepsilon-\nu_J^{0,\tau}\|_{\rm TV}
 \le C\|\psi\|_{\rm BL}
 \left[\delta+h\eta^{-\sigma}
       +{\varepsilon^{2-\sigma}\over\zeta^2}
       +{\eta\over\delta}+{\zeta\over h\delta}\right].
\tag{SOP18}
\]

Set `gamma=(2-sigma)/(4sigma+7)` and take

\[
 \delta=\varepsilon^\gamma,\quad
 \eta=\varepsilon^{2\gamma},\quad
 h=\varepsilon^{(2\sigma+1)\gamma},\quad
 \zeta=\varepsilon^{(2\sigma+3)\gamma}.
\tag{SOP19}
\]

All five terms in SOP18 are O(epsilon^gamma), which proves SOP6.
Fixed harmless factors ensure the strict inequalities in SOP17.

## 7. Relation to the stronger inherited space-only Krylov bound

The following consequence was added in version 2 before OST was
recovered. It is valid but weaker than OST10--12 and is **not new
progress**. OST directly chooses the velocity threshold as its block
scale and obtains

\[
 E\int_0^H1_{\{e\cdot X_t\in E\}}dt
       \le C|E|^{\kappa/(\kappa+1+\sigma)},
\tag{SOP23}
\]

after choosing the same admissible slow-slab exponent kappa. The
resulting weak-Lp exponent is `1+kappa/(1+sigma)`. OST also includes
fixed Galilean slopes, controlled moving frames, and an explicit
temporal-variation test interface. The proof below is retained only
to keep the relation between the translation decomposition and these
already established density bounds transparent.

The same decomposition gives more than a translation estimate. Its
expected good-block step density is bounded in L-infinity by
`C eta^(-sigma)/delta`, since each step has height at most C/delta and
the expected number of steps is bounded by SOP11. The residual has
L1 norm at most `C[delta^kappa+eta/delta]`. Consequently the unweighted
scalar spatial occupation of the original law satisfies, for every
Borel set E of scalar Lebesgue measure at most one,

\[
 E\int_0^H1_{\{e\cdot X_t\in E\}}dt
 \le C\left[\delta^\kappa+{\eta\over\delta}
                 +{|E|\eta^{-\sigma}\over\delta}\right]
 \le C|E|^b,
\tag{SOP21}
\]

with the same choice as in SOP14 and the same b. This is an actual-law
small-set estimate for scalar spatial sets independent of physical
time. It holds at every fixed admissible tuple, without the inner-tail
restriction SOP4 or an assumption on the entrance density.

Its nonnegative density belongs uniformly to weak
`L^(1/(1-b))(R)`, and hence to every strong `L^p` with
`1<p<1/(1-b)`. To see the weak bound directly, apply SOP21 to the
superlevel set of that density; the total mass bound H handles the
large-set and low-level regimes.

Unlike the translation modulus, SOP21 extends immediately by
domination to every actual measurable live weight `0<=J_t<=1`:

\[
 E\int_0^H J_t1_{\{e\cdot X_t\in E\}}dt\le C|E|^b.
\tag{SOP22}
\]

Bounded physical coefficient weights and bounded receiving labels may
also be inserted with their supremum norm. This extension does not
use a generator after conditioning or selection; it is simply a
nonnegative bound under the unchanged original law. It does not
extend SOP3 to such arbitrary weights, and it does not allow E to
depend on t.

## 8. Exact remaining limitation

For `tau=H` and fixed psi, SOP5 says that the time primitive of the
scalar projected moment converges in the norm of spatial measures,
uniformly over intervals. Any fixed BV time weight follows by
integration by parts. If the joint signed occupation difference is
convolved only in physical time at scale delta, its total variation
on the time--scalar-position strip is at most

\[
                  C(1+H/\delta)\varepsilon^\theta.
\tag{SOP20}
\]

Indeed use the uniform bound for its primitive and the L1 norm of the
time mollifier's derivative, keeping the terminal boundary term.
The sharper theta_0 may be used under Section 6's hypothesis.

One cannot remove the time convolution from this argument. Coarea
compares spatial occupation after changing from t to the inverse
crossing time. A bounded arbitrary test of both t and x can change
by order one under that small inverse-time displacement. Nor does
Theorem A concern the full spatial vector when d>1: one path's
ordinary-time image is then a curve, and the one-dimensional monotone
change of variables is unavailable for that vector.

Thus the actual full inner tail has no persistent effect on these
scalar time primitives, including compact smooth velocity moments.
The unresolved response can still involve increasingly fine physical
time dependence, joint spatial directions, or the rough source
coefficient itself. Joint time--position uniform integrability and
the source-sensitive native signed current remain open.

Version 1, blob `9975e5026ae4fc3a438d0ea0140becbee37f67f2`, is retained
at `../versions/alternative_scalar_occupation_primitives_full_tail_v1.md`.
Version 2 makes initial measurability explicit and adds Section 7's
small-set consequence of the already proved good-block decomposition.
Theorem A, Theorem B, their rates and their comparison conventions are
unchanged. Version 2, blob `ad2bd7b215a66271f5cb93e1a6cbe6d97defc876`,
is also preserved in `../versions/`. Version 3 corrects the provenance
after the complete OST/TPD/MFC source check: the refresh clock and
space-only integrability are inherited; the spatial translation bound
and full-inner-tail primitive-TV comparison are the proposed additions.
