# Reflecting the favorable part of the unused common jump channel

Date: 2026-10-28. Author: /root/ihl_audit.
Status: exact additional generator control for PCS; no Lyapunov profile
or process-level existence conclusion.
Dependency: `coupling_pair_shift_synchronous_residual.md` (PCS),
blob e11e2f23c4a7406bc63c5767573781c1b118f447.

The PCS construction synchronizes the common remainder after extracting
the two finite selected shift channels. In dimension one, part of this
remainder can instead be reflected when that decreases the candidate.
This never makes the safe generator bound worse.

Fix a current difference W and target u, d=W-u!=0. Write
ell(w)=|w|^(-1-sigma), and retain PCS's identical selected marginal

    j_d(w)=(lambda/2)[min(ell(w),ell(w+d))
                            +min(ell(w),ell(w-d))].

The unused common density is min(k_1,k_2)-j_d. It dominates
lambda ell-j_d>=0. For a candidate phi, define the even set

    E={w : q_phi(W,2w)<0},
    q_phi(W,xi)=[phi(W+xi)+phi(W-xi)-2phi(W)]/2.

Use joint jump (w,-w) with density (lambda ell(w)-j_d(w))1_E(w).
Synchronize all the other common density. Because E is even, the
reflected marginal density in either velocity is the same selected
even function; thus both marginals remain EXACTLY k_i. The unmatched
excess still has difference density |k_1-k_2|. Every joint channel
remains symmetric, so symmetric truncation creates no drift.

Changing variable xi=2w, the extra difference density on favorable
marks is lambda 2^sigma m_d(xi), where

    m_d(xi)=ell(xi)
          -[min(ell(xi),ell(xi+2d))
                           +min(ell(xi),ell(xi-2d))]/2 >=0.

The safe PCS generator bound therefore improves to

    (Lambda-lambda) integral (q_phi(W,xi))_+ ell(xi)dxi
    +(lambda 2^sigma/sigma)
                  [phi(u)+phi(2W-u)-2phi(W)]/|W-u|^sigma
    +lambda 2^sigma integral min(q_phi(W,xi),0) m_d(xi)dxi. (PSR1)

The last term is nonpositive. Near xi=0 with d fixed, m_d(xi)
has the full stable singularity, so C2 tests pay the same small-mark
integrability as before. For power growth alpha<sigma the large-mark
integral is also finite. All coefficients in PSR1 follow from
j_d(xi/2)/2=lambda 2^(sigma-1)[min(ell(xi),ell(xi+2d))
                                      +min(ell(xi),ell(xi-2d))].

There is also a separate reflection-only action: omit both selected
shift channels, reflect lambda ell on {q_phi(W,2w)<0}, and synchronize
the rest of the common density. Its safe bound is

    (Lambda-lambda) integral (q_phi)_+ ell
                       +lambda 2^sigma integral min(q_phi,0)ell. (PSR2)

For an admissible power-growing test this is also the formal
|u|->infinity limit of PSR1, since the selected rate times its increment
tends to zero and m_d converges pointwise toward ell as |d| increases
without bound (monotonicity is not needed).
One may simply use the direct construction, so no limiting coupling
argument is needed to obtain PSR2 at the generator level.

In the projective variables of `coupling_pair_projective_boundary.md`,
put delta=(z-u)/S(z). The additional normalized integral is

    lambda 2^sigma integral min(Q_f(z,eta),0) |eta|^(-1-sigma)
      [1-(min(1,(|eta|/|eta+2delta|)^(1+sigma))
          +min(1,(|eta|/|eta-2delta|)^(1+sigma)))/2] deta.   (PSR3)

The bracket lies in [0,1]. This supplies an exact extra action for a
profile search. It does not prove that any profile works at arbitrary
contrast, nor that the singular selected-rate process exists without
the stopped/truncated limit already left open by PCS.
