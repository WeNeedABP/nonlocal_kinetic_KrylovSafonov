# Root audit of the finite-law density countertest and its limits

Date: 2026-10-29. Reviewer: /root.
Status: NO_GAP_FOUND in the scopes below. Written mathematical review;
neither formal verification nor resolution of the unrestricted target.

## Frozen sources and division of review

- Local explicit adjoint profile ASN: coupling_local_adjoint_non_l2_stationary_density.md,
  e0634a8be2224f59bc04179863bde509efe1697f. Root read the complete source.
  Separate full audit: trace_audit_local_adjoint_density.md,
  ce0b7881ec9e82a895fc10fd78bd38db58f94e26.
- Local finite actual law FL: trace_local_finite_law_non_l2.md,
  9bdcd7d0cc39f3bafc6eaaee75bfe98dd960aa84. Root reconstructs FL2--6 below.
- Exact near-two stable profile NSA: coupling_nonlocal_adjoint_non_l2_stationary_density.md,
  292227a25792001eea041490b653049cc5182ca5. Root checked scaling, interfaces
  and matched tails. Independent full profile audit:
  trace_audit_nonlocal_adjoint_density.md,
  50f9df55421dd4937b3281e43ba6f1c12ffe999f.
- Nonlocal tempering NTP: trace_nonlocal_tempering_bounded_potential.md,
  d1211bfccf13ce382aa6177521c0f0328aa5de91. Root independently reconstructs
  all region estimates and the distributional product rule below.
  Second audit: coupling_audit_trace_nonlocal_tempering.md,
  dc9c5f6a7109bdecea3ec528bd24119934fe70f5.
- Actual-law bridge NSR: root_nonlocal_subsolution_realization.md,
  e0d60aaaa37b3b0b3fa403748f12b392847bdce1, independently audited in
  binary_nonlocal_subsolution_realization_audit.md,
  bdb10d869d380c1dd01df7823a84e4e4bb6e6570. Root authored NSR and does
  not represent this integration note as an independent audit of NSR.
- Dense integration DMI: coupling_dense_mixture_actual_law_integration.md,
  d347f6551581988b49c34fd1df49052d7886c251. Root reconstructs the full
  moment, flux-mixture and actual-law conclusion below. The source was
  read before its status-only update; its mathematical content is unchanged.

## 1. Local finite-law bridge

The explicit local profile gives mu comparable to R^-gamma and
|partial_v(a mu)|/mu<=C/R for R=(x^2+v^6)^(1/6). For
w=(1+R^6)^-m the three terms in L*(w mu)/(w mu) are

    a w_vv/w,
    2 [partial_v(a mu)/mu] w_v/w,
    -v w_x/w.

Their absolute values are bounded by fixed multiples of
R^4/(1+R^6)+R^10/(1+R^6)^2. Local integrability of partial_v(a mu),
whose degree is -(gamma+1)>-4, justifies the product rule. Kinetic
annular integration pays any prescribed finite list of initial moments
by choosing m large. Compact cutoffs prove zero total potential.

The cited local weighted-superposition theorem was checked directly
in the primary PDF: Bogachev et al., Theorem 3.2, standing hypotheses
and mass identity (1.3),
https://www.sfb1283.uni-bielefeld.de/preprints/sfb25002.pdf .
With c=-C-B and m_t=e^-Ct q all hypotheses are satisfied. Its
representation gives e^-Ct q<=P_t<=e^Ct q. Coordinate tests and bounded
quadratic variation make V a true martingale under the chosen finite-
moment initial law. The translated mixture and state averaging preserve
the local coefficient bounds. This concerns sigma=2 only.

## 2. Nonlocal profile interfaces

For p=1+sigma and mu=x^(-gamma/p)phi(v/x^(1/p)) on x>0,
the stationary equation reduces to

    L_sigma G+(z^2/p)phi'+(gamma z/p)phi=0.

The exact translated zero of L_sigma G is necessary at z=0; a merely
small residual would not suffice. Positivity uses the negative derivative
near zero, compact convergence AWAY from zero, and integrated tail control.
There is no uniform-convergence claim through the possible jump of the
limiting local profile at zero.

