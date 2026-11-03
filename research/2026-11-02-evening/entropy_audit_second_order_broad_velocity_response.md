# Independent audit: second-order broad-channel response cancellation

Date: 3 November 2026 UTC. Auditor: `/root/entropy_gate`.
Candidate: `copy_broad_velocity_second_order_response_cancellation.md`,
blob `97ef3726aa95f4238440bd782952af1305eb75aa`.
Outcome: **NO_GAP_FOUND** in SOR1--4 in the stated frozen-prior,
bounded hidden-velocity and full even-row response scope.

## The cancellation and all jump sizes

The centered hidden likelihood has zero p_c mean. Consequently the
conditional covariance C in SOR3 has zero p_c mean, including after
the first two y derivatives. Since `(1+beta)E=C`,

`integral p_c(z-v)E
 =integral p_c[(1+beta)E+(l_v-beta)E]
 =integral p_c(l_v-beta)E`.

This verifies the exact cancellation in SOR4. Both remaining factors
are O(delta), with the stated y derivative scales. The averaged square
E^2 is also quadratic in delta, so the entire perspective difference
has the claimed quadratic pure-spatial bound. The hidden v and I are
fixed during this calculation; a hidden-state-dependent row is neither
averaged nor replaced by a common projected coefficient.

The decomposition of the full centered increment into pure y, pure z,
and two mixed rectangles is exact. The four small/large regimes of the
rectangle follow respectively from the mixed second derivative, the
two first-derivative estimates, and the amplitude estimate. Thus its
bound is exactly the product of the two minimum factors. The pure
velocity term still has only a first power of delta, as correctly
retained by the candidate.

For b>=d, direct radial integration on
`(0,1/b)`, `(1/b,1/d)`, `(1/d,infinity)` gives respectively

`d b^(sigma-1)/(2-sigma)`,
`d integral_(1/b)^(1/d) r^(-sigma)dr`,
`d^sigma/sigma`.

These give every case in SOR6, including the logarithm at sigma one
and the surviving d^sigma contribution below order one. No receiving
mark beyond the hidden-velocity cutoff has been discarded. The same
argument after multiplying by chi_Q replaces the spatial derivative
scale by `a^(-1/sigma)+Q^(-1)` and preserves the quadratic averaged
pure-spatial cancellation.

## Macro rates and the growing-parameter interface

At `a=B h^sigma`, l_x is fixed. Substitution of
`delta=R c^(-1/sigma)` and `l_v=c^(-1/sigma)` gives the three rates
in SOR8. Above sigma one, `R c^(-1-1/sigma)` is smaller than
`R^2 c^(-2/sigma)` for R,c>=1. Below one it is generally larger and
must remain, as the note explicitly requires.

With `R^sigma=L^r`, `c=L^p` and logarithmic h-window length O(L),
the first error has exponent `1+2(r-p)/sigma`. The subunit-order
additional error has exponent `1+[r-p(sigma+1)]/sigma`. Their strict
negativity is exactly SOR9. At sigma one the strict first inequality
absorbs the displayed logarithm. For every sigma<2, first choose
`0<r<1-sigma/2`, reducing it below one if needed, then choose p between
the specified maximum and one. Thus the parameter range is nonempty.

The selected finite channel `J_c=(eta0/c)q_c` is even, dominated by
half of the original lower floor, and has rate eta0/c. Its likelihood
bound is uniform in c>=1. The first-event receiving estimate costs
`C c alpha`, but multiplication by the channel rate makes the live
drift cost O(alpha), as claimed. The reference spatial moment grows
only polynomially in c, so its lower-diagonal spatial-noise error is
exponentially small in L. This proves the stated lower trace and
does not yield a fixed-positive-h risk bound independent of c.

The estimate pays an entire frozen response difference, not a favorable
sign of either current. Its scope excludes any diagonal exchange of
limits or removal of the positive spatial-noise production in the
directed information balance. Those limitations are correctly stated.
