# Independent audit of the upper-core ordered-envelope construction

Date: 2026-11-04. Auditor: /root/core_response.
Audited source: regularization_upper_core_ordered_envelopes.md,
Git blob 071c35ad2341df54ff0f8a12f5eabbf892149953.
Disposition: **NO_GAP_FOUND in OEG's stated auxiliary construction and gate.**

The source was read in full. The contact geometry, essential-source
repair, linear weak Dynkin argument, sharp envelope gap, and decoder
were reconstructed independently. The finite-clock/diffusive bridge
is correctly left open.

## 1. Galilean contacts and source repair

In \((Y=x-tv,V=v)\), the penalties in OEG2 are ordinary quadratic
phase penalties. Transport moves both output and active input along
their respective free flights with unchanged penalty. The derivative
identity at a differentiability point and the paired receiving
comparison therefore have the asserted signs.

The physical velocity increment in these coordinates is \((-tq,q)\).
Its penalty norm gives exactly the one-sided curvature constant
\(2\alpha b(1+t^2)\). The high sup envelope is semiconvex; the low inf
envelope is semiconcave.

On each fixed output compact, the global polynomial native bound
excludes distant input optimizers against the quadratic cost.
For fixed parameters these contacts eventually lie in the native
classical region. The growing-box claim can be implemented by a slow
diagonal because the additional displacement grows sublinearly in the
center radius. This also places the selected source and receiving
margins inside the classical region.

The source exceptional-set repair is valid. At a fixed finite receiving
radius the extremal operator and native transport derivative are
continuous, so their essential inequalities extend to every input.
The omitted Borel tail is bounded by
\[
C\{(1+M_n)^\alpha R_n^{-\sigma}+R_n^{\alpha-\sigma}\}.
\]
Nested radii \(M_n\le R_n\to\infty\) make this vanish at fixed alpha.
Reintroducing the literal tail gives the claimed everywhere input
extremal inequalities without evaluating a coefficient representative
at a null-set contact.

The common smooth auxiliary cutoff preserves \(H_n\le G_n\).
Its receiving modification is only in a distant velocity tail when
the stopped source lies in the inner box, and its cost is paid by
the same polynomial estimate. For each fixed native field the cut-off
envelopes are globally Lipschitz and retain local measure-valued phase
Hessians. No uniform Lipschitz constant in the native index is needed.

## 2. Upper-core algebra and full curvature

The outer enlarged sign rows differ from the old maximal/minimal
integrands by \(\lambda|\delta^2F|/4\). On the constant upper core,
writing \(P=(\delta^2F)_+\) and \(N=(\delta^2F)_-\), the high difference
from the maximal integrand is
\[
\frac{\lambda}{4}(P+N)-\frac{\Lambda}{2}N,
\]
while the low difference from the minimal integrand is
\[
-\frac{\lambda}{4}(P+N)+\frac{\Lambda}{2}P.
\]
These identities reconstruct exactly. The semiconvex or semiconcave
bound pays the respective bad sign by
\(C\alpha b(1+t^2)r^{2-\sigma}\).
Thus the statement really retains the full absolute curvature,
including the core.

## 3. Actual-law absolute continuity and weak Dynkin

The literal law consists of one additive constant truncated-stable
inner driver and finitely many outer potential proposals on every
finite horizon. Conditional on the potential clock and its last
proposal before a positive deterministic time, the final positive-age
segment is an independent additive kinetic inner evolution.

The inner Fourier exponent differs from the full stable kinetic
exponent by at most \(C h r^{-\sigma}\). The latter controls both
Fourier phase coordinates after integration over the positive age.
Its exponential is integrable, giving an additive phase density.
Mixture over the final age and history proves actual deterministic-time
absolute continuity. Hence actual stopped time occupation ignores
joint Lebesgue-null source sets. No uniform density bound near zero
age is used.

For each fixed field, the semiconvex/semiconcave phase Hessian is a
locally finite signed measure. Integrating second differences over a
compact source set costs \(C|q|^2\); the stable integral is finite
because \(\sigma<2\). Therefore the constant-core operator is a
locally integrable function. Together with the bounded finite outer
operator, OEG10 is a legitimate distributional LINEAR inequality
after the row has been selected.

The order of mollification is correct:

- The constant core commutes with convolution.
- The transport commutator is bounded by the phase smoothing radius
  times the fixed-field spatial Lipschitz constant.
- For the finite outer part, replacing \(F*\eta\) by \(F\) in the
  selected linear operator converges uniformly, while convolution of
  the bounded Borel function \(L_{\rm out}^kF\) converges almost
  everywhere.

