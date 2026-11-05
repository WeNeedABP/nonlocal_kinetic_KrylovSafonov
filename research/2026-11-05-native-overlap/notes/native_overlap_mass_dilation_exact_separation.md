# Dilating the barrier mass and retaining the exact separation credit

Date: 2026-11-05. Author: `/root/native_overlap`, following a mass-dilation
suggestion from `/root`.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
The result sharpens physical finite-level separation. The kinetic
rescaling debit remains explicit, and no spatial overlap is proved.

## 1. A fixed mass multiplier

Use the SPC power barrier with fixed `0<beta<sigma<2` and
`gamma=2alpha<=beta/2`, but insert a fixed multiplier `L>=1`:

\[
 r_t=L(2+t)^{1/\sigma},\qquad
 y=\frac{x-tv}{1+t},\qquad
 R=\left(1+\frac{|y|^2+|v|^2}{r_t^2}\right)^{1/2},
\]

\[
 B_\alpha^L=1+\mathcal L_\gamma(r_t)+r_t^\gamma R^\beta.
                                                               \tag{MDS1}
\]

Retained source versions:

- SPC, `native_overlap_scaled_power_confinement.md`, blob
  `8c288a2bf43636b34d5ffd4afcc9c84c2ac4a302`.
- MTP, `native_overlap_merged_time_phase_barrier.md`, blob
  `b44b21627a56a54f3dcba9c6a8ce1b21124ad63b`.
- GMT, `native_overlap_global_minimum_time_budget.md`, blob
  `a06780d2e1010f836d7fdf24fc3ac23a3c4d737e`.
- FLR, `../../2026-11-04-window/challenge_native_finite_locus_reduction.md`,
  blob `9b1d427185a693d19b7930ff652bf8a839cddb37`.
- NCI, `../../2026-11-04-window/root_native_classical_failure_interface.md`,
  blob `c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8`.

Increasing the radial mass from `(2+t)^(1/sigma)` to `r_t` only
increases the merged log-power barrier used in MTP. Its domination
by `C_beta B_alpha^L`, proved by the product identity in SPC3, is
uniform in `L>=1`. Hence **one K independent of L** gives positive
native fields

\[
 h_{j,0}^L=W_j/\alpha_j+K B_{\alpha_j}^L,\qquad
 h_{j,1}^L=(1-W_j)/\alpha_j+K B_{\alpha_j}^L,
 \qquad h_{j,i}^L\ge B_{\alpha_j}^L.                    \tag{MDS2}
\]

Here `L` is fixed before choosing the original exterior/classical
diagonal. The fields retain their original rows and actual far
receivers. No new kernel, law, or exterior value is introduced.

## 2. Remove only the exact scalar time barrier

Define

\[
 p_{j,i}^L=h_{j,i}^L-K\mathcal L_{2\alpha_j}(r_t)
       =W_{j,i}/\alpha_j+K[1+r_t^{2\alpha_j}R^\beta].    \tag{MDS3}
\]

This removes a scalar function of time, not a spatial barrier. The
global minima and their relative excesses obey

\[
 m_{j,i}^L=\min_z h_{j,i}^L,\qquad
 n_{j,i}^L=\min_z p_{j,i}^L
          =m_{j,i}^L-K\mathcal L_{2\alpha_j}(r_t),
\]

\[
 e_{j,i}^L=h_{j,i}^L-m_{j,i}^L
          =p_{j,i}^L-n_{j,i}^L\ge0.                    \tag{MDS4}
\]

The source estimate for `p` is smaller than the source estimate for
the positive `h`. From SPC5, now with the dilated `r_t`,

\[
 |L_k(r_t^\gamma R^\beta)|
 \le C_\beta\Lambda r_t^{\gamma-\sigma}
 =C_\beta\Lambda L^{-\sigma}\frac{r_t^\gamma}{2+t}.
                                                               \tag{MDS5}
\]

Also `r_t'/r_t=1/(sigma(2+t))`; the exact SPC7 transport formula
is unchanged. Its bracket is bounded above by gamma, so

\[
 T(r_t^\gamma R^\beta)
 \le\frac{\gamma}{\sigma}\frac{r_t^\gamma}{2+t}.        \tag{MDS6}
\]

Consequently, on every fixed native source compact,

\[
 T p_{j,i}^L+L_{k_j}p_{j,i}^L
 \le K\left(\frac{2\alpha_j}{\sigma}
                      +C_\beta\Lambda L^{-\sigma}\right)
           \frac{r_t^{2\alpha_j}}{2+t}+o_j(1).         \tag{MDS7}
\]

The removed scalar term has zero velocity generator and its exact
time derivative has already been subtracted. It is not paid again.

At fixed `L` and fixed horizon, let the native parameters tend to
their limits in the recorded order. Write

\[
 \varepsilon_L=C_\beta K\Lambda L^{-\sigma}.
\]

The common epigraph limits satisfy

\[
 p_i^L=h_i^L-K\log r_t,\qquad
 T p_i^L+\mathcal M^-p_i^L\le\frac{\varepsilon_L}{2+t}.  \tag{MDS8}
\]

On each fixed time strip the fields `p_i^L` have a common finite
lower bound, since `h_i^L>=1`; they are still phase-coercive. Thus
subtracting the scalar does not invalidate the patched-test/Fatou
passage. In particular, it changes no centered velocity difference,
no minimizing phase point, and no relative receiving excess.

## 3. A small upper growth rate for the shifted minima

The minimum-envelope argument of GMT/NED applies to `p_{j,i}^L`
even though its lower bound need not be positive: every receiving
value is at least the **same global minimum** `n_{j,i}^L(t)`. The
adverse far-tail gap therefore still vanishes at a minimum.
After the same Helly/epigraph passage,

