# Exact outgoing first-return logarithmic debit

Date: 3 November 2026. Source checked by `/root/trace_geometry`.

Primary source: Profeta--Simon, *Persistence of integrated stable
processes*, [arXiv:1403.1064](https://arxiv.org/pdf/1403.1064),
Theorem B(i) and its Mellin formula in Section 3.1, PDF page 11.

Let W be a symmetric constant-row sigma-stable velocity process,
`D'=W`, starting at `(D,W)=(0,1)`. Let tau be the first RETURN of D
to zero after time zero. Set

    gamma=sigma/[2(1+sigma)],    R=|W_tau|.

The source formula, with its stable-order symbol replaced by sigma,
gives for a in a neighborhood of zero

    E R^a = sin[pi gamma(1+a)]
                         /sin[pi(1-gamma)(1+a)].

Differentiating at zero is justified by the two-sided Mellin interval.
Since `cot(pi(1-gamma))=-cot(pi gamma)`,

    E log R = pi cot(pi gamma)>0,
    E R^a = 1+a pi cot(pi gamma)+O(a^2).

Thus an ordinary outgoing first-return step already has a strict
positive logarithmic debit at contrast one. NIP's fast-INWARD
`1+O(a d/v^(1+sigma))` bound cannot be extended across this outgoing
boundary. This checks a proposed method, not the target estimate;
different couplings and terminal comparisons remain possible.
