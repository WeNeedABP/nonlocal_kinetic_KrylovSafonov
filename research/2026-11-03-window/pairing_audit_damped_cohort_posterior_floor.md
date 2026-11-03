# Independent audit of the damped-cohort posterior floor

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Source: `alternative_damped_cohort_posterior_floor.md`,
`6c88008f3d3a873267e05a65e0797b460d89b969`.
Verdict: **NO_GAP_FOUND in its stated actual-cohort scope.**

The complete source was read, with WPD, RDP, FVP, BCM and KCT's actual
history/source conventions retained. This audit checks the new
deterministic-decay refinement; it does not infer a posterior current
or inverse-density estimate from its covariance conclusion.

## 1. The incoming weight is lawful

For \(s=t-h\), the quantity
\[
 B_s=\zeta H_s[1-\eta+\eta e^{-h/\eta}Z_\eta(s)]
\]
is nonnegative and measurable in the genuine incoming history.
The deterministic parameters \(h,\eta\) are known there. It therefore
multiplies the conditional WPD forcing estimate without assigning the
moving age population a new conditional row. Truncation of \(B_s\)
at the incoming history, followed by monotone convergence, handles
its integrability.

The exact terminal decomposition is
\[
 \zeta H_t W_\eta(t)
   =B_s-\zeta(H_s-H_t)
             [1-\eta+\eta e^{-h/\eta}Z_\eta(s)]
           +\zeta H_tJ_{(s,t)}.
\]
Thus if \(f=w(V_t)g_\ell(y-X_t)\) and \(J\) is the threshold event,
\[
 \mathbb E[\zeta H_tW_\eta fJ]
   \ge a_r\rho_m-a_r q_{A,r}-q_{D,r}.
\]
The factor \(a_r\) on the recent birth loss is essential and is
correctly present. Deterministic age decay is included in \(B_s\);
it is not charged again as a negative variation.

## 2. The two time budgets have the claimed chronology

For each actual source at \(u\), the terminal times contributing to
\(J_{(s,t)}\) lie in \([u,u+h]\). Its integrated exponential weight
is at most \(\eta(1-e^{-h/\eta})\). Initial measurability of \(\zeta\)
and the true constant source compensator give
\(\mathbb E[\zeta N_T]=\pi\nu T\). Dropping the positive survival
and velocity weights proves
\[
                 \int q_{A,r}\le T\pi\min(h,\eta).
\]

On a path with \(s<\tau\le t\), all source contributions strictly
between \(s\) and \(\tau\) are nonnegative. Hence
\[
 e^{-(\tau-s)/\eta}Z_\eta(s)\le Z_\eta(\tau-),
\]
including when the death itself is a source event. The old age
part of the death density is bounded by
\(\eta e^{-(t-\tau)/\eta}Z_\eta(\tau-)\). Integrating the possible
terminal times gives
\[
      \int q_{D,r}
           \le(1-\eta)h p_d+\min(h,\eta)a_\eta .
\]
The source at the death time is excluded from the PRE quantity.
It creates no surviving recent birth because \(H_t=0\) thereafter.
The original future after death remains unchanged in every tested
terminal kernel; integration uses only \(w\le1\) and \(\int g_\ell=1\).

## 3. Every layer-cake power reconstructs

Use the structural lower threshold \(r\ge K\ell^{1/(1+\sigma)}\)
from WPD/RDP; suppressing this fixed \(K\) in the integral bounds
changes only structural constants. With \(h=\epsilon\ell/r\) and
\(a_r=c\ell r^{-1-\sigma}\), integration against the clipped-square
layer-cake factor gives:

- the positive term \(c\Psi_\sigma(\ell)\rho_m\);
- ordinary deaths at cost \(C\ell p_d\);
- old age deaths at cost \(C\min(\ell,\eta)a_\eta\);
- recent births at cost
  \(CT\pi\min(\ell^{(2+\sigma)/(1+\sigma)},
                                 \eta\Psi_\sigma(\ell))\).

For births, the first bound is
\(\ell^2\int r^{-1-\sigma}dr
      \lesssim\ell^{(2+\sigma)/(1+\sigma)}\);
the second is
\(\eta\ell\int r^{-\sigma}dr
      \lesssim\eta\Psi_\sigma(\ell)\).
The nonnegative error densities may be bounded globally after
restricting to any selected output set.

A countable dense family of directions and centers, continuity of
the bounded clipped loss, and measurable approximate minimization
give the robust-loss bad set. The weighted second moment is finite
because \(w(v)|v|^2\le1\), so choosing the posterior mean in any
direction yields the stated matrix covariance floor outside it.

## 4. Uniformity and count-correlated genuine deaths

The PRE age inequality
\(\eta Z_\eta(\tau-)\le\eta+N_T/\nu\) and exact second moment
\[
        \mathbb E[\zeta N_T^2]
                         =\pi[\nu T+(\nu T)^2]
\]
give
\[
 a_\eta\le\eta p_d+
                   \sqrt{\pi(T/\nu+T^2)p_d}.
\]
No independence of the count and death event has been used.
An initial death is already absent from the incoming population
and is not spuriously counted in \(a_\eta\).

For conservative cohorts the only exception is
\(CT\pi\min(\eta,\Xi/\Psi)\), which tends to zero with copy scale
uniformly over all \(\eta\le1/2\), at every stable order. For stopped
cohorts, the true death terms have exactly the order-dependent
behavior stated in DCP5. In particular the low-order case retains
\(p_d+a_\eta\); it is not claimed to vanish at fixed nonzero death
probability merely by refining the observation.

## 5. Retained scope

The result depends on the exact exponential cohort formula on the
same original paths. It does not follow for an arbitrary nonlinear
posterior-age law. It is a weighted spacetime-output assertion on a
positive-time buffer, with each forcing window remaining after
time zero. It neither supplies pointwise-in-time survival control
nor proves a positive zero-noise covariance floor. Inverse observed
density, live transport/source pairing and positive copied heat
remain separate obligations.
