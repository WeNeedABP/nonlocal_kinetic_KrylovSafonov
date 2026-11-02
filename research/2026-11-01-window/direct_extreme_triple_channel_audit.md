# Audit of the capped independent-triple lower channels

Date: 2026-11-02. Auditor: `/root/direct_route`.

Audited exact sources:

- `direct_extreme_contact_capped_defect.md`, blob
  `73b0ad4ff4c2731f53bf90cdf745521e6c046656`;
- `direct_extreme_triple_constant_channel.md`, blob
  `aa920b6c44994743bdc008c7b8f716229095412c`.

Verdict: the stated conditional contact estimates pass. They do not
provide the contact or its propagation.

The radial integral of min(eta,b|w|^2) is exactly a structural multiple
of b^(sigma/2) eta^(1-sigma/2). Concavity of the regularized alpha-power
gives b=(alpha/2) A delta^(alpha-2). Its independent homogeneous scaling
gives the second bound A delta^(alpha-sigma); taking the smaller proves
ECD2. The displayed eta-versus-delta relation has the correct exponent.

At an endpoint within eta of the global maximum, its centered increment
is at most 2eta. The center's coefficient minus two gives cap 4eta at
the global minimum. These are bounds on the actual same solution's
increments. Their intersection with the independent receiving contact
bound legitimately bounds each residual row; no estimate on the
oppositely signed part is needed.

The coordinate transform gives exactly
T_3=partial_t+v_0.grad_x0+H.grad_Y+E_v.grad_Ex. An endpoint-only mark
changes (H,E_v) by (plus/minus w/2,w/2). A center-only mark changes
(v_0,E_v) by (w,-w). The two common channels (w,w,w) and (w,-w,0),
each of intensity lambda/2, preserve E_v and consume exactly lambda
at the endpoints and lambda/2 at the center. Their generators are
lambda/2 times L_v0 and L_H respectively. Symmetric compensators agree;
no actual receiving spatial coordinate jumps.

The remaining row budgets are nonnegative and bounded by Lambda nu.
Each contact cost second difference is bounded by
C[M+A delta^(alpha-2)]|w|^2. The separate residual estimates therefore
sum to ETC6. At a backward-time maximum, the derivative sign is
T_3 F>=T_3(cost); inserting the three original equations gives ETC7
with the displayed E_v.grad_Ex Xi and source bound 4H_0.

The global receiving comparisons and original source-domain placement
are essential. A local velocity maximum without a paid tail cannot
replace them. The selected-row interpretation in the essential-norm
paragraph is consistent provided the same selected rows are used
throughout the lower-channel and residual decomposition.

The principal remaining issues are substantive. A near-extremal pair
can be duplicated into a high/high/low triple with small defects if
the original pair is already sufficiently close, and a sufficiently
high triple maximum then forces all three individual deficits small.
However this does not establish the needed parameter hierarchy and
localization for a uniform oscillation theorem. Nor does a constant
kinetic subsolution inequality by itself preserve a diagonal algebraic
identity under upper half-relaxed limits. A positive-measure overlap
argument, such as the child's subsequent reference-channel lemma,
requires an actual comparison/initial-layer payment before it can
transfer to the original rows.
