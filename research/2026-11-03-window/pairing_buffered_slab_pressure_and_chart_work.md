# Buffered selected slabs have small stopped pressure and small whole original-profile chart work

Date: 3 November 2026. Author: `/root/intrinsic_pairing`.
The positive-age localization argument was independently reconstructed by
`/root` before this writeup. Status: written auxiliary theorem; full
independent audit requested. It does not prove macroscopic spatial
communication or the unrestricted target.

## BSP1. Exact original and selected laws, with a positive age

Let `P_i`, `i=0,1`, be the ORIGINAL scalar kinetic laws in the sharp-profile
construction, launched at physical time `a`, with the full stable even
lower/upper row on the retained horizon `[a,b]`. The actual initial label
is known at time `a`. Fix `t_*>0` with `a+t_*<b`, and retain only possible
GSL slabs whose left edge satisfies

\[
 s\geq a+t_*,\qquad [s,T]\subset[a+t_*,b],\qquad T-s=\ell h\leq1.
 \tag{BSP1}
\]

This is an allowed modification of the disjoint-first-source selection:
partition an initial portion of `[a+t_*,b]` into complete cells of length
`ell h`. For `h` small, their union has length at least
`(b-a-t_*)/2`. If the same deterministic source has rate `lambda_A`, the
sum of their weighted first-event probabilities is at least

\[
 q_*:=e^{-\lambda_A t_*}
       [1-e^{-\lambda_A(b-a-t_*)/2}]>0.\tag{BSP2}
\]

The event is still the FIRST source after the original time `a`.
GSL2's conditional submartingale inequality and disjointness now select
one COMMON buffered slab for both absolute and squared original errors,
with constant `e^ell/q_*`. No new source event or left marginal is
substituted. Every actual PRE/POST and original postfuture conclusion of
GSL/GSC is retained for this selected slab.

In particular, at its left edge the law is exactly

\[
 Q_i|_{\mathcal F_s}
 =P_i(\,\cdot\mid\hbox{no selected event in }(a,s]),
 \quad
 \frac{dQ_i|_{\mathcal F_s}}{dP_i|_{\mathcal F_s}}
 =e^{\lambda_A(s-a)}1_{\{\tau>s\}}.
 \tag{BSP3}
\]

It is bounded by `e^{lambda_A(b-a)}`, independently of `h`. The future
selected law is the actual residual row `K-j_A` up to its one forced
event, its original mark at that event, and the original full row
afterward. The two color experiments are independent copies in their
joint actual filtration.

## BSP2. The precise positive-age input is PTC5

The inherited PTC5.2, applied to the projection `X_s`, gives structural
`beta>0` and `C` such that

\[
 \sup_x P_i(|X_s-x|\leq r)
 \leq \min\{1,C[r/(s-a)^{1+1/\sigma}]^\beta\}.
 \tag{BSP4}
\]

Its proof uses the exact focal martingale
`X_r+(s-r)V_r` on `[a,s]`, the deterministic operational clock
`int_a^s(s-r)^sigma dr`, and the inherited scalar stable concentration
recursion. It applies to arbitrary actual predictable even rows with the
full lower/upper bounds; no density, moment, Markov, or coefficient
continuity hypothesis is used. Conditioning on the initial label preserves
those hypotheses, so it applies separately to `P_0` and `P_1`.

Combining (BSP1), (BSP3), and (BSP4) gives

\[
 \sup_x Q_i(|X_s-x|\leq r)\leq C_*r^\beta,
 \tag{BSP5}
\]

with the usual harmless minimum with one. Its constant depends on the
fixed positive age, macroscopic horizon, source rate, and structural row
data, but not on the selected slab length. This is a FIXED-TIME spatial
small-ball bound, not a time-collapsed moment estimate. It allows singular
left marginals.

For every pair of independently sampled left laws, including equal-color
pairs, conditioning on one left position yields

