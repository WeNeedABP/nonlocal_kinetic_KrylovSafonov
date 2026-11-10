# Scoped audit: copied source payment and the correlated ballistic fine face

Date: 2026-11-10 UTC. Reviewer: /root.

CANDIDATE_VERSIONS:
- SCF, notes/seeded_source_copied_refit_slow_age_and_remaining_transport.md,
  Git blob f7a6b462c9564c8b0380d8ed564c6c55aae382d7.
- CBF, notes/correlated_ballistic_log_trace_and_polynomial_fine_floor.md,
  Git blob 938529b7a5bb5f0cd8a5a514b8c591de0e652fa2.

VERDICT: **NO_GAP_FOUND in the explicit auxiliary scopes of both notes.**
The full common transport/coefficient current remains unpaid.
This is written independent reconstruction, not formal verification.

## SCF: same-path count weight and copied source

The complete source was read. Its spatial-only observation is essential:
the projected genuine reset source is m before applying K_r. This identity
would change for an observation involving velocity. The fixed observed
time/birth coordinates are retained throughout.

SRC gives E L_h^2=1+(1-exp(-2t/h))/(2ah) and componentwise
n_i>=exp(-t/h)m_i. On the SAME path space add the independent spatial
copy and use the base copied posterior u as comparison decoder.
Its squared loss W is between zero and one. Hence E W^2<=E W,
and Cauchy--Schwarz on probability times observation time yields

    integral r(K_r n) <= C h^(-1/2) z^(-1/2).

No independence of the count from the state, tag or decoder is needed.
Applying the positive copy kernel to the componentwise lower bound gives
q_i>=exp(-t/h)p_i. Therefore the loss of the q-posterior U under p
is at most exp(t/h)r(q). Its exact least-squares decomposition is

    Err_p(U)=r(p)+integral p|u-U|^2.

The Brier directional derivative along the actual source (p-q)/h
is [Err_p(U)-r(q)]/h. This proves both the absolute copied source
bound and the refit/h bound in SCF8, with the stated exponential
seed factor. The negative loss term has not been discarded before
forming the exact identity.

For r=alpha^beta, z=beta log(1/alpha), h=c/log z and c>2T,
the error is C(log z)^(3/2)z^(T/c-1/2), which vanishes.
The DLF condition alpha z<=1+sigma is satisfied. The alternative
ultrafine diagonal has exponent kappa/2-T/c>0 as required.
The source age is fixed within each experiment; no omitted time
derivative of a varying age is present.

## SCF: the paid and unpaid spatial transport terms

For a Student spatial kernel of exponent greater than d+1,
the first moment is finite and |grad k_r|<=C k_r/r.
The separated-level proof therefore still gives C/z copied risk
by the elementary first-moment tail bound.

The weighted second velocity moment is at most C h^(-1/2):
apply Cauchy--Schwarz to L_h and |V|^2 using the unweighted fourth
moment. The ordinary n_h spatial risk is C h^(-1/2)sqrt(alpha).
The actual colored flux measure is bounded by the geometric mean
of this risk and the weighted second moment, giving
C h^(-1/2)alpha^(1/4). This is a measure estimate and does not
differentiate the ordinary spatial posterior.

Differentiating the homogeneous Brier function against
partial_t q_i+div(K_rG_i)=source gives exactly

    2 integral [U(K_rG)-K_rG_1] dot grad U.

Its decomposition in SCF14 is algebraically exact. The relative
kernel score bounds |grad U| by C/r. Thus the color-flux portion
is at most C r^(-1)h^(-1/2)alpha^(1/4), which vanishes on the
polynomial diagonal for beta<1/4. The first portion SCF16 is
correctly retained. Its copied posterior mismatch is not bounded
by the small ordinary risk. SCF does not claim control through all
copy scales or a positive coarse face for this source family.

## CBF: the observation and level-set calculation

The complete source was read. At fixed L,tau the observation reveals
s and O; integration over L reveals L as well. Thus the classifier
knows the actual time s+L-tau. This matters for a time-dependent
spatial field and is explicitly supplied.

For epsilon=alpha gamma z/[16(1+sigma)], the normalized Holder
modulus separates the two near-bit level sets by at least
exp[-(1+sigma)C1-gamma z/4]. The shift from L to c=L-tau keeps the
integration interval inside the original age interval, so integrated
bad-level mass is at most C alpha/epsilon=C/z.
Markov's inequality on the ACTUAL joint displacement gives the
remaining bound C exp(-3 beta gamma z/4).
It does not require independence of that displacement from the tag,
velocity or position. Empty level sets are paid by the bad-level term.
The classifier error bounds homogeneous Bayes risk without dividing
by any possibly small fiber mass.

For the stable ballistic noise, the Levy scale is
tau^(1+1/sigma); every beta<sigma moment has the stated power.
For the tempered noise, small marks have first moment at most
C tau^(3/2) by their quadratic budget; large marks have first
moment at most C tau^2. The large-mark integral is finite because
d+2sigma>1. No nonexistent full second moment in the low-order
one-dimensional regime is used. The correlated term tau V is
paid by the corresponding actual velocity moment.

At tau_alpha=alpha^kappa, the range alpha log(1/alpha)->0 is legal
and the fine risk is O(1/log(1/alpha)). Integrating a separately
proved error alpha^eta tau^(-1-N) gives exactly the powers in
CBF10. For N=0 the extra logarithm still tends to zero.
A critical R/tau current or its polynomial Gronwall amplification
is not paid by this observation calculation.

## Limit order and remaining scope

Both notes expressly require the exact linear spatial fidelity and
normalized modulus on their specified law. They do not assign a
uniform derivative bound to a fixed classical approximation.
Approximation and true-exit errors are removed at fixed alpha and
positive observation floor first. CBF correctly retains a residual
fidelity error as delta/(alpha z) until that step.

SCF concerns a spatial-only source equation. CBF concerns a different,
possibly ballistic observation. Neither note inserts its current
formula into the other without rederiving the observed source.
They supply compatible individual interfaces, not a completed
spatial communication proof. No target Holder estimate or
counterexample follows from these audited statements alone.

