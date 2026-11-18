# Independent review of TKH29 v2

TKH29 v2, source blob **5ed5d24c8d0f77d25510feb963c16cd8cf63296e**,
was reviewed on 18 November 2026. Verdict **NO_GAP_FOUND** for the fixed
horizon observer, its positive-floor original marked current and the
stated conditional fine and coarse observation bounds.
[Revised source](../notes/native_tempered_kinetic_horizon.md)

I compared both frozen source texts and checked every changed
mathematical paragraph. The complete independent v1 analysis, review
blob **17c1cad65a5eb7cd28a866d6f7479631c8197f5c**, reconstructs the
packet domination, count promotion, free-phase generator cancellation,
fixed-floor first variation and the GTR reference application.
[Full reconstruction](audit_entropy_tempered_kinetic_horizon.md)

For the added derivative paragraph the separated timestamp pair has
uniformly bounded inverse. Each derivative of its two-mark image
density costs a fixed-order constant times \(2^j\) per derivative.
All positive-order derivatives of \(\sqrt{1+|w|^2}\) are bounded;
the chain rule therefore gives \(|D^\alpha\rho|\le C_\alpha\rho\).
Other packets are independent positive convolutions. The promotion
recursion dominates each fixed-order sum
\(\sum_j2^{j|\alpha|} f_j\) by a multiple of the full density \(K\).
Thus the stated distributional derivative estimates and \(W^{n,1}\)
follow for each fixed \(n\). In particular \(\|\Delta_w^2 K\|_1\)
costs \(C|w|^2\) at a positive floor, enough for the full small-mark
compensator when \(\sigma\ge1\).

For the revised endpoint, write \(p(z)\le C e^{-c e^{c'z}}\) for one
bad noise and use the actual independent observation noises to obtain
\(\binom{k}{l}p(z)^l\). With \(l\ge c_0 k\), the factor
\(\binom{k}{l}\le2^k\) is absorbed and any prescribed \(e^{-A k z}\)
holds above a starting scale depending on \(A,c_0\) and the structural
data, uniformly in \(k\). For fixed \(k,l\) the starting scale may
depend on \(k/l\). The revised GTR provenance points to the checked
reference theorem ea80aaf701aa8819c1ae91c52b792d6c55d5f1bc.
The native true-receipt history and the classical target remain open.
