# Independent audit: reverse entropy and fractional affinity budgets

Date: 19 November 2026 UTC.

CANDIDATE_VERSION: `notes/duality_reverse_entropy_and_hellinger_budgets.md`,
Git blob `5ea83fa94658e76e8bb8a2123300f88f5e41eb94` (locally verified).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written mathematical review
by `/root/kinetic_mollification`, a separate live agent from author
`/root/adjoint_duality`. Reconstructed all constants and carriers directly.
Read the complete candidate and its complete point-prior companion
`notes/duality_relative_fisher_carrier_obstruction.md`.
No formal verification or numerical validation is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: the all-finite-prior auxiliary Gaussian
translation/reverse-entropy bound, its sharp power threshold, the
fractional-affinity dissipation and its mass budget, and the stated
physical-source limitations. No physical-time coercivity, adjoint density,
or unrestricted kinetic Holder conclusion is included in the candidate
or this verdict.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Most fragile calculations reconstructed

For one x/v coordinate, factor `h^p` from Q_p. Direct inversion gives

    Q_p^(-1)=h^(-p)[[h^(-2),h^(-1)],[h^(-1),2]],
    (Q_p^(-1))_(vv)=2h^(-p)I.

Thus the Gaussian-translation entropy contributes exactly
`M d b/(m h^p)` after averaging the fixed Bessel noise, whose variance
is `(b/m)I`. The latent-variable/data-processing proof does not assume
a finite moment of the prior; the only second moment used is that of
this independent observation noise.

The rescaled determinant of `B_p=Q_p'/2` is
`(p^2+2p-1)/4>0` for p>=1. Both f_h and g_h therefore solve the same
positive, phase-constant auxiliary diffusion. Differentiating reverse
relative entropy produces the carrier g_h, exactly as claimed.

Integration by parts in h yields

    int_eps^H h^theta I_rev(h)dh
      =eps^theta D_rev(eps)-H^theta D_rev(H)
                         +theta int_eps^H h^(theta-1)D_rev(h)dh.

The lower boundary tends to zero precisely under the advertised
condition theta>p when only the all-prior E2 bound is used. Dropping
the nonpositive terminal term gives the coefficient
`theta/(theta-p)` in E4, with no omitted terminal sign.

For a unit point prior, `trace(B_p Q_p^(-1))=d(p+1)/h`, while
`(Q_p^(-1) B_p Q_p^(-1))_(vv)=p h^(-p-1)I`, also obtained by
differentiating the vv block of Q_p^(-1). Expanding the reverse
Fisher square and integrating its cross term gives

    I_rev=dbp/(m h^(p+1))-d(p+1)/h+I_(B_p)(g_h).

Gaussian-score conditional Jensen gives
`0<=I_(B_p)(g_h)<=d(p+1)/h`. The leading positive term therefore
forces divergence at theta<=p, including logarithmic divergence at
theta=p. Smooth-prior approximations and Fatou genuinely preclude
a uniform all-prior endpoint bound; this is not a singular-prior
artifact.

For the affinity perspective write

    F_q(f,g)=g phi_q(f/g),
    phi_q(r)=q r+(1-q)-r^q,
    phi_q''(r)=q(1-q)r^(q-2).

The perspective Hessian on gradients is exactly
`q(1-q)g r^q |grad log r|^2_B`; no factor r has been dropped or
changed. The equal-mass deficit has range [0,M], so its decay along
the common heat flow supplies the unweighted estimate E6 for every
strict 0<q<1.

For an explicit admissible approximation, truncate phi_q'' by nested
nonnegative cutoffs on `(1/n,n)`, and fix the primitives by
`phi_n(1)=phi_n'(1)=0`. Then phi_n are convex with bounded slopes,
increase to phi_q, and are bounded above by phi_q. Their perspective
deficits have the same integrable linear mass majorant. Positive-time
cutoffs followed by monotone convergence recover the displayed
nonnegative Hessian term. No entropy assumption at h=0 is needed.

## Source and hypothesis checks

The candidate correctly retains fixed m, arbitrary finite nonnegative
prior, b in (0,1), p>=1, and theta>p for the reverse carrier. It does
not use the weaker forward-carrier weight threshold for g_h.

It also correctly records that
`partial_f F_q=q-q r^(q-1)` is unbounded as r tends to zero.
A generic signed total-variation physical source cannot be paired
with this derivative on mass information alone. The physical local
matrix-flux carrier g_h is not replaced by f_h, and the Bessel second
component is not silently made into a local diffusion. These remain
open interfaces rather than conclusions of E4 or E6.

ISSUES: no material mathematical issue found in the frozen scope.
The estimates are additional auxiliary resources, not a resolution
of the original theorem.
