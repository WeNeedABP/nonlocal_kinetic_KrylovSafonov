# A common forecast decoder rapidly loses its lattice label

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **CFD35-common**.
Status: **written exact auxiliary test; independent audit requested**.

This tests the most direct common-state replacement of the colour-aware
forecast-lattice rules in FLR/FLV. It gives a positive mixing result for
the natural periodic phase code, while the added velocity-reset variance
tends to zero. It does not prove mixing for every common reset kernel or
for every nonperiodic common field, and it is not a theorem about the
classical target.

## 1. One actual state-dependent reset rule

Fix `0<sigma<2`, `c>0`, and a symmetric stable velocity process `J` with
generator `c PV int[phi(v+w)-phi(v)]|w|^(-1-sigma)dw`. Set

\[
 \Delta=1/N,\qquad r=r_N>0,\qquad L=\Delta r,
 \qquad t_j=j\Delta.
\]

For a real number `xi`, let `a(xi)` be the nearest of the two offsets
`0,1/2` modulo one:

\[
 a(\xi)=0\quad\text{when }\{\xi\}\in[0,1/4)\cup[3/4,1),
 \qquad a(\xi)=1/2\quad\text{otherwise}.
\]

This Borel tie convention satisfies
`a(xi+1/2)=a(xi)+1/2 mod1` even at the two boundaries.

At each reset time `t_j`, `j=0,...,N-1`, given the actual state, set

\[
 a_j=a(X_{t_j}/L),\qquad B_j=X_{t_j}+\Delta V_{t_j-}.
\]

Round `B_j` barycentrically to the two adjacent points of the **chosen**
lattice `L(Z+a_j)`, calling the sampled point `Y_j`. Thus
`E(Y_j | pre-reset state)=B_j`. Put

\[
 V_{t_j}=(Y_j-X_{t_j})/\Delta.
\]

Between these deterministic resets use
`dX=V dt`, `dV=dJ`. The randomizer used for barycentric rounding is fresh
and independent of future stable increments.

This is one kernel of `(t,x,v)` and has no initial-colour argument. Its
velocity increment is conditionally centred and has conditional variance
at most `r^2/4`. It preserves position exactly. In contrast, the literal
FLR rule fixes the offset externally for the whole coloured path. That
external label is deliberately absent here.

Compare two initial states

\[
 (X_0,V_{0-})=(0,0),\qquad (L/2,0).
\]

At the initial reset their forecasts are already points of their chosen
lattices, so their initial reset increments vanish. Their initial labels
are `a_0=0` and `a_0=1/2`, respectively.

## 2. Exact independent binary flips

Let

\[
 I_j=\int_{t_{j-1}}^{t_j}(J_s-J_{t_{j-1}})\,ds,
 \qquad 1\leq j\leq N-1.
\]

The deterministic flight and previous forecast reset give the exact
identity

\[
 X_{t_j}=Y_{j-1}+I_j.
\]

Since `Y_(j-1)/L` is an integer plus `a_(j-1)`, the decoder satisfies

\[
 a_j=a_{j-1}\mathbin{\oplus}\beta_j,
 \qquad \beta_j=a(I_j/L),
\]

where `oplus` means addition modulo one on `{0,1/2}`. The variables
`I_j` depend only on disjoint stable increments and are independent of
the prior reset history. Consequently the `beta_j` are independent,
identically distributed binary flips. If

\[
 p_\Delta=P\{a(I_j/L)=1/2\},
\]

then the decoder label is exactly the two-state chain with transition
matrix

\[
 \begin{pmatrix}1-p_\Delta&p_\Delta\\
                 p_\Delta&1-p_\Delta\end{pmatrix}.
\]

In particular, the probability of **never** changing its initial label
during the first `m` later resets is `(1-p_Delta)^m`, not an estimate
based on a union bound.

## 3. The flip rate is of order `Delta r^(-sigma)`

Stable stochastic integration gives

\[
 I_j=\int_0^\Delta(\Delta-u)\,dJ_u
 \quad\text{in distribution}.
\]

Thus `I_j/L` has exactly the law of the same stable process at time

\[
 \vartheta_\Delta=\frac{\Delta}{1+\sigma}\,r^{-\sigma}.
\]

Assume `Delta r^(-sigma)->0`. The flip set on the real line is

\[
 A=\bigcup_{k\in\mathbb Z}[k+1/4,k+3/4).
\]

There are structural positive constants such that, for all sufficiently
small `Delta`,

\[
 c_1\Delta r^{-\sigma}\leq p_\Delta
       \leq c_2\Delta r^{-\sigma}.                 \tag{C1}
\]

A direct proof avoids any finite first-moment assumption. For the upper
bound, `A` is disjoint from `(-1/4,1/4)`. Split the stable process at mark
size `1/16`: a large mark occurs with probability `O(vartheta)`, and the
compensated smaller marks have variance `O(vartheta)`, so Chebyshev gives
the same order for reaching distance `1/4`.

