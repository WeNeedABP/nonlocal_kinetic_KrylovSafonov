# Required current and compact-output scope for the CIG calibration

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: required scope companion, identified during /root's independent audit.

This companion applies to the frozen
`pairing_colored_cdf_information_gauge_and_multiplier.md`,
blob `41e433c88a08cf0c184bf3f521703b0fc880d488`.
Its positive-copy gauge, conservative ENDPOINT ENERGY calculation,
actual martingale profile, true randomized stops, and vanishing CDF
work bound are unchanged. The two clarifications below replace the
specified stronger wording.

## CIS1. Use the conservative calculation only for endpoint energy

CIG10--11 prove the actual conservative endpoint ENERGY gain
\[
 E_n(T_n,z_n)-E_n(0,z_n)\longrightarrow a^2/8 .
 \tag{CIS1}
\]
No globally integrable conservative physical velocity is assumed
when \(\sigma\le1\). In particular this companion does not use
CIG12's conservative-current interpretation or the later sentence
which obtains the alive current by deleting an unbounded
conservative current. Those are unnecessary for the conclusion.

Instead first impose CIG5's genuine randomized fidelity and
velocity stops. Their death probability is \(p_{d,n}=O(T_n)\).
The copied phase/color law at either endpoint changes in total
variation by at most \(p_{d,n}\). The quadratic perspective is
1-Lipschitz in this color norm, so the ALIVE endpoint energy has
the same limit:
\[
 E_n^H(T_n,z_n)-E_n^H(0,z_n)\longrightarrow a^2/8.
 \tag{CIS2}
\]
The chosen \(K\) and \(R\) give no initial death in this example;
allowing one with the same \(O(T_n)\) bound would change neither
limit.

Now the alive departure velocity is genuinely bounded by \(2R\).
CIG3 applies directly to this law at its fixed positive copy:
\[
 \partial_t E_n^H
      =\mathcal W_{{\rm phys},n}^H
                             -\Phi_{b_n^H}(B_{0,n}).
\]
The true death phase is POST, and
\(|\Phi_{b_n^H}(B_{0,n})|\le |B_{0,n}|\).
Consequently
\[
 \int_0^{T_n}\mathcal W_{{\rm phys},n}^H(t,z_n)\,dt
  =E_n^H(T_n,z_n)-E_n^H(0,z_n)
                   +\int_0^{T_n}\Phi_{b_n^H}(B_{0,n})
               \longrightarrow a^2/8 .
 \tag{CIS3}
\]
The last source term is \(O(T_n)\). This proves the claimed actual
positive alive-current gain using only bounded alive flux, endpoint
perspective stability and the retained true source. It needs no
unbounded-current tail passage and no multiplication of weak limits.

## CIS2. A fixed output compact retains the gain and every cutoff face

The stable spatial copy has full support. CIG6's phrase that the
normalized chart remains in a common bounded region is therefore
restricted to a FIXED RETAINED OUTPUT COMPACT, as in the chart
theorems. It does not assert compact support of the copied law.

To make the calibration itself compact, let \(\zeta\) be a smooth
spatial cutoff equal to one on a fixed enlargement of
\(\operatorname{supp}q\), and supported in a slightly larger fixed
interval. Choose the enlargement wider than one, for example.
For all sufficiently large \(n\), every pre-death physical position
lies within half that margin, since \(|V|\le2R\) and \(T_n\to0\).
The copy width is \(\ell_n=n^{-2}\), so its probability of leaving
the remaining fixed margin is \(O(\ell_n^\sigma)=o(1)\).
Because the information density is bounded by total density,
the cutoff endpoint energy differs from the full endpoint energy
by \(o(1)\).

The exact local perspective identity is
\[
 \partial_t(p b^2)
   =-\partial_y(2b j_1-b^2j)
       +2b_y(j_1-bj)+2b\,s_1-b^2(s_0+s_1).
\]
Multiplication by \(\zeta\) introduces the ACTUAL flux face
\(\int\zeta'(2b j_1-b^2j)\,dy\,dt\). The bounded alive velocity gives
\[
 \int_0^{T_n}\!\!\int
       |\zeta'|\,|2b j_1-b^2j|\,dy\,dt
                       \le C_R\|\zeta'\|_\infty T_n .
 \tag{CIS4}
\]
The death source remains \(O(T_n)\). Thus
\[
 \int_0^{T_n}\!\!\int
       \zeta(y)\,2b_y(j_1-bj)\,dy\,dt
                         \longrightarrow a^2/8 .
 \tag{CIS5}
\]
The same complete CDF work multiplied by \(\zeta\) has variation
at most the \(O(T_n)\) global bound already proved in CIG6.

With the optional normalized clock \(dt/T_n\), this fixed retained
output compact maps into one common bounded chart region: the
clock has bounded total variation, both CDFs are bounded, and the
retained physical output coordinate is bounded. All physical,
threshold and true initial/terminal faces are kept. The interior
time-fraction variant described in CIG6 also persists, with a
positive limiting gain after choosing its fixed fraction small.

## Retained conclusion and limitations

The combined CIG+CIS result is an ACTUAL bounded-alive-velocity
short-slab obstruction to estimating physical information work
uniformly by the variation of the complete total-CDF/color-one
work. The latter tends to zero, while the former has a strictly
positive limit on a common compact chart region.

The example still has fresh oscillatory initial laws and shrinking
physical duration/age, and its copy height shrinks. It does not
refute a fixed positive-age/macroscopic estimate, prove a target
counterexample, or remove the explicit nonlinear multiplier and
copy-heat obligations in CIG7--9.