\[
 (Q_i\otimes Q_j)(|X_s-X'_s|\leq r)\leq C_*r^\beta.
 \tag{BSP6}
\]

Restriction to the genuine alive left population can only decrease this
positive probability.

## BSP3. Conditional pressure potential in the selected product filtration

Put `psi(v)=arctan v`,

\[
 D=X-X',\quad W=V-V',\quad
 C(V,V')=(V-V')[\psi(V)-\psi(V')]\geq0.
\]

For a nonnegative smooth probability density `g`, let `F'=g`, `0<=F<=1`.
The exact product `F(D)[psi(V)-psi(V')]` has streaming part
`g(D)C(V,V')dt`. Its residual bounded-test drifts are uniformly bounded.
Its two product endpoints are bounded by a constant. In the selected
product filtration there are at most TWO actual forced source events;
each bounded `psi` increment costs at most `pi`, regardless of its hazard
or incoming velocity. The remaining compensated martingale terms have
zero conditional mean after the usual bounded localization.

This reconstructs BCI15 in the precise form

\[
 \mathbb E\left[\int_S^Tg(D_t)C(V_t,V'_t)dt
                         \mid\mathcal F_S\right]\leq C_\psi
 \tag{BSP7}
\]

at EVERY actual bounded product-filtration stopping time `S`. The
constant is independent of the initial pair phases, source survival/born
flags, `h`, `g`, and the forced terminal hazard. The horizons here have
length at most one. Conditioning on both selected left histories is
therefore legitimate. No independent counterfactual postsource future
is introduced; the estimate concerns the two actual selected laws.

## BSP4. A pressure encounter requires a close LEFT pair

Kill each path at its OWN genuine fidelity stop and at its OWN genuine
velocity exit `|V|>R`, with fixed `K,R`. Denote their joint surviving
interval by `t<Theta`. Let the compact positive spatial observation
`varphi_e` be supported in `[-e,e]`, and put
`g_e=varphi_e*check(varphi_e)`, supported in `[-2e,2e]`.

For every alive pair,

\[
 |D_t-D_s|\leq2R\ell h\quad(s\leq t<\Theta).
\]

Consequently ANY contribution to its pressure clock implies the
LEFT-MEASURABLE event

\[
 E_{h,e,R}=\{|D_s|\leq2R\ell h+2e\}.\tag{BSP8}
\]

This localization is pathwise and uses the actual entire alive velocity
history, not an endpoint-only velocity truncation. Multiply (BSP7) at
`S=s` by the indicator of (BSP8), and dominate the killed positive
clock by the full actual selected clock. With (BSP6),

\[
 \mathbb E\int_s^\Theta g_e(D_t)C(V_t,V'_t)dt
 \leq C\,\mathbb P(E_{h,e,R})
 \leq C_*(Rh+e)^\beta.\tag{BSP9}
\]

The first multiplication is legitimate precisely because `E_{h,e,R}`
is known at the left edge. This is not a future event inserted into a
compensator. The argument pays every equal- and opposite-color pair,
with the same bound.

Let `nu` be the fixed mixture of the two genuinely alive populations,
and form its same-observation moments. The exact spatial overlap formula
is

\[
 \int_s^T\!\int \mathcal P_e(t,x)dxdt
 =\frac12\mathbb E_{\nu\otimes\nu}
       \int_s^\Theta g_e(D_t)C(V_t,V'_t)dt,
 \quad \mathcal P_e=\rho_eP_{\psi,e}-j_em_{\psi,e}.
\]

Thus

\[
 \limsup_{e\downarrow0}\int_s^T\!\int\mathcal P_e\,dxdt
 \leq C_*R^\beta h^\beta.\tag{BSP10}
\]

The mixture weights only improve the bound. The current and source have
not been replaced by an independently prescribed posterior.

## BSP5. Lawful common observation and the forward-pressure consequence

For each fixed spatial width, the alive moments have bounded velocities,
bounded convolved densities and locally integrable flux. BCI4 therefore
gives strong local convergence of every required moment product when
the COMMON time observation is removed. Endpoint leakage is removed
first for that fixed spatial width, retaining the true current faces.
Choose one diagonal that also meets KRC's profile-dependent temporal
modulus requirement. This proves (BSP10) for the exact joint observation
used to construct the MC chart; no arbitrary cross-time crossing bound
is assumed.

KRC's own-chart pair bounds, for the fixed original threshold strip, give

\[
 \int_{-L}^{L}|N_eh_{i,<r,e}|dr\leq C_{K,R,L}\mathcal P_e,
 \quad
 \int_{-L}^{L}|N_eh_{<r,e}|dr\leq C_{R,L}\mathcal P_e.
 \tag{BSP11}
\]

For every bounded receiving profile `|U(t,x,r)|<=B`, even when it varies
with the sharp family, (BSP10)--(BSP11) imply

\[
 \limsup_{e\to0}\int|N_e(h_{1,<r,e}-U(t,x,r)h_{<r,e})|
 \leq C_{K,R,L,B}h^\beta.\tag{BSP12}
\]

They also imply the stronger-for-this-purpose individual estimate

\[
 \limsup_{e\to0}\int|U(t,x,r)-i|\,|N_eh_{i,<r,e}|
 \leq C_{K,R,L,B}h^\beta.\tag{BSP13}
\]

Both are integrals in physical `dt dx dr`; division by `det DS` followed
by chart integration gives the same quantity. The intermediate receiver
term is now paid at fixed stops WITHOUT a spatial density or a uniform
modulus for the family of original profiles. This uses the positive-age
original law in an essential way, absent from PCT/SCP.

## BSP6. Whole own-chart original-U work, with actual sources and cutoffs

Assume the selected original profile has the paid GSC absolute/squared
departure, ORIGINAL receiving-energy, and TRUE distinguished POSTvalue
budgets `C Delta`. Keep the ball source used by BVT/BVW. On a fixed
sharp family one may take `Delta=alpha`, absorbing the fixed budget
constants; the genuine fidelity threshold is then `K Delta` and its
KRC clearance constants are unchanged up to that fixed rescaling of K.
On a fixed
physical receiving compact, the stable lower floor and bounded alive
velocities give the physical-current receiver estimate

\[
 \int |U-i|\,d|T_i|\leq C_{R,L}\sqrt\Delta.\tag{BSP14}
\]

This is PDT2--3/PWF3 applied to the stopped population. Stopping only
decreases its positive occupation and energy; the full original row
still supplies all receivers, and the genuine death is a separate
negative phase source. The vertical RHF component has the same bound
by its receiving-kernel domination on bounded departures.

The actual MC source clock decomposes into a regular time density
bounded by `C(1+h^-1)` and the time projection of the genuine death
measure. The regular part includes GSC's source intensity
`f_h<=C/h`, NOT its unbounded hazard; it may also include the optional
normalized-time clock. Write `epsilon_KR` for total death mass. GSC
optional fidelity and the selected maximal tail give

\[
 \varepsilon_{KR}\leq C/K+C R^{-\sigma}
 \tag{BSP15}
\]

in their stated bounded/weak-tail initial scope, with `R` larger than
the fixed source scale. The genuine post-death marks remain intact.

Use the exact matrix split

\[
 DS_e=\operatorname{diag}(a_e,1)+N_e+
                  \begin{pmatrix}0&0\\G_{1,e}&0\end{pmatrix}.
\]

The regular single/source terms are bounded by (BSP14) times
`C(1+h^-1)`. For the death-clock part, bounded `U` and the total phase
mass at each time give a bound `C_{L,B}epsilon_KR`; the scalar death
time measure may have atoms. It multiplies the density component,
so this rare-clock bound does not introduce an additional velocity
factor. With (BSP13), the current fidelity after the actual base push is

\[
 \int |U(G(y),r)-i|\,d|\widehat T_i|
 \leq C_{K,R,L,B}h^\beta+
       C_{R,L}(1+h^{-1})\sqrt\Delta+
       C_{L,B}\varepsilon_{KR}.
 \tag{BSP16}
\]

This is stated after the lawful observation limit for each fixed
original U. Physical base marks are retained, and MC's inverse-map
identity identifies them with `G(y)`, including completed source-time
fibers. No unproved forward representative at an atom is used.

The boundary has the following separately paid components:

* The actual extra ball-source CDF boundary has receiver error `C Delta`
  by BVW/BVT, evaluated at TRUE distinguished postvalues.
* The genuine post-death CDF boundary has receiver error at most
  `C_{L,B}epsilon_KR`, by its actual total variation.
* A smooth time cutoff with derivative `C/h` costs
  `C_{R,L}sqrt(Delta)/h` by (BSP14); its signed face is retained.
* Fixed smooth spatial and threshold cutoff derivatives cost
  `C_{R,L}sqrt(Delta)`. RHF's specified threshold gauge is unchanged.

Sharp initial or terminal faces are not declared small. The whole-work
assertion uses a smooth interior time cutoff and retains its derivative
face. The chart map does not multiply scalar boundary mass; it pushes
the complete source/cutoff measure with its original physical marks.

For the resulting localized normal current define intrinsically

\[
 \mathcal W_i=\operatorname{div}[(U\circ(G,\mathrm{Id}))\widehat T_i]
       -(U\circ(G,\mathrm{Id}))\operatorname{div}\widehat T_i.
\]

Subtract the constant label `i` in its exact distributional product.
For every fixed chart test `Phi in C_c^1`, (BSP16) and the complete
boundary ledger prove

\[
 |\langle\mathcal W_i,\Phi\rangle|
 \leq C\left[h^\beta+(1+h^{-1})\sqrt\Delta+
                         \Delta+\varepsilon_{KR}\right]
             \|\Phi\|_{C^1},\tag{BSP17}
\]

where the first two constants retain their displayed K,R,L,B dependence.
No derivative of the potentially sharp original U is estimated.

Choosing `h=Delta^p`, `0<p<1/2`, makes the non-death terms vanish for
each fixed K,R. Genuine death losses may then be sent to zero in their
explicit order. Charts belonging to different stopped laws are not
identified through an unproved transition map. A uniform K,R Lipschitz
bound for colored CDFs is not asserted by (BSP17).

## BSP7. The individual colored intrinsic work is also small on the slab

For `i!=j`, XBW1 gives

\[
 D W_{ij}=G_i\rho_{j,<r}+\rho_i j_{j,<r}-j_i\rho_{j,<r}.
\]

The distinguished source has zero local color-mass projection, so `G_i`
contains only genuine death on the interior. Integrating its product
against the other phase mass costs at most `C_L epsilon_KR`.
The streaming numerator is bounded, after threshold integration, by
the same opposite-color pair term paid in (BSP11); fixed clearance and
bounded velocities compare it to `C_{K,R,L} mathcal P_e`. Consequently

\[
 \|W_{ij}\|_{\rm TV,loc}
 \leq C_{K,R,L}h^\beta+C_L\varepsilon_{KR}.
 \tag{BSP18}
\]

Here local means the complete intrinsic work of the localized current,
with its cutoff boundary retained in the product convention. A cutoff
multiplies the work itself; its derivative cancels between the two
terms of `div(c_i T_j)-c_i div T_j`. Thus the new estimate concerns
the individual asymmetric pairing as well as the signed symmetric sum.

## BSP8. Exact improvement and remaining mathematical obligations

This closes the specific fixed-stop forward-pressure receiver payment
for a buffered selected short slab. It uses actual chronology,
positive-age ORIGINAL fixed-time PTC5, conditional pressure potential,
the true GSL left law, and the common KRC observation. None may be
replaced by a free-flight endpoint approximation or a density guess.

It does not provide positive overlap of the two left/source spatial
laws. A short-slab limit can still keep spatially separated color
populations while its receiving velocity law is mixed within each
color. The limiting normalized time/source clock need not restore
macroscopic spatial motion. It also does not identify a selected-law
own-chart current with EWR's ORIGINAL stable-copy/refitting current.
Actual macroscopic communication or that exact current transfer remains
to be proved. The unrestricted target is not resolved by BSP17.

## Sources inspected and versions

* PTC1--5: `research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, read in full.
* BCI3--8: `copy_bounded_moment_binary_current_interface.md`,
  `6df7a4e034721f2202fc7cced87ae58b2c8909b8`, read in full.
* GSL1--4: `trace_first_source_good_slab_fidelity.md`,
  `c31c759024c320ff67c7a42f009d2b4d97ddd1c7`, read in full.
* GSC1--6: `copy_good_slab_conservative_chart_and_energy.md`,
  `0d9f76549b6674b673ce454831ec78ad04db80bd`, read in full.
* KRC1--4: `entropy_fixed_stop_colored_cdf_chart.md`,
  `adaf278289aef39f6246b198691d3dfbe3ca9c47`.
* MC1--7, PWF1--5, BVT1--6, and the root closing interface check were
  inspected in their complete relevant statements/proofs.

The left-event pressure localization and its whole-work consequence are
derived here. Root is separately developing the full-tail first-velocity-
exit extension; this note's established scope retains fixed genuine R.
