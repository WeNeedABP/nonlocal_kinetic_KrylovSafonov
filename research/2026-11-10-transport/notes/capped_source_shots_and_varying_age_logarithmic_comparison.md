# Capped source shots permit a varying age with an explicit logarithmic comparison

Date: 2026-11-10 UTC. Author: `/root/old_prior_current`.
Abbreviation: **SAC**. Status: exact source/age ledger and conditional
comparison; audit requested. The common spatial current remains open.

A fixed source age already bounds the entire reversed spatial source by
an integrable linear risk clock. The construction below is needed only
if a later transport estimate requires the source age to decrease to zero
with the copy parameter. It caps the shots in an auxiliary population
weight. It neither kills nor changes the actual physical process.

## 1. Fixed age: the whole spatial source has an immediate upper sign

Use OMI's ordinary/recent mixture on the natural common law, with full
constant reset count `N`, rate `a`, receiver `eta`, and fixed horizon `T`.
For a spatial-only copy write `p=K m`, `P=K xi_h`, and let `U` be the
posterior of `P`. Its spatial source is `(p-P)/h`, so its Brier pairing is

\[
 S_h={\mathcal L_U(p)-r(P)\over h},\qquad
                    -S_h\le {r(P)\over h}.
 \tag{SAC1}
\]

The reverse physical direction on `c=L-tau` uses `-S_h`. Thus fixed
`h=h0>0` pays this source on the whole characteristic without an
absolute-refit estimate, a count cap, or a varying-age derivative.
The fine risk survives for fixed `h0` by the same-path comparison and
the finite second moment of `L_h0`; CWF supplies the stronger uniform
linear-fidelity version. This does not estimate the transport or copy
contribution to the current.

For reference, the componentwise mixture domination also gives
`S_h<=r(P)/(1-h)`. Indeed `P>=(1-h)p` implies
`L_U(p)<=r(P)/(1-h)`. These two opposite-direction bounds have
different constants; the reversed bound in SAC1 is not replaced by
the forward one.

## 2. Cap only the retained source shots

Fix an integer `K>=1`. All actual resets and all other physical jumps
continue as before. Retain only the first `K` reset shots in the weight

\[
 \begin{split}
 L_{h,K}(t)&=e^{-t/h}+(ah)^{-1}
       \sum_{1\le j\le K,\ S_j\le t}e^{-(t-S_j)/h},\\
 W_{h,K}(t)&=1-h+hL_{h,K}(t),\qquad 0<h\le1/2,\\
 \nu_{h,K,i}(t)&=E[L_{h,K}(t)1_{\{I=i\}}\delta_{Z_t}],\\
 \Xi_{h,K,i}(t)&=E[W_{h,K}(t)1_{\{I=i\}}\delta_{Z_t}].
 \end{split}
 \tag{SAC2}
\]

Then

\[
 1-h\le W_{h,K}\le1+K/a,
 \qquad W_{h,K}\le W_h\le1+N_T/a.
 \tag{SAC3}
\]

Unlike the uncapped mixture, the capped population need not have constant
mass: `E W_(h,K)<=1`. Its initial measure is exactly the original birth
measure because `W_(h,K)(0)=1`. Binary risk below is homogeneous in
these finite masses, so no mass renormalization is introduced.

Let `m_<K(t)` be the actual spatial population with `N_(t-)<K`, and
let `m_>=K=m-m_<K`, retaining both colors. The true receiving product
rule gives

\[
 (\partial_t-A^*)\Xi_{h,K}
                   =m_{<K}\otimes\eta-\nu_{h,K}.
 \tag{SAC4}
\]

Only the extra shot is capped; the ordinary generator `A` remains the
full original natural generator after the Kth event as well. Writing
`xi_(h,K)=pi_x Xi_(h,K)` and `n_(h,K)=pi_x nu_(h,K)`, spatial
projection is exactly

\[
 \partial_t\xi_{h,K,i}+\operatorname{div}\mathcal G_{h,K,i}
  ={m_i-\xi_{h,K,i}\over h}-m_{\ge K,i}.
 \tag{SAC5}
\]

For a common spatial-only copy, let `P=K_tau xi_(h,K)` and its posterior
be `U`; use `p=K_tau m` and `p_>=K=K_tau m_>=K`. The reverse source
pairing obeys

\[
 -S_{h,K}
 ={r(P)-\mathcal L_U(p)\over h}
                      +\mathcal L_U(p_{\ge K})
 \le {r(P)\over h}+\delta_K(T),
 \quad
 \delta_K(T)=\Pr\{\operatorname{Pois}(aT)\ge K\}.
 \tag{SAC6}
\]

