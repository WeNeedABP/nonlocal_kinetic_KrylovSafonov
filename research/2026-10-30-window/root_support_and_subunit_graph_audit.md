# Root audit of polynomial support and the subunit Osgood-cover countertest

Date: 2026-10-30. Reviewer: /root.
Status: independent mathematical reconstruction, not formal verification.

## Frozen sources

- PBO, cutoff_polynomial_terminal_open_box_support.md,
  5a4e26fed64c027d13b836fd7901e6fb7791f7cf.
- NGO, current_normal_current_osgood_low_order_obstruction.md,
  912706c7072a3e5b24e4d39101c9392e8545f7dc.
- NDO, current_normal_current_osgood_subunit_obstruction.md,
  f790cc6cea8309f3a4dcb90f297b79513361982d.

Root read the complete three arguments. NHC's underlying free law and
geometric construction were separately reconstructed in PSG. Root did
not propose PBO's three-impulse scheme or the NDO Diophantine refinement.

## PSA1. Polynomial original-law terminal support

The three nominal impulses in PBO3 give consecutive velocities
4(Y-x0)/h-v0, -4Y/h-B0, and B0. Their positions at h/2, 3h/4, h are
respectively Y, -h B0/4, and zero. The distant fixed waypoint makes all
three marks comparable to h^{-1}, uniformly on the retained compact
phase event. Mark errors O(r) and time errors O(hr) produce terminal
position and velocity errors O(r).

Only the final interval of length h=eta*r^sigma is tilted. Suppressing
marks larger than epsilon=kappa*r incurs bounded integrated original
intensity h*epsilon^{-sigma}; it does not incur exp(C*r^{-sigma}). The
three symmetric mark-window intensities have total mass three and no
symmetric-truncation drift. The small-mark martingale under this finite
rate change has maximal L2 cost C*h*epsilon^{2-sigma}=C*eta*r^2.
A union bound with the fixed Poisson skeleton probability is sufficient;
independence of small and large marks is not assumed.

On the three-jump event the likelihood has exactly three factors. Each
is bounded by C*h^{-(d+sigma+1)}r^{-d-1}, giving the claimed exponent
Q=3[sigma(d+sigma+1)+d+1]. The original large-mark compensator factor is
bounded uniformly in r. Conditional laws and initial retained randomness
are handled before averaging the compact phase event. No large-tail
first moment is used.

Verdict: NO_GAP_FOUND for the stated global actual-law support theorem.
It does not give an arbitrary-set Doeblin measure. Its successful paths
have velocities O(r^{-sigma}), so the estimate cannot be inserted into a
fixed local velocity cylinder without an additional localization argument.
The polynomial critical-graph escape consequence is valid, but gives no
uniform terminal tube rate from martingale convergence alone.

## PSA2. Osgood obstruction on free normal-current laws

For NGO, the occupied-child argument gives omega(Delta_n)>=c R_(n-1).
The concave chord slope is at least c M_(n-1), and its negative
(1+sigma)-power integral is bounded by
C R_(n-2)^(-sigma) M_(n-1)^(sigma/theta-1). The prescribed superfast M
makes this summable when sigma<theta<1/2. The boundary intervals near
zero exhaust the integral; no continuity rate is inserted implicitly.

NDO improves the almost-kernel vector. For almost every t, the elementary
summable bad-set estimate gives ||qt||>=c_t q^(-1-epsilon) for all q.
Dirichlet at scale M then gives q<=M/32 and
q>=c'_t M^{1/(1+epsilon)}. Multiplying its integer approximation by
floor(M/(8q)) produces an index vector with velocity size between M/16
and M/8, position index at most M/3, and projection error
O_t(M^{-1/(1+epsilon)}). There are at least M^2/2 valid child pairs, so
removing a vanishing fraction of empty children does not destroy them.

With grid spacing comparable to R/M, the projected separation becomes
O_t(R*M^{-a}), where a=1+1/(1+epsilon)<2. The tail error R*M^{-1/theta}
is smaller because theta<1/2. Thus every modulus on every positive piece
obeys omega(r_n)>=cR_(n-1), r_n=C_t R_(n-1)M_n^{-a}. The adjacent chord
calculation now gives the summable upper bound
C_t R_(n-2)^(-sigma)M_(n-1)^(sigma/theta-a).
Choosing sigma/2<theta<1/2 and sufficiently small epsilon covers exactly
0<sigma<1 by this method. Constants depending on the fixed generic t do
not affect summability. Lifting to NHC's almost-everywhere inverse makes
the conclusion about spatial graph pieces precise.

Verdict: NO_GAP_FOUND in NGO and NDO. They disprove a deduction of an
Osgood graph cover from weighted normal currents alone for subunit
orders. Their free transport, zero-noise law has no full stable production,
no conditional stable restart estimate and no positive receiving source.
They are not counterexamples to OGE or the authoritative Holder target.
No no-cover conclusion for sigma>=1 is certified here.