\[
 n_i^L(t)\le n_i^L(0)
                    +\varepsilon_L\log\frac{2+t}{2}.  \tag{MDS9}
\]

An upper bound for the time-zero minimum is uniform in `L`. The
original low anchor is `(x,v)=(0,0)` and the other anchor is unit
separated in STF's gauge, hence both have `|x|,|v|<=1`. At time zero,

\[
 R_{\rm anchor}^\beta
 \le\left(1+\frac{2}{L^2 2^{2/\sigma}}\right)^{\beta/2}
 \le1+C_\beta L^{-2}.
\]

The native anchor errors are chosen `o(alpha_j)` as in FLR. Taking
the fixed-L native limit in (MDS3) gives

\[
 n_i^L(0)\le2K+C_\beta K L^{-2}.                        \tag{MDS10}
\]

Combining,

\[
 n_i^L(t)\le2K+C_\beta K L^{-2}
                    +\varepsilon_L\log\frac{2+t}{2}.  \tag{MDS11}
\]

This is an **upper** bound. No uniform lower bound as `t` or `L`
increases has been proved. In particular the nonnegative receiver
defect `epsilon_L dt/(2+t)-Dn_i^L` can have substantial mass from
downward variation of `n_i^L`; its total mass is not asserted to be
small merely because `epsilon_L` is small.

## 4. Exact barrier credit in finite-level separation

The original FLR separation discarded its positive barriers. Here
retain them before taking logarithms. At any same time and any
finite points of the two limiting colors,

\[
 \log\rho_0(z_0,z_1)
 \ge-h_0^L(t,z_0)-h_1^L(t,z_1)
                 +K[B_0^L(t,z_0)+B_0^L(t,z_1)],        \tag{MDS12}
\]

where

\[
 B_0^L=1+\log r_t+R^\beta.
\]

For clarity, this is proved directly from the native complementary
deficits. Use common-subsequence epigraph recovery, and FLR's short
forward continuation to synchronize their times. The two recovered
heights converge to the chosen finite heights, and the explicit
barriers converge smoothly on their fixed source compact. Hence

\[
 W_j(z_{1,j})-W_j(z_{0,j})
 \ge 1-\alpha_j\{
       h_0^L(t,z_0)+h_1^L(t,z_1)
       -K[B_0^L(t,z_0)+B_0^L(t,z_1)]+o(1)\}.
\]

The right side is positive for large `j`. The native same-time
seminorm is `1+o(alpha_j)`. Comparing to
`(1+o(alpha_j))rho_0(z_{0,j},z_{1,j})^alpha_j`, taking logarithms,
and passing to the limit proves (MDS12). If the phase points were
equal, the same comparison would already be impossible; thus the
logarithm is legitimate. No term involving the chosen barrier is
silently dropped.

Write the finite relative heights as

\[
 e_i^L(t,z_i)=h_i^L(t,z_i)-m_i^L(t)\ge0.
\]

Since `m_i^L=n_i^L+K log r_t`, (MDS12) becomes

\[
 \log\rho_0(z_0,z_1)
 \ge-e_0^L-e_1^L-n_0^L(t)-n_1^L(t)
                         +K(2+R_0^\beta+R_1^\beta).   \tag{MDS13}
\]

Using (MDS11), and then only the inequality `R_i>=1`, gives

\[
 \boxed{\quad
 \rho_0(z_0,z_1)
 \ge \exp[-e_0^L-e_1^L-C_\beta K L^{-2}]
          \left(\frac{2+t}{2}\right)^{-2\varepsilon_L}.
 \quad}                                                \tag{MDS14}
\]

The favorable extra factor
`exp(K[(R_0^beta-1)+(R_1^beta-1)])` may be retained if useful.
Thus relative finite levels have a physical separation whose time
exponent can be made arbitrarily small by choosing one fixed large
`L`. This conclusion uses the actual original sharp modulus, not a
new modulus for the positive barrier fields.

## 5. The kinetic rescaling debit remains

Equation (MDS14) concerns the physical native gauge

\[
 \rho_0((x,v),(y,w))
  =\bigl(|v-w|^8+|x-y|^{8/(1+\sigma)}\bigr)^{1/8}.
\]

If the phase is rescaled by velocity factor `r_t` and spatial factor
`r_t^(1+sigma)`, then exactly

\[
 \rho_0^{\rm physical}=r_t\rho_0^{\rm scaled}.
\]

Consequently (MDS14) implies only

\[
 \log\rho_0^{\rm scaled}
 \ge-e_0^L-e_1^L-C_\beta K L^{-2}
       -2\varepsilon_L\log\frac{2+t}{2}
       -\log L-\frac1\sigma\log(2+t).                 \tag{MDS15}
\]

The usual natural time-`T` spatial scale `T^(1+1/sigma)` gives the
same logarithmic time debit, up to fixed-L and bounded-block
constants. Therefore small `epsilon_L` **does not** give a uniform
positive separation on expanding rescaled blocks. This is consistent
with the earlier AHB normalization ledger
(`../../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`, §AHB7).

The permissible order is: fix `L`, fix the horizon and source/receiver
compacts, take the native classical and alpha limits, then use the
resulting estimate. One may later choose a larger fixed `L` for a
new controlled comparison, or construct an explicitly stated
countable diagonal; no simultaneous `L_j`, horizon, alpha limit is
proved here.

## 6. Remaining task

This note removes avoidable positive time-barrier loss from physical
finite-level separation and isolates the unavoidable scaling term in
the current argument. It supplies no viable endpoint coverage,
common physical-time occupation, or collision trace. A closing use
would need a source-paid mechanism forcing the two finite relative
levels within the physical distance prohibited by (MDS14), with all
its parameter choices made in the allowed order.
