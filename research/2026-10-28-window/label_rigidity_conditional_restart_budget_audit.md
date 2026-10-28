# Independent audit of conditional restart radial budgets

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Result: **NO_GAP_FOUND** in the focal criterion and the explicitly scoped
actual-law budget diagnostic.

Frozen source: `conditional_radial_budget_restart_criterion.md`, blob
`634c46aedc97f8b85822ded30d800d8c3c903d68` (CRB).
The auditor read the source in full and independently reconstructed the
scaling, entropy comparison, periodic pulse construction, and final
unconditional differentiation statement. TBE's deterministic-envelope
extension is separate and was not reused as an unproved random-envelope
assertion.

## CBA1. Exact scaling and focal entropy

Under w=r w', the normalized Levy measure contributes r^sigma while
the copy-time weight contributes min(1,(|w|/r)^sigma). Their product is
exactly min(1,(r/|w|)^sigma)dmu_c(w), with the two cases |w|<=r and |w|>r
matching directly. Physical time contributes the remaining r^(-sigma).
Thus CRB1.2 is the exact normalized ARE payment, not only an upper bound
by the global logarithmic norm.

At the chosen tag-one density point, the immutable opposite tag confines
all cylinder occupation to its small complement D_r. Stable confinement
gives q_r>=c=3tau/4. Finite normalized cost supplies an actual conditional
density and entropy bound. Jensen gives
int_(D_r)rho log rho>=q_r log(q_r/delta_r), and for small delta_r the
right side increases for q_r>=c. Dividing by log(1/delta_r) verifies the
strict liminf threshold CRB2.2 and its sublogarithmic corollary. If the
complement is null, finite cost alone contradicts positive occupation.
No rate of ordinary Lebesgue differentiation is assumed.

The all-event conditional supremum identity is the exact essential
supremum of E[Y|F_s], obtained in the reverse direction from its superlevel
events. The actual focal event needs only its own average, a genuinely
weaker requirement. The criterion retains this distinction.

## CBA2. The pulse law is an actual stable law

After the initial integer N is sampled and retained, the coefficient is
deterministic in time and increment. Its additive time-inhomogeneous Levy
law has the stated even compensator, stable bounds, zero symmetric drift,
and no Brownian covariance. Mixing while retaining N preserves these
characteristics. The prescribed compact initial law causes no additional
coefficient or existence issue.

The radial band has logarithmic length n, giving
D_t=epsilon^2 |S^(d-1)| n 1_(P_n)(t). For an interval of length h,
counting pulse centers gives at most nh+2 relevant centers, hence the
bound 4h+8/n, while the trivial bound is nh. Splitting at n=h^(-1/2)
gives C sqrt(h). It is deterministic for EVERY n, so it survives every
conditioning event in every F_s. The exponential prior on N also makes
the unconditional expected D_t uniformly finite.

Dirichlet approximation at an irrational t_0 supplies unbounded
denominators with |t_0-p/n|<1/n^2. The whole backward interval of length
1/n^2 then lies in the pulse of half-width 2/n^2. Conditioning on N=n
gives normalized global cost proportional to n. For the exact physical
scale r_n=(1/(tau n^2))^(1/sigma), the subband exp(-n)<|w|<r_n already
has logarithmic length n+log r_n. This gives the claimed divergent exact
payment, with the displayed logarithmic correction and factor tau.

Countability of N and positivity of every p_n imply that a deterministic
almost-everywhere envelope would have to dominate all n simultaneously
at almost every time. The same Dirichlet argument makes their supremum
infinite at every irrational time, so no finite locally integrable
deterministic envelope exists.

## CBA3. Limits of the diagnostic

For finite unconditional E int D, the truncated costs D^(r) decrease to
zero almost everywhere and are dominated by D. At a common Lebesgue
point of the expectations of D^(a), for countably many fixed a decreasing
to zero, bound the moving-scale average by the fixed-a average and then
let a decrease. This proves CRB5's unconditional normalized limit. It
does not control the same expression after division by a vanishing
entrance probability.

The pulse events are not claimed to be phase entrance events or to have
the uniformly compact rescaled initial support required for the entropy
constant. Nor is the chosen remainder reference optimal after conditioning:
conditional on N, the coefficient itself is deterministic. Accordingly
the example refutes only the claimed budget implication. It proves no
immutable label, entropy failure for the actual law, or counterexample
to the original Holder target. The frozen source states these limitations
explicitly.
