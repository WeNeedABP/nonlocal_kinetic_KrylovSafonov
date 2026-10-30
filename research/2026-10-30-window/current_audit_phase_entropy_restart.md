# Independent audit of the phase-entropy shell restart

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `cutoff_phase_entropy_shell_restart.md`, frozen blob
`952aebfaeaccb95bb5fb5efd88642802fff93443`.
Verdict: **NO_GAP_FOUND**. I did not participate in the phase-truncation
proposal. I read PER and its complete analytic input SJO,
`cutoff_small_shell_joint_occupation_response.md`,
`ca310024bb28c5d9029029d5f69f7c8c61813722`.

## APR1. The actual conditional reference

The good event G={f(X_a,V_a)<=R} is measurable at the restart time.
Keeping the full past conditional on G is therefore legitimate. GQA's
inverse likelihood can be applied to the given future law with that
retained filtration. Its conditional expectation given F_a is one, so
it leaves all initial history unchanged and creates fresh scalar future
increments. This is the same scalar continuation used in PER1, without
requiring a phase Markov representation or uniqueness for the actual
rough equation.

The unnormalized initial phase law on G has density at most RQ. Free
kinetic transport has determinant one and scalar phase noise convolves
the transported density. Its unnormalized density remains at most RQ
at every subsequent time. The likelihood difference bracket integrated
under this unnormalized reference is at most
P(G)[exp(A)-1]. Both normalization factors are thus paid.

## APR2. The short-horizon analytic factor

I reconstructed SJO3's one-dimensional Fourier calculation. The
velocity-difference energy multiplier is

    |xi|^-1 int_0^(L delta^sigma)
          exp(-2c |xi|^sigma h^(1+sigma)) I_delta(h xi)dh.

The changes xi=delta^(-1-sigma)zeta and h=delta^sigma r pull out
delta^(1+sigma). The remaining factor is bounded by C|zeta| for small
zeta using the quadratic small-mark bound, and by C/|zeta| for large
zeta using the full stable bound. The zero frequency has zero velocity
difference, so the frequency cutoff/approximation step is legitimate.

Using the unnormalized density RQ and the bracket bound above in the
exact martingale-product identity yields

    ||m_G-m_(sc,G)||_2
       <= C sqrt(P(G) RQ) sqrt(exp(A)-1)
                                      delta^((1+sigma)/2).

The initial conditional term contributes zero because the likelihood
starts at one conditionally on F_a. Cauchy--Schwarz on J x K, followed
by division by H=delta^sigma, gives precisely the sqrt(delta) factor
in PER1.2. No pre-restart likelihood cost was inserted or omitted.

## APR3. Entropy truncation and scope

Under q the bad event has mass at most 1/R. Binary entropy contraction
gives P(G^c)<=[D+log 2]/log R. Both actual and scalar continuations have
that same bad initial mass, so its occupation discrepancy is at most
2LH P(G^c). Combining this with APR2 proves PER1.2 and the stated
choice R=delta^(-1/2). The ordinary-density version follows by exactly
the same initial phase truncation; no entropy is needed there.

The future still has a scalar row outside the small marks and bounded
total quadratic action inside them. These are not consequences of a
good incoming density. Conversely, time-averaged incoming phase entropy
does not identify a particular prescribed restart time. PER4 explicitly
retains these two interfaces, and makes no unsupported deduction for
the unrestricted sharp family.
