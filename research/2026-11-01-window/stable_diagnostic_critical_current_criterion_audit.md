# Audit of the future-clock critical current criterion

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Result: **NO_GAP_FOUND** in the conditional criterion, with the BV
initial-trace justification supplied explicitly below. Source:
`root_future_clock_critical_current_criterion.md`, inspected blob
`1d19ed5a857d8e66aa984a38faded14341844d5d`.
The signed-current premise FCC2 is not proved by this audit.

## FCA1. Same family and the critical distributional identity

Use the one original reduced law and the SAME A labels/source at
every lag. All selected q cutoffs may be restrictions of one master
fresh B channel, so changing the cutoff reveals different labels
without changing the original physical populations. The good-lag
selection fixes the cutoff first and then chooses the lag in its
comparable dyadic strip, as in FWC/PBC.

The audited chronological identity has signed Radon error of total
variation at most C_T/h. It is sufficient to use that measure form;
an unproved zero-blur limit of the current or an error density is
unnecessary. At each positive spatial blur, the physical current
is integrable. Together with the finite entropy cap, the identity
therefore gives a BV entropy representative on the time interval.

## FCA2. The initial RIGHT TRACE is uniformly small

The initial population is zero, so its physical recent mass obeys
N_h(s)<=C s/h for small s. At a fixed lag, decompose the terminal
Doob numerator into eta times the current recent population plus
the future remainder, with 0<=remainder<=K_ell rho and
K_ell<=C min(ell/h,1). The old measure dominates rho.

Convexity in the numerator gives, after the SAME observation,

    H(m,eta n+remainder)
       <=(1/2)H(m,2eta n)+(1/2)H(m,2 remainder)
       <=C N_h(s)log(1+2/h)+C M psi(C K_ell).       (FCA1)

The future-only clock is independent of the physical past, so its
averaging preserves the first mass bound. The second bound is
pointwise in the clock and uniform in all observation widths.
Consequently the actual BV right trace satisfies

    F_(h,ell,epsilon)(0+)
                          <=C M psi(C K_ell).      (FCA2)

It tends to zero as ell->0 with h fixed, uniformly in epsilon.
This proves the needed trace fact even without first identifying
the value of a chosen conditional version exactly at time zero.
The final BV left trace at T0 is nonnegative because the entropy
is nonnegative almost everywhere. The estimates used in PBC/TSO
are integrable up to time zero under the stated initial moment
restriction, so exhaustion of interior intervals is legitimate.

## FCA3. Integration and simultaneous entropy limits

Integrate the distributional identity on (0,T0) using these BV
traces. Dropping the nonnegative final trace gives precisely

    (1/h) integral_0^T0 F
       <=integral_0^T0 P+F(0+)+C_T/h.

For each fixed h, the Gaussian spatial base and future Gram both
vanish along the proposed sequence. The physical pair after the
fixed rational velocity observation is unchanged. Common-observation
data processing and measure-level entropy lower semicontinuity
therefore give its entropy limit along ANY such simultaneous
approximate-identity sequence. The terminal-Doob prior perturbation
vanishes uniformly at fixed h by FCL. The cap supplies the required
time-integrable domination.

Multiplication by h and FCC2 now give
`integral_0^T0 D_h<=C+C_T`, uniformly in small h. The initial trace
term vanishes in the inner limit. D_h here is the regularized psi
entropy; its divergence is equivalent, up to the established bounded
mass corrections, to the saved logarithmic recent-base divergence.
The source restriction and its time strip must be the actual one
from that reduction, exactly as FCC specifies.

No signed-current convergence was used: only the upper bound along
the chosen sequence and convergence of the entropy values. The
criterion is therefore correctly weaker than a bound for an
identified zero-blur current. Fixed-blur estimates with constants
diverging as blur vanishes do not prove its premise.
