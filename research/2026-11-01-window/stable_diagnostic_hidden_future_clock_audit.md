# Audit of the hidden-clock physical balance

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Result: **NO_GAP_FOUND** in HFC1--7 within their physical-prior,
positive-observation and exact selected-row scope. Source:
`stable_diagnostic_hidden_future_clock_balance.md`, blob
`f61d6ee949b53f2639ce83cf1beb841fa9ff7230`.

## HFA1. It is a different entropy functional

For physical current weights, future selected-clock independence makes
the hidden observation a deterministic common convolution with exponent
`integral_0^ell phi_a da`. This is entropy AFTER mixing the clock,
not the average of the conditional entropies. A terminal-Doob pair
depending on the future configuration cannot be substituted into this
fixed-prior semigroup formula.

For every common translated-jump generator A_a,

    -DH(U)[A_a U]
      =integral [H(U)-H(G_q U)+B_H(G_q U||U)]nu(dq)

by direct expansion. Changing variables in the translated linear
pairing gives the nonnegative direct-ratio Bregman representation
HFC3 with the displayed orientation. Thus the hidden-clock terminal
derivative is -J_ell, where J=L+B. Fixed positive spatial smoothing,
rational velocity observation and the finite cap give the O(q)
direct-energy bound; this supplies the finite-band passage at those
parameters, without a zero-blur assertion.

## HFA2. Fourier commutation fixes the current sign

With the stated Fourier convention, the auxiliary velocity-noise
flux has multiplier i partial_(xi_v) Khat. Its spatial divergence
therefore has multiplier `-xi_x.partial_(xi_v)Khat`. Differentiating
the exponent gives exactly

    -xi_x.partial_(xi_v)Khat=(phi_ell-phi_0)Khat.

Pairing the resulting divergence with DH yields minus the relative
auxiliary-noise current, while DH[(A_ell-A_0)U]=-J_ell+J_0.
Consequently P_R-P_phys=J_ell-J_0, with precisely HFC6's sign.

At fixed terminal the shrinking convolution contributes +J_ell.
At fixed current the terminal derivative contributes -J_ell.
Their combination gives HFC7--8 and its COMPLETE cancellation after
switching from P_R to P_phys. The extra Bregman relative to retained
clock heat loss is not a free second dissipation.

The physical A convention has been corrected in the inspected source:
the state operator uses predictable preweights and the remaining
weight source is at the receiving endpoint. This is the exact product
identity. Using postweighted state increments while also retaining
that receiving source would double count a covariance term; HFC no
longer does so.

## HFA3. Actual selected-row matching

If a true constant physical non-A channel has the SAME current jump
law as the auxiliary generator, its physical entropy state term is
-J_0. Substitution gives HFC9, including the surviving terminal
dissipation in the rational-current form and the ordinary physical
vertical dissipation in the full-current form.

For intensity c q^(-1-alpha)dq on (0,Q], the substitution u=tau q
gives `j_Q^(tau)=tau^alpha j_(tau Q)`. Hence, for tau<=1, the physical
row j_Q minus the colder auxiliary row is positive and even, with
at least (1-tau^alpha)j_Q remaining. This verifies HFC10--11.
The statement genuinely requires a physical Gaussian-mixture channel;
an untruncated auxiliary Gaussian cannot be identified with a
physically truncated increment law. That restriction is explicit.

## HFA4. The periodic static test rules out the suggested pointwise gain

On the two-dimensional torus, the uniform prior and color
`1+delta cos(kx+v)` retain a nonzero observed Fourier amplitude when
ell=1/k and epsilon=k^(-4). The clock exponent is O(1/k), and the
rational multiplier is the positive constant (1+R)e^(-R).
The terminal direction annihilates the phase exactly, so J_ell=0.
Vertical direct entropy dissipation is uniformly bounded by the
selected second-jump moment.

The rational multiplier on this mode is
`R^2 sin(kx+v)/(1+R)`. Substitution into the current gives HFC13,
positive and bounded below by a constant times k. Thus no static
pointwise absorption by those two directional dissipations, bounded
mass terms and a fixed-h entropy term holds uniformly in ell on
this periodic class. This is not an actual kinetic trajectory or a
Euclidean target counterexample; it correctly identifies the need
for a chronological or parameter-integrated estimate.
