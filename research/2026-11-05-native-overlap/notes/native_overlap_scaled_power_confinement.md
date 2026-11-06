# Natural-scale power confinement with the same decaying native source

Date: 2026-11-05. Author: `/root/native_overlap`.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This strengthens confinement of native minimum locations. It does not
prove spatial overlap or the target Hölder estimate.

## 1. Fixed parameters and source versions

Use `sigma=2s`, `0<sigma<2`, and the original increment-even rows
`lambda<=k<=Lambda`. Fix once and for all a number

\[
 0<\beta<\sigma<2.
\]

For a target-structural statement one may set `beta=sigma/2`; then all
constants below depend only on the allowed tuple. Restrict the native
small parameter further so that `gamma=2alpha<=beta/2`, in addition
to the range in LPB/MTP. This only discards finitely large values of
the parameter tending to zero.

Inputs retained literally:

- MTP, `native_overlap_merged_time_phase_barrier.md`, blob
  `b44b21627a56a54f3dcba9c6a8ce1b21124ad63b`.
- Its parent audit,
  `../audits/root_audit_merged_time_phase_barrier.md`, blob
  `94ea913f5a6aa9c976bdedf4d62247590dcb7277`.
- LPB, `../../2026-11-04-window/core_log_power_positive_native_barrier.md`,
  blob `c591ecec4c62239a4c9f26567af3cba1280250a2`, especially its full
  radial absolute-curvature estimate LPB7.
- The native classical, original exterior, and sharp-seminorm orders
  in NCI/FLR, as recorded in MTP §1.
- GMT, `native_overlap_global_minimum_time_budget.md`, corrected blob
  `a06780d2e1010f836d7fdf24fc3ac23a3c4d737e`, for the resulting
  minimum/receiving budget. Its independent audit is pending when this
  note is written.

## 2. A power in the normalized phase variables

Write

\[
 r_t=(2+t)^{1/\sigma},\qquad
 y=\frac{x-tv}{1+t},\qquad
 R=\left(1+\frac{|y|^2+|v|^2}{r_t^2}\right)^{1/2}\ge1.
\]

Thus MTP's combined radius is `R_t=r_t R`. Define

\[
 B_\alpha(t,x,v)
 =1+\mathcal L_{2\alpha}(r_t)+r_t^{2\alpha}R^\beta,
 \qquad \mathcal L_\gamma(r)=\frac{r^\gamma-1}{\gamma}.
                                                               \tag{SPC1}
\]

On fixed compacts it converges smoothly to

\[
 B_0=1+\frac1\sigma\log(2+t)+R^\beta.                    \tag{SPC2}
\]

Also `B_alpha>=B_0`. The phase confinement is now polynomial in the
natural scaled variables, instead of logarithmic in those variables.

### Uniform domination of the native range

The exact product identity is

\[
 \mathcal L_\gamma(r_tR)
 =\mathcal L_\gamma(r_t)+r_t^\gamma\mathcal L_\gamma(R).
\]

For `0<gamma<=beta/2` and `R>=1`,

\[
 \mathcal L_\gamma(R)
 =\int_1^R u^{\gamma-1}du
 \le\frac{2}{\beta}(R^{\beta/2}-1)
 \le\frac{2}{\beta}R^\beta.
\]

Consequently the already range-dominating MTP barrier satisfies

\[
 \Psi_\alpha=1+\mathcal L_\gamma(r_tR)
 \le C_\beta B_\alpha,\qquad
 C_\beta=\max(1,2/\beta).                               \tag{SPC3}
\]

One fixed structural `K_beta` therefore makes the **original** native
deficits

\[
 H_{j,0}=W_j/\alpha_j+K_\beta B_{\alpha_j},\qquad
 H_{j,1}=(1-W_j)/\alpha_j+K_\beta B_{\alpha_j}
\]

satisfy

\[
 H_{j,i}\ge B_{\alpha_j}\ge B_0\ge1.                    \tag{SPC4}
\]

For example, if `K_M` works in MTP5, then
`K_beta>=C_beta(K_M-1)+1` suffices on the same fixed-alpha range and
after the same exterior/classical diagonal. This follows from the
explicit deficit bound `W_{j,i}/alpha_j>=-(K_M-1)Psi_alpha_j`.
It establishes positivity without evaluating a new row or changing
the field outside the source region. At each fixed alpha the power
`beta>alpha` also directly dominates the original exterior growth;
the classical index is chosen after the requisite radius.

## 3. Full velocity operator bound

The only velocity-dependent term in (SPC1) is

\[
 P_\alpha=r_t^\gamma R^\beta
          =r_t^{\gamma-\beta}R_t^\beta.
\]

Apply LPB7 at the **fixed** exponent beta. Since
`R_t^beta=1+beta L_beta(R_t)`, its full absolute centered-difference
integral, after the same completed square and bounded dilation as
MTP7, is bounded by `C_beta R_t^(beta-sigma)`. Hence

