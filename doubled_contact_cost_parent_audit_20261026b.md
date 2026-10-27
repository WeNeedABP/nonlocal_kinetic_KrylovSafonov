# Parent audit of the direct global-cost comparison

Date: 2026-10-26. Reviewer: `/root`, separate from the author.
Frozen source: `doubled_contact_global_cost_holder_bridge_20261026b.md`,
Git blob SHA1 `45774409971e991c66729ac64f786010fd032b95`
(raw file SHA1 `9befc2bb47727db63de75a7878dbb538571155c2`).
Status: the stated conditional implication passes this reconstruction.
No global contracting cost or unconditional target theorem is supplied.

The reviewer read the complete source and reconstructed its contact,
compensation, essential-norm and time-comparison steps. The parent had
suggested the separated-tail localization and sign conventions before
the source was written; this is disclosed rather than represented as
an entirely unprompted independent proof discovery.

## Contact and signs

With Y=x0-x1 and W=v1-v0, backward transport gives Y'=W.
At the positive maximum of G0-G1-AF-psi0-psi1-B(t*-t),
the two spatial derivatives of G are A F_Y plus/minus their respective
penalty derivatives. Therefore the transport difference is -A W F_Y
plus the two penalty transports. The time derivative difference is
at least -B, including a maximum at the right endpoint. These signs
give precisely 0<=A(W F_Y+J F)+C, with the desired negative cost term.

The velocity derivatives are both -A F_W, with opposite penalty
signs. Subtracting the original coordinate compensators in the global
jump maximum inequality hence cancels exactly. No central symmetry of
the joint measure is used. On the set where both marks are small,
the remaining integrand is bounded by a source-local Hessian times
|w0|^2+|w1|^2. On its complement the joint mass is finite, and the
cost's beta growth is integrable by the two stable marginal tails
because beta<sigma. This also covers a small mark paired with a large
one. A jump landing at the singular diagonal only evaluates its
continuous cost value and does not differentiate there.

The penalty forces every positive maximum strictly inside the spatial
comparison domain and inside the velocity region where chi=1. Thus
all post-jump velocity comparisons are admissible, while neither
spatial extension of the solution nor a derivative bound through the
velocity cutoff transition is needed. From A F<2 and F>=a rho^beta,
the negative term has size at least c(a/2)^((sigma-beta)/beta)
A^(sigma/beta). It defeats the fixed localization and source constant
for one structural A. Reversing the ordered pair does not require F
itself to be even, because its two-sided comparison with rho suffices.

## Essential norms

Clipping the bounded exterior representative changes only a joint
null set; Fubini preserves the original equation almost everywhere.
The cutoff error at the contact core uses only a separated receiving
tail, bounded by the essential solution norm. For compactly
velocity-supported classical G, both even-kernel extremal operators
are continuous in the source: local uniform second differences and
the bounded stable tail give dominated convergence. Thus the a.e.
Pucci sandwich extends everywhere before a contact kernel is selected.
Interpolation between its measurable even extremizers gives the
pointwise equation with a uniformly bounded selected source. This
does not assume the original h has its essential bound at every point.

## Time modulus and scope

The equal-time estimate is proved on the larger B5/8 phase box and
times above3/8. For a final B1/2 start, a sufficiently short backward
path stopped at velocity exit from B5/8 remains in that spatial box.
The original marginal maximal bound pays exit by O(h), and its beta
moment by O(h^(beta/sigma)). On the no-exit event the larger-box
equal-time estimate applies at the actual earlier time. The source
and the individual cutoff consistency error are integrated only up
to the stop. Sending the cutoff to zero for each fixed classical
solution removes its Hessian from the final estimate. The weaker
spatial-transport power h^(beta/(1+sigma)) controls the result.

The implication applies in every dimension if its all-dimensional
global cost premise is supplied. Current one-dimensional signed
controls and finite angular diagnostics do not supply that premise.
The proof requires no measurable joint-policy selection for its
equal-time contact, and consequently avoids the arbitrary signed
microscopic-cutoff issue of a process construction. Its short-time
argument uses only a single marginal SCI law. The unrestricted
research target remains open.
