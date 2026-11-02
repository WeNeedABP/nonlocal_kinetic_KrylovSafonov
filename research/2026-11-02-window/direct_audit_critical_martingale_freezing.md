# Audit of the adapted martingale freezing of critical partner traces

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Source: `rank_critical_source_martingale_freezing.md`, frozen blob
`22680d74d5fb9f14193c914ad3c6ed27e38efd56`.
Verdict: **NO_GAP_FOUND** in CMF1--6 in the stated continuous-BV
partner-clock scope. The all-row geometric maximum ratio is distinct
from that additional BV premise.

## Geometric maximum ratio

At one admitted source, the Frechet remainder in the inverse chart is
uniform over every subsequent point up to age h, because all those
points converge to the same source point. Thus both endpoint remainders
in the difference Y_h-Y_s are bounded by

    o(1)(h+|d_h|+|d_s|).

Right continuity of the post-source velocity gives the uniform secant
slope (1,v_++o(1)) for every 0<=s<h. Firm nonexpansiveness between
these TWO later points gives a nonnegative dot product. Its rank
coefficient is (-u_0,1) dot (1,v_+)=w, with the correct sign.
The remaining time term is O(h). After the previously paid source
geometry fixes sign(d_s)=sign(w), one obtains

    (|w|-o(1))|d_s|
        <=(|w|+o(1))|d_h|+O(h).

The annular mark is separated from zero, and |d_h|/h tends to infinity.
Taking the supremum and including s=h proves CMF1. This calculation
does not estimate total variation and correctly says nothing about
small oscillations with a large cumulative variation.

## The running maximum is an admissible denominator

For a continuous adapted BV process A starting at zero, its running
maximum M is continuous, adapted and nondecreasing. Therefore A/M,
with zero value at M=0, is bounded and predictable. The bracket bound
of the ACTUAL future martingale gives conditional Doob control
E[sup |Z|^2|F_tau]<=C h for Z=integral (A/M)dV.

The identity M dZ=A dV remains valid at M=0 because A=0 there.
The BV integration-by-parts formula consequently gives

    integral A dV=M Z-integral Z dM,
    |integral A dV|<=2 M sup|Z|.

Since A is continuous, its covariation with the cadlag martingale V
vanishes. The second integration-by-parts formula therefore yields
CMF9--10 without a hidden jump correction. One may localize A before
applying the formulas; the final normalized bound is independent of
its unnormalized size. Crucially, the future endpoint Delta_h is never
used as a stochastic integrand or as a conditioning event.

## Application and exact scope

The compact entropy clock's source Taylor expansion and CMF1 make
sup |A_eta|/Delta_h bounded in source probability. Multiplying this by
the normalized error from CMF10 proves CMF14, including eta(u_0)=0.
The identities for eta=phi and eta=v phi then replace the frozen first
velocity v_+ by V_r at a cost tending to zero. Their coefficient becomes
sign(V_r-V'_r)(V_r-V'_r)=|V_r-V'_r|, so the limiting partner measure is
positive. The separate total-mass identity for eta=1,v is needed for
removing the compact velocity cutoff and is retained in CMF5.

The conditional martingale estimate can be summed over finitely many
expected actual annular births because their rates are bounded and the
bound holds after conditioning on each genuine post-source history.
No independent continuation or future-conditioned martingale law is
introduced. The conclusion is convergence in source probability,
not an unsupported L1 statement for the random normalized quotients.

This audit pays the martingale replacement of finite first jump
variation at every stable order. It does not create the continuous-BV
partner clocks for unrestricted rows, an ordinary receiving trace,
or normality of a source-history restriction of the threshold current.
