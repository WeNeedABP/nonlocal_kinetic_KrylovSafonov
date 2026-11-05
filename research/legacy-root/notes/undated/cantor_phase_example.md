# A perfect Cantor set of affine-phase switching times

Version CPE1, 2026-10-24. This is a concrete example of the independently reviewed APP1--APP6 theorem in `affine_phase_packed_switching.md`, frozen `991651868e1c741cffb755a1ccae77ded86bd9ab`, with whole audit `affine_phase_packed_switching_audit.md`, `4eaccb2e59ddda0e3585458a35cbceb96500c9e9`. The parent supplied the packing calculation, and this author reconstructed it before writing the present proof. No new process construction or unrestricted-kernel claim is made.

Let C be the middle-third Cantor set in [0,1], and let {I_j} be the connected components of (0,1) minus C. These are its deleted open gaps. Their union has full Lebesgue measure, while the complement C is uncountable and perfect. Fix

\[
 \frac{\log 2}{\log 3}<\theta<1.
\]

There are 2^(m-1) gaps of length 3^(-m), m>=1. Consequently their global theta-power sum is

\[
 C_\theta=\sum_{m\ge1}2^{m-1}3^{-m\theta}
       =\frac{3^{-\theta}}{1-2\,3^{-\theta}}<\infty. \tag{CPE1}
\]

For an arbitrary interval J contained in (0,1), put ell=|J|>0 and choose the integer k>=0 such that

\[
 3^{-k-1}<\ell\le L:=3^{-k}<3\ell.
\]

After k stages, the surviving Cantor cells have length L. Distinct cells are separated by a gap of length at least L. Since ell<=L, J has positive-length intersection with at most two such cells. Each cell is an affine copy of the entire construction, so the sum of the theta powers of all later gap lengths inside it equals C_theta L^theta. Restricting those gaps to J only decreases each length. Thus the gaps deleted after stage k contribute at most

\[
 2 C_\theta L^\theta
 \le\frac{2}{1-2\,3^{-\theta}}\ell^\theta.           \tag{CPE2}
\]

Every gap removed through stage k has length at least L. An interval of length at most L can intersect at most two pairwise disjoint such gaps in positive length: if it met three, the complete middle gap and positive portions on both sides would already force length greater than L. Their at most two fragments contribute at most 2 ell^theta. For k=0 there are no such gaps, and the same upper bound remains valid. Combining this with CPE2 gives the EVERY-INTERVAL packing inequality

\[
 \sum_j |J\cap I_j|^\theta
 \le A_\theta |J|^\theta,
 \qquad
 A_\theta=2+\frac{2}{1-2\,3^{-\theta}}.             \tag{CPE3}
\]

Zero-length endpoint intersections have no effect. This proof also covers arbitrary open, closed or half-open choices for J, since changing endpoints changes no lengths.

Now assign an arbitrary normalized affine spacetime phase (a_j,b_j) and an arbitrary admissible Borel coefficient A_j(a_jt+b_j dot x,v,w) to EACH deleted gap, independently between gaps. At times in C assign any admissible coefficient. APP applies with theta and A_theta, so its target-shaped interior Holder estimate holds in every spatial dimension, with constants only d,s,lambda,Lambda,theta. It is uniform over all these independent assignments, despite an uncountable perfect set of time cuts. The solution need not share the phase structure.

The conclusion uses APP's finite coarsenings and deterministic classical-test time corrections. It does not assume a Markov process can be built by naively concatenating infinitely many different state-dependent clocks across C. It remains a proper-subclass theorem, with the same explicit classical domain and essential norms as APP; it does not settle the unrestricted target.
