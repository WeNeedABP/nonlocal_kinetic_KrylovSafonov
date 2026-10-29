# Independent audit of favorable reflection in the unused common channel

Date: 2026-10-28. Auditor: /root/entropy_compatibility.
Source: `coupling_pair_shift_reflection_remainder.md`, Git blob
`1d5c6ea32ad41d0d5173dcdcee4ff2e4eb6ff13a`.
Verdict: **NO GAP in the additional generator control.**
No continuous profile or process-level singular-rate limit is supplied.

The remaining common density after PCS is min(k1,k2)-j_d, which dominates
lambda ell-j_d. The favorable set defined by the centered increment at 2w
is even. Reflecting precisely this even subdensity therefore gives the same
marginal density to both velocities, while subtracting it from the synchronous
remainder keeps that remainder nonnegative. All marginal rows remain exactly
k_i, and the unmatched difference density remains |k1-k2|. The selected
paired channels together, the reflected density, the synchronous remainder,
and the excesses are invariant under sign reversal, so no truncation drift
is introduced.

Under xi=2w, the reflected density is

    [lambda ell(xi/2)-j_d(xi/2)]/2
       =lambda 2^sigma ell(xi)
        -lambda 2^{sigma-1}[min(ell(xi),ell(xi+2d))
                              +min(ell(xi),ell(xi-2d))]
       =lambda 2^sigma m_d(xi).

This checks both the factor 2^sigma and the half weight in m_d. Since
0<=m_d<=ell, the added term is exactly the displayed nonpositive integral
against min(q_phi,0). Centered C2 behavior pays the origin; power growth
alpha<sigma pays infinity. The safe unmatched upper bound can therefore
be retained unchanged while adding this favorable term, proving PSR1.

Omitting the selected channels makes the entire floor lambda ell available
for the same reflection rule, proving PSR2 directly. For an admissible
power-growing test, PSR1 also converges to PSR2 as |u| tends to infinity:
the selected contribution is O(|u|^{alpha-sigma})+O(|u|^{-sigma}) and
vanishes, while dominated convergence applies to m_d -> ell because the
negative centered increment times ell is integrable. This does not require
monotone convergence or convergence of any stochastic coupling.

Finally m_d(R eta)=R^{-1-sigma}|eta|^{-1-sigma} times the bracket in PSR3
when d=R delta. The jump measure contributes R, and the candidate increment
contributes R^alpha, yielding exactly the R^{alpha-sigma} normalization.
The bracket is in [0,1] since each minimum is in [0,1]. Thus PSR3 is the
correct projective form, with no additional factor or omitted drift.
