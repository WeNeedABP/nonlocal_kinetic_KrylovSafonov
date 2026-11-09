# An exact receiving core at the genuine kinetic-copy scale

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.

Status: **proved hypothesis transfer and strengthened receiving representation;
independent review requested.** This is an equality of colored forward
collision distributions. It does not replace the actual physical law by the
receiving rows or supply a conditioned-history evolution.

## 1. Setup and the scale that is available

Use the fixed-law OSW/VSW setting and let `tau>0` be a genuine joint-copy
age. Write

    rho=tau^(1/sigma),
    P_i=mu_i*g_tau*_v p_H^+,       i=0,1,             (GCR1)

where `g_tau` is the standard unrevealed reflected kinetic-copy density,
`p_H^+` is the independent Student velocity observation, and the actual
history-attached increment-even row lies in `[lambda_r,Lambda_r]`. The priors
may be arbitrary finite positive colored measures; no original phase density
or product prior is assumed. The statement also applies after disintegrating
a bounded frozen live label, as in VSW8.

The inherited SFC/CBR input gives pointwise relative first and second
velocity derivatives of the genuine copy at scale `rho`. Therefore its
convolution `G=g_tau*_v p_H^+` satisfies

    |D_v^j G|<=C_j rho^(-j)G,       j=1,2,
    G(z+(0,w))<=exp(C|w|/rho)G(z).                  (GCR2)

The derivatives fall on `g_tau`; the extra Student convolution is common
and nonnegative. In particular the scale here is `rho`, even when
`H` is much smaller than `rho`.

Fix `A_*<a0<lambda_r`. Choose a sufficiently small structural
`epsilon>0`, independent of `tau,H`, and set

    R=epsilon rho.                                  (GCR3)

## 2. The exact small-mark tensor has relative scale rho

Apply LAR's exact segment formula to the excess original row `k-a0` on
`|w|<=R`, retaining the whole outer action. The resulting convolved positive
tensor `A_i` satisfies

    F_i=a0 L_nu P_i+div_v div_v A_i+F_i^out,
    A_i approximately R^(2-sigma)P_i Id,
    |D_v^j A_i|<=C_j rho^(-j)R^(2-sigma)P_i,
                                                   j=1,2. (GCR4)

Here `F_i` is the FULL observed original colored collision distribution.
Every segment translation has length at most `R`, so (GCR2) compares its
observation factor to the unshifted one. The ellipticity bounds and the
stable-ball second moment then give the first comparison. All derivatives
can remain on `G`, which proves the displayed derivative bounds without
differentiating any actual coefficient.

Use the explicit positive angular amplitude from LAR/HAR,

    a_i(z,e)=d/|S^(d-1)| (det A_i)^(-1/2)
                         (e^T A_i^(-1)e)^(-(d+2)/2).

It satisfies `int a_i e tensor e=A_i`. Smooth homogeneity on the fixed
condition-number class in (GCR4) gives

    a_i approximately R^(2-sigma)P_i,
    |D_v^j a_i|<=C_j rho^(-j)a_i,       j=1,2.        (GCR5)

## 3. HAR's annular inverse now gives a core of radius epsilon rho

Let `J_R,K_R` be HAR's fixed one-dimensional annular inverse pair and put

    Q_i(z,e)=-D_e^2 a_i(z,e)+K_R*_e a_i(z,e).

HAR's exact identity is

    J_R*_e Q_i-Q_i=D_e^2 a_i.

Its positivity estimate uses only relative derivatives through order two and
the ratio of the annular radius to their controlling scale. By (GCR5),

    |Q_i-c_J R^(-2)a_i|<=C rho^(-2)a_i.

Choose `epsilon=R/rho` small enough that the last error is at most half the
positive leading term. Then

    0<c R^(-sigma)P_i<=Q_i<=C R^(-sigma)P_i.         (GCR6)

Define the same absolutely continuous annular jump density as in HAR,

    j_i(z,w)=2 Q_i(z,w/|w|)J_R(|w|)|w|^(1-d).

Its support lies in `R<|w|<2R`; its full forward action is
`div_v div_v A_i`. With `bar k_i` the actual conditional copied multiplier,

    k_i^rec=a0+(bar k_i-a0)1_(|w|>R)+j_i/(P_i nu)