The latter probability bounds the total lost-shot base at every age
`t<=T`, conditionally on the original product birth as well. It is not
an exit probability or a changed-law likelihood. The bound keeps the
actual receiving source and the actual death in SAC4. A velocity-dependent
observation does not have the spatial source in SAC5 and is outside SAC6.

## 3. The age derivative has a relative bound after the shot cap

At each fixed physical time and on each fixed actual path,

\[
 \partial_hW_{h,K}
 =-1+(1+t/h)e^{-t/h}
       +{1\over a h^2}\sum_{j\le K,S_j\le t}
                      (t-S_j)e^{-(t-S_j)/h}.
 \tag{SAC7}
\]

The deterministic part lies in `[-1,0]`. Each positive shot is at
most `1/(a e h)`, because `z exp(-z)<=1/e`. By SAC3,

\[
 |\partial_hW_{h,K}|\le {C_K\over h}W_{h,K},
 \qquad C_K=1+{2K\over a e}.
 \tag{SAC8}
\]

For any common observation independent of `h`, let
`R(h)=r(Law_(W_(h,K))(I,O))`. The exact envelope derivative of the
homogeneous Brier perspective is

\[
 \partial_hR
    =E[(\partial_hW_{h,K})(I-U_h(O))^2],
 \qquad |\partial_hR|\le {C_K\over h}R(h).
 \tag{SAC9}
\]

On a positive h strip this follows first for the positive copied
densities by the usual bounded first variation; SAC8 is an integrable
majorant. Equivalently the two one-sided variational inequalities use
the optimizer at the two nearby parameter values. No derivative of a
physical coefficient or of an unsmoothed posterior is taken.

Without the cap one still has `E|partial_h W_h|<=2`, because the
expected positive sum in SAC7 is at most one. That supplies only the
additive unamplified bound `|partial_h R|<=2`. It does **not** by
itself justify choosing a small terminal source age after a Gronwall
comparison: the source clock `1/h` can multiply an `O(h0)` age debit
by `exp(C/h0)`. The resulting certificate need not decrease with `h0`.
The cap's purpose is the relative estimate SAC9, not a claim that its
additive predecessor was false.

## 4. Exact characteristic and a source age tending to zero

Fix `L in [L0,2L0]`, retain the observed birth coordinate, and let
`c=L-tau`. The copy in this note is SPATIAL ONLY. Assume it has the
positive-floor L1 derivative and relative first-score bounds needed
for its actual spatial-current chain rule. The fixed Student spatial
copy, and TBC's tempered spatial noise used without its ballistic
shift, are examples.

Let `T_(L,h,K)(tau)` denote the **entire remaining** derivative with
`h` frozen: the copy contribution and reverse physical transport, after
removing precisely SAC5's source. It is not assigned a sign. For a
smooth increasing age `h_L(tau)`, the exact combined identity gives

