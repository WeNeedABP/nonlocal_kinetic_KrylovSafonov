# Audit of the paired Gaussian base reassignment clock

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Exact source: `notes/challenge_paired_gaussian_base_reassignment_clock.md`,
Git blob `3e7b87fd599ed4f6ff4447963bf4e29df4ccc220` (**SMR37**).
Verdict: **NO_GAP_FOUND** in the stated same-prior, explicit-residual scope.

This audit independently reconstructs the source's algebra and estimates.
The auditor previously audited BRH37 and RCL37, which are disclosed source
dependencies; the paired base reassignment estimate itself is the present
author's work with the root's stated large-mark input.

## 1. Exact row reassignment

With the source notation, integrating the colored old-output probability
first gives

    int nu(dz) B(z) E_(rho_z) F(Y) = int P R^p F.

The original base-row current is therefore exactly
`(1-p) int nu B E_rho[b_w(A_h-1)]`. The material/source-completed
colored term is `(2-p) int nu B q(1-T_h)`. Pairing h and -h yields S3
without replacing the actual row, the old decision, or the source law.
The expectation defining `bhat_w` is the same for both signs because the
physical row is even. No parity of the posterior ratios is required.

## 2. Small marks and the no-moment Gaussian entropy identity

For every positive Gaussian convolution C,

    log C(y+h)+log C(y-h)-2 log C(y)
        >= -|Gamma^(-1/2)h|^2.

Apply this to the colored convolution before dividing by the base. This
gives `A_h A_-h >= exp(-p B_P)`, with `B_P>=0` by applying the same
semiconvexity to P. Arithmetic-geometric mean then gives

    (2-A_h-A_-h)_+ <= 2(1-exp(-p B_P/2)) <= p B_P.

The shifted relative entropies in S6 are finite: couple identical original
sources and shift only their Gaussian noise, then use data processing.
Each is at most `M|Gamma^(-1/2)h|^2/2`. Their negative logarithmic parts
are integrable by the elementary equal-mass entropy bound. Consequently
S6 is an actual signed integral identity, not a formal cancellation of
infinite source moments.

The elementary row inequality `b X >= a_0 X-Q X_-`, followed by the exact
old-output marginal and `R^p<=G_max^p`, now proves S7 and S8 with the stated
quadratic error. In particular, the bound applies to the paired incoming
negative part, not to each oriented current separately.

## 3. Large marks and the residual mean

The normalization S9 follows directly from

    M_h^(1/eta_p)=B/B_h,
    A_h^(-1/eta_p)=R(y+h)^(p-1)/R(y)^(p-1).

For x>0, `(1-x)_+ <= eta_p x^(-1/eta_p)`; its expectation gives the first
bound in S10. Convexity of `x -> x^(-1/eta_p)` gives the second. After
subtracting the single `a_0 j_h` contribution, the remaining exact
algebra is

    (1-p)(bhat_w-a_0)(M_h-1)+(2-p)(q-a_0)(1-T_h)
      = (q-a_0)Phi(T_h)
        +(1-p)(M_h-1)(bhat_w-q).

This verifies both the coefficient and the sign of S11-S12. Convexity
gives `Phi>=0`, but the final mean term need not have either sign. S13
integrates `M_h` with the actual old Euler weight; Jensen and the exact
shifted mass identity yield its bound by `G_max^p M`. No sourcewise bound
on `M_h` is being assumed.

## 4. Full stable allocation and scope

The small-mark error integrates `p Q G_max^p M |kappa w|^2` on
`|kappa w|<=1`; the large-mark error integrates a constant multiple of
`p Q G_max^p M` on the complement. Both give the finite full-stable
quantity `C_(d,sigma) p Q G_max^p M kappa^sigma` for every `0<sigma<2`.
The same `a_0 Bcal` is retained over both pieces, so BRH's reserve is
counted once. The actual receiving and retained source resources have
not been spent by this calculation.

The remaining means in S8 and S12 are explicit, potentially adverse,
and unpaid. The note does not infer a complete-current lower bound,
does not change the selected law, and does not assert that an unweighted
height budget controls the amplified residuals. Finite-annulus identities
and the separately finite fluctuation error suffice for the declared
full-stable scope; no new convergence assertion for an isolated signed
raw term is needed.