therefore obeys

    L_(k_i^rec)^*P_i=F_i,
    k_i^rec=a0 on 0<|w|<=R,
    a0<=k_i^rec<=C_rec,
    sup_z int(k_i^rec-a0)nu<=C R^(-sigma)=C/tau.      (GCR7)

The structural receiving interval may be larger than the original interval,
exactly as in HAR. The annular inverse is the same fixed object, and every
outer original mark remains in the action. The constants depend only on the
original structural parameters, the fixed margins and the chosen copy and
annular kernel; they do not depend on the priors, `H` or `tau`.

Only the two relative velocity derivatives required by HAR have been used.
No uniform derivative bound for the final receiving coefficient is claimed
here; differentiating `Q_i` again would require additional derivative inputs.

## 4. Compatibility with the small Student/Pearson channel

Now impose the native VSW schedule

    H=epsilon_0 rho/log(e/tau)^p,

and choose the structural `epsilon_0` small enough that `H<=R/2`. On
`|w|>R`, PSR's two-sided tail bound gives

    H^(-sigma)Gamma_H(w) approximately nu(w).

Consequently (GCR7) can be written

    k_i^rec nu=a0 nu+H^(-sigma)eta_i(z,w)Gamma_H(w),
    0<=eta_i<=M,
    eta_i=0 for |w|<=R,
    int H^(-sigma)eta_i Gamma_H<=C/tau.              (GCR8)

The same source used in VSW remains a true channel of the unchanged physical
law. Its large-mark part satisfies

    H^(-sigma)int_(|w|>R)Gamma_H(w)dw<=C/tau.         (GCR9)

Thus the analytic finite remainder AND the matching large-mark part of the
true Pearson source have rate `C/tau`, rather than the cruder `C H^(-sigma)`.
Their flags must still be distinguished if one uses the selected-information
calculation of this window.

For a binary frozen label, the exact source-penalized current is

    T_1-(f_G/4)D_G
      =-(a0-A_*)D_nu
       +H^(-sigma)int_(|w|>R)P Gamma_H
            [2c_F Delta_w u-(bar eta+c_G/4)(Delta_w u)^2]
       -(f_G/4)int_(|w|<=R)P Gamma_H(Delta_w u)^2.     (GCR10)

Both displayed negative terms are retained. The bounded live-label version
follows by the same frozen-label disintegration used in VSW8.

## 5. What the rate improvement buys, and what it does not

For a short physical memory scale

    h=c H^sigma,

the total finite receiving/source activity on a comparable-age window is at
most

    C h/tau=C c epsilon_0^sigma/log(e/tau)^(p sigma).  (GCR11)

This makes a short finite-rate observation experiment more concrete and
reduces its count budget. The full fine-to-coarse rate integral remains
critical: `int_0 C d tau/tau=infinity`.

The construction is still an ANALYTIC receiving representation, separately
for the two colors. It neither identifies its Markov history with the actual
physical history nor preserves the original common phase generator after
conditioning. In particular (GCR11) does not prove a native memory-potential
derivative or erase its upper forgetting face.

This representation is distinct from the small-mark estimate in
`small_mark_curvature_integrable_native_clock.md`: that estimate pays the
actual small-mark positive current directly, whereas (GCR7) replaces the
entire observed collision action by a positive receiving representation with
an exact larger constant core. Both statements preserve their separate
law/action scopes.

## Sources and next action

Complete frozen source versions read:

- HAR, `hard_annular_positive_receiving_refit.md`,
  `f62fe6ce7a7eccd25857cd44ea588e9476f0b638`;
- LAR, `positive_laplace_angular_receiving_refit.md`,
  `172a5475a8568ade81dfd2e820f3d086007c6761`;
- SFC, `standard_unrevealed_future_copy_balance_20261027a.md`,
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`;
- CBR, `binary_curvature_budget_and_fresh_receiver.md`,
  `5dd3b3572b229db29b7b87e036d95964a0d24507`;
- PSR v2, `b977412115d5499523cc2c73fcad1b98b5ebd48a`;
- VSW, `83abcf0a852fb2d5de3db0c0ee7b8052f577771f`.

The next use-point is the remaining large-mark signed current in (GCR10).
Any causal potential must use its actual time-dependent receiving action,
retain transport and copy faces, and justify its observation law. The
`C/tau` activity estimate alone is not a temporal upper bound.