For the lower bound, require exactly one mark in `[3/8,7/16]` and no
other mark of absolute size greater than `1/16`. This has probability
at least `c vartheta` for small `vartheta`. Independently, the small-mark
martingale has absolute value at most `1/32` with probability tending
to one by its variance estimate. The resulting sum lies inside
`[11/32,15/32]`, a subset of `A`. Symmetry gives zero truncation drift.
This proves `(C1)` for every fixed order `0<sigma<2`, including orders
without a finite full first moment.

At any fixed positive fraction of the total horizon, `m` is comparable
to `1/Delta`; hence

\[
 (1-p_\Delta)^m\leq\exp(-c r^{-\sigma})\longrightarrow0.
                                                               \tag{C2}
\]

The expected number of decoder flips diverges at this same scale.
Small per-interval noise is therefore insufficient to maintain this
common feedback code over all physical times.

## 4. Exact forgetting of the natural periodic phase code

Define the post-reset quotient state

\[
 \xi_j=X_{t_j}/L\pmod1,\qquad
 \eta_j=V_{t_j}/r\pmod1.
\]

The reset formula implies

\[
 \eta_j=a(\xi_j)-\xi_j\pmod1.                     \tag{C3}
\]

The random choice of the adjacent integer lattice point has disappeared
from this quotient. Moreover

\[
 \xi_j=a_{j-1}+I_j/L\pmod1.                       \tag{C4}
\]

Let `nu` be the law of `I_j/L mod1`, and let `nu_(1/2)` be its half-period
translate. If `mu_j^0,mu_j^1` are the two quotient-state laws starting
from the two initial offsets, then for `j>=1` their signed difference is
the pushforward, under the injective graph map in `(C3)`, of

\[
 (1-2p_\Delta)^{j-1}(\nu-\nu_{1/2}).
\]

For the total-variation norm `sup_(|phi|<=1)`, this gives

\[
 \|\mu_j^0-\mu_j^1\|_{TV}
  =|1-2p_\Delta|^{j-1}\|\nu-\nu_{1/2}\|_{TV}
  \leq2\exp[-2p_\Delta(j-1)].                    \tag{C5}
\]

Thus the **entire natural phase quotient**, not just its binary decoder,
forgets the initial offset at every fixed positive macroscopic reset time.
Any common readout periodic in `x` with period `L` and in `v` with period
`r` is subject to this estimate at those reset times. This statement is
not about arbitrary nonperiodic readouts of the unquotiented phase.

For a particularly explicit smooth common candidate, take

\[
 g_\Delta(t,x,v)=\cos[2\pi(x/L+v/r)].
\]

Immediately after reset `j`, its value is exactly
`cos(2 pi a_j)`, namely `+1` or `-1`. Each decoder flip reverses this tag.
On any fixed interior time interval containing order `1/Delta` resets,
the probability that this field retains either prescribed initial tag
throughout the interval is at most `exp(-c r^(-sigma))`. In particular,
maximal tag retention fails even though ordinary-time noise estimates
may look small.

## 5. The reset variance can simultaneously vanish for every order below two

Let `M` be the sum of the actual reset increments. The conditional mean
is zero, and the coarse conditional variance bound gives

\[
 E\sum_j|\Delta V_j|^2\leq\frac{r^2}{4\Delta},
 \qquad E\sup_{t\leq1}|M_t|^2\leq\frac{r^2}{\Delta}.       \tag{C6}
\]

The stable process itself need not have a second moment; only the reset
martingale is used in `(C6)`. Relative to the same-initial-state untouched
reference,

\[
 V=J+M,\qquad X=X_0+\int_0^t(J_s+M_s)\,ds,
\]

so the corresponding phase differences also vanish in maximal mean
square whenever `r^2/Delta->0`.

For every `0<sigma<2`, choose

\[
 r=\Delta^a,\qquad 1/2<a<1/\sigma.
\]

Then both required conditions hold:
`r^2/Delta->0` and `Delta r^(-sigma)->0`. The two initial positions are
only `L/2` apart, and the reset perturbations are small, while the common
decoder and its natural phase quotient lose their original labels at
the exponential rate `(C2)--(C5)`.

## 6. Precise interpretation

This removes one concrete possible counterexample to the CSK common-kernel
reduction. A state-based decoder cannot simply replace the externally
retained FLR offset and inherit that offset's pathwise persistence. It
would have to correct repeated independent stable errors without being
given the original colour, and this particular decoder does not do so.

The result does **not** prove full unquotiented phase-law overlap. Coarse
integer coordinates can carry additional information, and no claim is
made that `(C5)` controls every possible phase code. No native source,
complementary field, or genuine contact-envelope representation is asserted
for the reset rule or the displayed cosine. A different common feedback
construction, or a general meeting theorem for all native contact laws,
remains a live question.

Antecedents: the literal forecast identity and barycentric reset of FLR35,
`root_forecast_lattice_velocity_reset_spatial_separation.md`, exact
`e326bd2fcc586280832b0e76adc77fe2ed87ba92`; the new common-state gate is
CSK35, `contact_common_state_reset_kernel_and_information.md`, exact
`07a01989fa2b64b228a860aaf9eac0c109190f45`. The decoder, independent-flip
reduction, and natural-quotient calculation above are the present test.
