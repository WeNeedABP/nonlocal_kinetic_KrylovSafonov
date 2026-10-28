# Independent audit of the reversed dissipative representation

Date: 2026-10-28. Reviewer: `/root/reset_trace`. Final source:
`label_rigidity_reverse_dissipative_scope.md`, blob
`7728640b4524b5870d907d4851cd77e91d2cc356`.

Verdict: **NO_GAP_FOUND for the conditional-expectation lemma and its
stated source scope**. An endpoint qualification requested during this
audit is incorporated in the frozen source; it changes no almost-everywhere
claim.

For r<T, the restriction of the reversed continuous curve to (r,T)
recovers the original position path on [0,T-r] by continuity. At r=T
the restriction is empty, so that sigma-field identification is correctly
not asserted. This endpoint is irrelevant to the dr times law statement.
For almost every deterministic s>0, left difference quotients of the
original position recover V_(s-), which equals V_s almost surely by
Fubini over the countable jumps of each cadlag path. Thus V_s is
measurable with respect to that position past. The martingale tower
property then gives the reversed derivative as the conditional mean
of -V_T given the whole reversed future curve. No spatial graph field
is used. Square integrability of V and X_0 pays the finite expected
curve energy, the affine extension, and the reverse variance identity.
Conditioning on an initial immutable tag preserves these calculations.

I independently opened the primary manuscript of Bianchini and Daneri,
*On the sticky particle solutions to the multi-dimensional pressureless
Euler equations*, arXiv:2004.06557v1, PDF pages 5--6 (printed pages 5--6),
and checked the restriction map, formula (3.2), and Definition 3.4:
<https://arxiv.org/pdf/2004.06557>. They condition the assigned initial
velocity on the future-curve restriction; the definition equates that
conditional velocity with the curve derivative almost everywhere.
Their dissipative class permits crossings, whereas the sticky property
adds coincidence of future curves after intersection.

Accordingly this representation holds for every kinetic square-integrable
martingale and supplies no additional sticky selection, position flow,
or one-sided spatial velocity estimate. A current graph identity does
not recover the entire original past from the current position. The
source correctly does not infer pressureless-Euler uniqueness or resolve
the stable kinetic label/regularity problem from this representation.