Matching the leading two |z|^-gamma tail coefficients removes the x=0
transport source away from v=0. The next term has order |z|^(-2-sigma),
so the phase derivative near that axis has size
|x|^((1-gamma)/p), locally integrable because gamma<p+1.
The remaining point-supported distribution has degree -(gamma+sigma).
Point-mass derivatives instead have degrees -(sigma+2)-pm-n.
Equality would require gamma-2=pm+n, impossible for gamma=11/4.
This is a distributional removal argument; it says nothing about
probabilistic point polarity.

## 3. The bounded nonlocal commutator is paid in every region

Put F=a mu and r=|x|^(1/p). The profile gives F comparable to
(r+|v|)^-gamma and derivative bounds of orders one and two.
For w=sqrt((1+v^2)/(1+x^2+v^2)), the commutator is the centered
principal value of

    integral (w(v+h)-w(v))F(v+h)|h|^(-1-sigma)dh.

When |x|>=1, short marks |h|<=(1+|v|)/4 cost
C(1+|v|)^-sigma after division by wF. If |v|<=2r, all long-mark
F ratios are bounded, and the at-most-linear weight ratio is paid by
sigma>1. If |v|>2r, the receiving core |v+h|<=|v|/2 costs

    C r^(1-gamma)|v|^(gamma-1-sigma)<=C r^-sigma<=C.

The remaining receiving region has bounded F ratio and weight ratio
at most C(1+|h|/|v|). The restriction gamma<1+sigma is exactly what
pays the receiving-core estimate.

When |x|<=1, w is comparable to one and its deviations and derivatives
carry x^2=r^(2p). For |v|<=2r split at r/4: the costs are
C x^2 r^(2-sigma) and C x^2 r^-sigma. For |v|>2r split at |v|/4,
then at receiving |v+h|=|v|/2. The costs are bounded by
C x^2 |v|^(2-sigma)/(1+v^2)^2 and C x^2 r^-sigma.
All are uniform because 2p-sigma=sigma+2>0. Omitting the x^2 factor
would invalidate the argument at the singular spatial fibre.

Thus every truncated commutator is dominated by C w mu globally,
an integrable function. Distributional convergence gives the full
product rule. Transport contributes at most 1/2 to the potential.
Euclidean cutoff testing proves its zero integral without a first
velocity moment: |v|/R is bounded on the transport cutoff annulus,
and the stable cutoff term is O(R^-sigma). This reconstructs the
two-sided bounded-potential conclusion, not merely a favorable sign.

## 4. Dense-mixture integration produces one autonomous actual law

The weight yields spatial tail
integral q(x,v)dv<=C |x|^[-1-(gamma-2)/p]
and velocity tail
integral q(x,v)dx<=C |v|^(1-gamma)(1+log|v|).
Their splits give finite phase beta moment for 0<beta<(gamma-2)/p.
No first moment is silently used.

For positive weighted spatial translates q_n, average a_n q_n and
B_n q_n BEFORE dividing by qbar=sum eps_n q_n. These ratios retain
the coefficient and potential bounds. Compact-test generators are
bounded globally, so all series pass through the weak identities:

    L_abar* qbar=Bbar qbar,       integral Bbar qbar=0.

The coefficient is autonomous and Borel. NSR2, now independently
audited, applies ONCE and supplies actual marginals comparable to
qbar. No identification of a mixture of separately selected path
laws with an autonomous martingale problem is needed.

Every open interval contains a mixture center in its interior. One
positive component gives c_n |x-x_n|^[-(gamma-1)/p], whose square is
nonintegrable for the chosen gamma and sigma. Actual comparability
preserves this lower bound at every time and after time integration.
Thus no open time-space rectangle has L2 spatial occupation for this
full stable law. Physical ellipticity constants include the fixed
factor 2-sigma when that normalization is used.

## 5. What this rules out, and what it does not

The construction refutes a universal L2-patch assertion for all actual
stable kinetic laws with a small positive initial moment. It does not
refute TCL's conditional bridge or a pressure estimate restricted to
the sharp two-anchor/LSP law. Bounded jumps, compact or smooth initial
data, high initial moments, immutable tags and classical solutions
with bad Holder modulus are separate, unproved claims at this snapshot.

The scalar class already has a saved positive regularity theory.
Thus these singular forward densities are consistent with earlier
proper-class results. Further pressure or trace work must retain the
sharp failure family's additional structure.

