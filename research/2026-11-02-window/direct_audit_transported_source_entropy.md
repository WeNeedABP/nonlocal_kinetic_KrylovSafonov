# Audit of the transported actual-source relative entropy estimate

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Source: `current_transported_source_relative_entropy.md`, frozen blob
`6b582f2008c33545996d8488661c0cef900aa9df`.
Verdict: **NO_GAP_FOUND** in SKL1--8. SKL9 is a stated implication of the
separate commuting-window calculation, not an independent proof of it.

The augmented Euclidean triangle inequality gives exactly

    sqrt(1+|z+b|^2/r^2)
       <=sqrt(1+|z|^2/r^2)+|b|/r
       <=(1+|b|/r)sqrt(1+|z|^2/r^2).

The rational-kernel log ratio is therefore at most
2p log(1+|b|/r), with no additive constant and the correct zero at b=0.
Changing to the independent coordinates of q_S(x-a v)p_R(v) sends a
physical velocity mark w to the translation (-a w,w). Product relative
entropy adds, and retaining the SAME latent incoming point and mark
before marginalization proves SKL5 by the log-sum inequality. This
coupling is only a simultaneous source/old observation; no future path
or posterior row has been replaced.

The entropy variational bound in SKL6 uses normalized source P and
normalized old Q. Its normalization is correct: integral (1+r)dQ is
1+N/M, and the unnormalized source prefactor is lambda M. Bounded
truncations of 1+r justify the argument even before the source test's
integrability has been established. A selected source is then bounded
by the whole source because the test log(1+r) is nonnegative.

Exponential window averaging sees the moment of l/h under e^(-l/h),
not its maximum ell/h. The elementary bound

    log(1+(l/h)R0/R)
       <=log(1+R0/R)+log(1+l/h)

gives SKL8 with a finite constant independent of ell. The longer window
may therefore be used to suppress the initial face without importing a
spurious spatial-blur requirement S>=ell R. The separate state/window
proof is `direct_terminal_commuting_entropy_window.md`.

The source formula SKL2 is exact in its unit-old ASP scope. For the
WSA/TSE flags G=2-W and birth size W_pre/2, the true source is only
DOMINATED by (lambda_A/2) times the compact-mark translate of the old
G-weighted measure. Applying SKL to this upper envelope and then using
the same nonnegative test gives the companion window's source bound.
This domination does not assert equality of the actual sources.

Finally, SKL5 correctly distinguishes two limits. Vanishing phase blur
and recent age can reveal singularity of the true transverse phase
source by lower semicontinuity. That qualitative divergence is compatible
with the logarithmic upper bound in R. At fixed R, an age-proportional
spatial blur cannot be substituted for TSE's fixed-parameter exact-base
limit without an additional same-law estimate. No contradiction or
unrestricted occupation theorem has been inferred from those limits.