\[
 R_L'(\tau)
 \le \mathcal T_{L,h_L,K}(\tau)
       +\left[{1\over h_L(\tau)}
             +C_K{h_L'(\tau)\over h_L(\tau)}\right]R_L(\tau)
       +\delta_K(T).
 \tag{SAC10}
\]

All densities have finite first velocity flux by NLI and SAC3. At a
positive copy floor convolution makes the transport divergence L1,
and the source has finite variation there. This justifies the exact
chain rule before passing to a native fine floor. No ballistic-flight
cancellation is asserted for this spatial-only observation.

Choose fixed `h0 in (0,1/2]`, fixed `0<p<1`, and set

\[
 Z_L(\tau)=\log(eL/\tau),\qquad
 \gamma_K={p\over C_K},\qquad
 h_L(\tau)=h_0 Z_L(\tau)^{-\gamma_K}.
 \tag{SAC11}
\]

Then `h_L` tends to zero at the fine face and equals `h0` at the
coarse face. Its two clock terms have exact bounds

\[
 \int_s^L {d\tau\over h_L(\tau)}
       \le {C L\over h_0},\qquad
 C_K{h_L'\over h_L}={p\over\tau Z_L(\tau)}.
 \tag{SAC12}
\]

The constant in the first bound is uniform in `K`, since
`0<gamma_K<1`. The second clock is not integrable at zero. Its
comparison factor from `s` to `L` is exactly `Z_L(s)^p`, which is
retained rather than called integrable.

## 5. What the known fine face pays, conditionally on the remaining current

At a polynomial native floor `epsilon_alpha=alpha^kappa`, the known
same-law logarithmic trace supplies

\[
 \int_{L_0}^{2L_0}R_L(\epsilon_\alpha)dL
                   \le {C_K\over\log(1/\epsilon_\alpha)}.
 \tag{SAC13}
\]

This already follows from the original trace and the bounded path
weight in SAC3, with `K` fixed. CWF strengthens it to a constant
uniform in `K` and `h`, under its stated normalized modulus. Its
correlated-displacement argument also applies if needed for the chosen
spatial noise. At `c=0`, the weight is one, so any original positive
coarse copied-birth floor is unchanged.

Here is a precise CONDITIONAL use. Suppose the still-unproved remaining
current obeyed

\[
 \mathcal T_{L,h,K}(\tau)
       \le k_L(\tau)R_L(\tau)+e_{\alpha,L},\qquad
 \int_0^L k_L\le K_0,
 \tag{SAC14}
\]

with `k_L>=0`, uniform in the required h/K family, and a nonnegative
error measure satisfying the explicitly logarithm-weighted bound

\[
 \int_{L_0}^{2L_0}\int_{\epsilon_\alpha}^L
                     Z_L(s)^p\,de_{\alpha,L}(s)dL\longrightarrow0.
 \tag{SAC15}
\]

Variation of constants in SAC10--12 gives

\[
 R_L(L-)
 \le C\left[
 Z_L(\epsilon_\alpha)^pR_L(\epsilon_\alpha)
 +\int_{\epsilon_\alpha}^L Z_L(s)^p\,de_{\alpha,L}(s)
 +\delta_K(T)\int_0^L Z_L(s)^p ds\right],
 \tag{SAC16}
\]

where `C<=exp(K0+C L0/h0)` is uniform in `K`. The averaged fine
term vanishes as `log(1/alpha)^(p-1)`. The final integral is at most
`C L`, uniformly for `p<=1`. After the native limit at each fixed
`K`, the cap contribution therefore tends to zero as `K` increases,
by the Poisson tail. Every positive source/cap contribution and its
comparison amplification is displayed.

For example a separately proved error density
`alpha^eta tau^(-1-N)` satisfies SAC15 on the polynomial floor when
`kappa N<eta`; the additional log power does not change that strict
power condition. Mere unweighted error convergence is not silently
substituted for SAC15.

SAC14 is **not** proved here. In particular the actual common transport
current, including its copy production and conditional mean-velocity
commutator, cannot be replaced by a paid ordinary colored-flux defect.
The original full covariance gate in the equivalent kinetic formulations
is not removed by this source calculation.

## Sources and exact retained scope

- OMI, `ordinary_recent_mixture_native_copied_source_and_uniform_moments.md`,
  frozen `51e269ea8fb6e6f7dfc7bf9e7a33836274985475`.
- BCM, `../../2026-11-03-window/alternative_finite_clock_broad_cohort_mixture.md`,
  `207d3b3f9874271190e66aa64703f9c5b06465f9`, for the inherited
  ordinary/recent construction and the need to retain its death source.
- CWF, `native_count_weighted_fold_and_uniform_mixture_fidelity.md`,
  frozen `41e902b8db9f8a77f6255e2abbb16c97e4156c9e`, for the optional
  stronger uniform fine face; its independent audit must be included
  before using that stronger version. SAC13 with fixed K does not
  require CWF's new count estimate.
- NLI, `natural_doob_linear_fidelity_and_low_moment_source_score.md`,
  `ab373839124c55a376b0e9a88ee5009fe2c7dba8`, and CBF,
  `correlated_ballistic_log_trace_and_polynomial_fine_floor.md`,
  `938529b7a5bb5f0cd8a5a514b8c591de0e652fa2`, for the original
  same-law logarithmic fine bound and its specified limit order.
- NOC, `../../2026-11-09-signed-current/notes/native_characteristic_osgood_closing_criterion.md`,
  `560e5bbde0ca2be5cb3c47d942c5b3647661ec6f`, was read completely.
  SAC16 is a direct linear comparison with a quantified log-critical
  age clock. It does not assert NOC's general Osgood conclusion with
  an unproved additional clock integrability hypothesis.

The next mathematical action remains an estimate of the whole
same-prior transport/copy current in SAC14. Fixed age is sufficient
unless that estimate actually requires a fine-face age tending to zero.