Thus the outer commutator is uniformly bounded at the fixed parameters
and tends to zero almost everywhere. Actual occupation absolute
continuity and dominated convergence pay its expectation. The time
mollifier is one-sided into the available future buffer. Endpoint
convergence is uniform, including the actual post-jump exit.
Nonnegativity and Fatou pass the mollified curvature term.
No commutation of a nonlinear Pucci operator with convolution has
been assumed.

## 4. Own-law budgets and their parameter dependence

The initial inequalities \(H_n\le W_n\le G_n\) give the proper raw
deficit direction at the low and high initial receiving laws.

The sharp overshoot is \(O(\alpha)\) times a subquadratic phase weight.
Subtracting or adding the quadratic envelope penalty leaves a global
overshoot bound
\(C_T\alpha(1+|z|)^{\beta/2}+o_n(1)\), uniformly for \(b\ge1\).
The coefficient of the penalty also contains alpha, so maximizing
the remaining shift term is a bounded scalar optimization independent
of the native index and of \(b\ge1\).

The common cutoff cannot increase distance from \([0,1]\).
Stable upper-bound moments and the jump-splitting maximal estimate
give the claimed \(R^{-\sigma}\) velocity-exit tail.
They pay the genuine post-jump overshoot and removal of the growing
source stops. Applying the stopped inequality and bounding the
possible negative raw deficit by the overshoot then gives both
clipped fidelity and the pre-exit full-curvature bound OEG14.
The stated \(C_T\) retains the horizon cost; it is not horizon-uniform.

## 5. Sharp variational gap

Subtracting the two optimizing expressions and using
\(|q_0|^2+|q_1|^2\ge|q_1-q_0|^2/2\) gives OEG15 with the correct
coefficient \(\alpha b/2\).

For \(R=(|a|^2+|w|^2)^{1/2}\), the gauge bound
\[
\rho_0(a+tw,w)\le C_T^\circ\max(R,R^{1/p})
\]
is valid. The large-\(R\) branch is decreasing for the stated lower
bound on \(b\) and sufficiently large native index. On \(R\le1\),
maximizing
\[
A_nR^{q_\alpha}-\frac{\alpha b}{2}R^2
\]
gives the optimizer
\(R^{2-q_\alpha}=A_n/(bp)\) and the exact value displayed in OEG16.
The optimizer lies in the required branch.

Taking logarithms and then the alpha derivative yields
\[
\frac{1-M_{\alpha,b,T}}{\alpha}
\longrightarrow
\frac{1+\log(bp)}{2p}-\log C_T^\circ.
\]
This includes the spatial exponent and the transport shear.
The native-index limit precedes the alpha limit, so its seminorm
excess does not contaminate this coefficient.

## 6. Common spatial decoder on the two new laws

The even finite receiving kernel is dominated by the stable kernel.
The raw curvature and receiver overshoot bounds therefore supply
the receiving fidelity estimate on each law separately.
On \(|V|\le R\), its density comparison with the common uniform
velocity ball costs \(R^\sigma\), exactly as stated.

Monotonicity and one-Lipschitz continuity of clipping preserve
\[
0\le m_1-m_0\le1-\delta.
\]
Thus \(m_0\le\delta/4\) and \(m_1\ge1-\delta/4\) are disjoint events
at a fixed time-position point. A single Borel decoder can be chosen
from these two sets. Markov's inequality divides the respective
mean errors by delta, and the complementary velocity event costs
\(C_TR^{-\sigma}\). This gives OEG20, including the native error
divided by delta.

After the stated limits, optimizing \(R^\sigma\) yields the square
root of \((1+b r^{2-\sigma})/D_{b,T}\).
For \(b=r^{-q}\), \(0<q<2-\sigma\), the numerator stays bounded and
the denominator grows like \(\log(1/r)\). The asserted logarithmic
risk bound follows.

This is a valid new-law decoder construction using two ordered
envelope fields. It does not require a shared coefficient row,
a common scalar field on the tagged mixture, or a decoder transfer
from a previously controlled law.

## 7. Scope

The actual rows still have full stable outer tails. A fixed-core
communication component may shrink faster than the displayed
decoder risk. UDR applies only after the required bounded-maxjump
diffusive regime and its fixed-class onset have been reached.
Large-jump suppression, horizon growth, and transformed penalties
remain unpaid in this note. OEG correctly retains all of these
obligations and does not claim the unrestricted target is resolved.