\[
 \int|\delta_q^2 B_\alpha|\nu(dq)
 \le C_\beta r_t^{\gamma-\beta}R_t^{\beta-\sigma}
 = C_\beta r_t^{\gamma-\sigma}R^{\beta-\sigma}
 \le C_\beta(2+t)^{\gamma/\sigma-1}.                     \tag{SPC5}
\]

Here `beta-sigma<0`, and the absolute integral includes every far
mark. Therefore every original admissible row satisfies

\[
 |L_k B_\alpha|
 \le C_\beta\Lambda(2+t)^{2\alpha/\sigma-1}.             \tag{SPC6}
\]

## 4. The expanding normalization does not create a growing source

Put `a_t=r_t'/r_t=1/(sigma(2+t))`. As `T y=-y/(1+t)` and `T v=0`,

\[
 T(R^2-1)
 =-2a_t(R^2-1)-\frac{2|y|^2}{(1+t)r_t^2}.
\]

Differentiating `P_alpha=r_t^gamma R^beta` therefore gives

\[
 TP_\alpha
 =r_t^\gamma a_t
       [(\gamma-\beta)R^\beta+\beta R^{\beta-2}]
  -\frac{\beta r_t^{\gamma-2}R^{\beta-2}|y|^2}{1+t}.
                                                               \tag{SPC7}
\]

Since `gamma<beta`, `R>=1`, and `beta<2`,

\[
 (\gamma-\beta)R^\beta+\beta R^{\beta-2}
 \le (\gamma-\beta)+\beta=\gamma.
\]

Discarding only the nonpositive last term of (SPC7),

\[
 TP_\alpha\le\gamma r_t^\gamma a_t.
\]

The scalar time term in (SPC1) has derivative
`T L_gamma(r_t)=r_t^gamma a_t`. Thus

\[
 TB_\alpha
 \le\frac{1+2\alpha}{\sigma}(2+t)^{2\alpha/\sigma-1}.
                                                               \tag{SPC8}
\]

Combining (SPC6) and (SPC8) proves

\[
 (T+L_k)B_\alpha\le C_\beta(2+t)^{2\alpha/\sigma-1},     \tag{SPC9}
\]

uniformly in time, phase, small alpha, and the original row. The
negative transport from the expanding normalization is what keeps
the normalized polynomial from creating an unbounded positive source.

## 5. Native consequence and explicit minimum locations

Carry out FLR's common epigraph extraction for the fields in (SPC4),
with the original classical index chosen after each required fixed
source and receiver compact. The resulting limits `H_i` obey

\[
 H_i\ge B_0,\qquad
 T H_i+\mathcal M^-H_i\le\frac{C_\beta}{2+t}              \tag{SPC10}
\]

at finite lower contacts. Every finite-level separation and actual
receiving-fiber implication of FLR remains valid, because the added
barrier is nonnegative and the original sharp native seminorm is
retained. This is a choice of a new positive representative of the
same native deficits; it is not a statement transferring estimates
between arbitrary laws.

GMT applies with its source constant changed to `C_beta`. If
`m_i(t)=min_z H_i(t,z)`, then

\[
 m_i(t)\le M_{0,i}+C_\beta\log\frac{2+t}{2}.             \tag{SPC11}
\]

At every minimizing point, (SPC2), (SPC10), and (SPC11) imply

\[
 R^\beta\le C_0+C_\beta\log(2+t).
\]

Consequently, for structural constants (including the fixed beta),

\[
 |v|+\left|\frac{x-tv}{1+t}\right|
 \le C(2+t)^{1/\sigma}[1+\log(2+t)]^{1/\beta},           \tag{SPC12}
\]

and

\[
 |x|\le C(1+t)(2+t)^{1/\sigma}
                         [1+\log(2+t)]^{1/\beta}.       \tag{SPC13}
\]

The same bounds hold on each fixed strip for all sufficiently large
native indices, with their vanishing source error retained. They
improve the much larger phase bound obtained by exponentiating the
logarithmic MTP coercivity.

## 6. Remaining obstruction and parameter order

The normalized minimum locations in (SPC12)–(SPC13) lie in a ball of
radius `O((log t)^(1/beta))`, not a uniformly bounded ball. A future
argument may not remove that residual growth or replace it by a fixed
compact without paying the relocation or receiving cost.

For each finite horizon, the native limit is taken after all its
fixed source/receiver compacts and then alpha tends to zero. The
prelimit source integral has the same exact expression as MTP17.
This note does not establish a simultaneous horizon/native-index
limit. It does permit a diagonal construction of the limiting fields
on all finite horizons, followed by use of (SPC12) at arbitrarily
large finite times.

The next mathematical action is to combine this explicit confinement
with a source-paid late-block/relative-minimum continuation. Even
with controlled centers, finite-height spatial overlap is still the
missing result; endpoint tubes and logarithmic receiving budgets do
not by themselves give that overlap.
