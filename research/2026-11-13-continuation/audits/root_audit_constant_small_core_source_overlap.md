# Root audit of actual source overlap with a constant small-mark core

Date: 2026-11-13 UTC. Auditor: /root; author: /root/native_communication.

CANDIDATE_VERSION: CSO v1, Git blob 6d653297601126b74f5c3eb93ad2d7b98fe6ef7c,
notes/constant_small_core_actual_source_overlap.md.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: A separate executing agent read the
complete candidate and reconstructed its minorization, source/count
identity and scalar-array estimate against the actual GSR/SOT sources.
VERDICT: NO_GAP_FOUND in the stated auxiliary scope.
This is written review, not formal verification.

## Exact scope and source checks

CSO1--8 concern a globally stable-comparable even row with one fixed
constant core and the explicitly specified full actual continuation.
CSO9--18 additionally assume the scalar Cauchy SOT/RFA initial array,
its fixed profiles, compact initial velocities and the specified
native counted-fidelity upper bound when drawing the conditional
necessity. Those extra premises are not supplied by the target alone.

The complete CSO source, GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
and the relevant exact SOT formulas in 4233cfef2560b0f52c927dea7247ef1f55dede41
were inspected. In particular GSR2/10 give the whole-prefix likelihood;
GSR14 and SOT11 justify the first velocity moment; SOT14--17 identify
the actual birth/count measures. The current MBA construction is a
motivation, not an assumption silently used in CSO's proof.

## 1. Full-law minorization, not removal of a tail

The original law is explicitly decomposed into the constant truncated
stable core and dominating proposals for every mark at least epsilon.
The proposal rate is C L epsilon^(-sigma). On the event of no such
proposal, the original endpoint is exactly the displayed additive
truncated-stable flight. The event is independent of the core noise
and of the fresh product birth velocity.

After the natural transform and its r_* product birth, the whole-prefix
density relative to the original r birth is

    kappa(V_(s+u))/a_* times exp(-integral Vcal).

Bounding the potential factor below gives CSO6. The endpoint kappa
factor remains inside the common convolution kernel. It is not
replaced by a nonexistent global positive lower bound for kappa.
No tail is deleted from the actual generator: only an event of the
full process is used for a lower bound.

Later marked resets are already part of the complete transformed
phase continuation. The count labels can be realized separately
from the above-epsilon proposal representation; CSO6 is a phase-law
identity after a given birth. Consequently no additional e^(-a_*u)
survival factor is justified or required.

The statement's extension to retained prebirth records is valid
because the constant core, proposal domination and potential bound
are uniform over that record. The new additive noise and dominating
proposal clock are explicitly fresh after birth.

## 2. Kernel mass and derivative

Integrating the fresh velocity r against u v+J produces the density
in CSO4 without any joint density for (S_u,J_u). Its mass is

    (1/a_*) E integral r(v)kappa(v+S_u)dv.

The truncated core has E|S_u|^2<=C H epsilon^(2-sigma)<=C H.
A fixed-probability event |S_u|<=R_H and a compact v-ball give
the uniform positive mass. Bounded kappa gives the upper mass.

Differentiating the smooth r and kappa factors and changing variables
y=u v+J gives

    ||grad k||_1
       <=[||kappa||_infinity ||grad r||_1
          +||grad kappa||_infinity ||r||_1]/(a_*u).

The two factors are correlated through S_u,J_u, but the pointwise
bounds and integration in v make independence unnecessary.
All constants are uniform in epsilon and the stated age range.

## 3. Actual source and counted receiving loss

The natural transformed reset has rate a_* and genuine receiver r_*.
Conditioning on its actual prebirth record, then applying the uniform
minorant, gives CSO7 with the actual incoming spatial marginal.
This is the same continuation named in the Campbell measures.

At a common terminal spatial point, the color errors are theta and
1-theta. Their sum is one on the common part. Integration over source
time and age gives CSO8. Every selected birth is counted by N_t at its
later observation time; restricting windows or an active population
only removes nonnegative terms. The formula keeps the physical time
s+u and does not substitute time-erased spatial overlap.

The full-law minorization itself does not pay a stopped native-field
decoder. CSO explicitly requires the correct counted-fidelity estimate
and true-exit treatment when it invokes an upper native bound.

## 4. Scalar striped array and the two age factors

For compact initial velocities, the per-state natural likelihood has
denominator kappa(V_0) bounded below. Since sup_v |v|kappa(v)<infinity,
the conditional first-moment bound is uniform. Integrating over the
active mass omega gives E[1_act|X_s-X_0|]<=C_H omega s.

Convolution by the SAME common kernel thus changes the actual initial
spatial marginal by at most C_H omega s/u. This is a smoothed comparison,
not total-variation continuity of the original spatial law.

The mean-zero stripe mask has a primitive of size O(tau^2).
One integration by parts costs either ||E_tau'||_1<=C omega/tau
or ||grad k||_1<=C/u. Together with the given initial marginal error,
the complete cost is C omega(tau+tau^2/u), as claimed.

On s in [0,eta_0 u0], u in [u0,2u0], these errors are a small fraction
of the common mass when the explicitly stated conditions hold.
The minorant factor is at least exp(-C_H u0/epsilon) in the scalar
Cauchy specialization. The source window and the age window each
have length proportional to u0; hence the integrated lower bound
has u0^2, not u0 or a constant.

Choosing u0=c_*epsilon therefore gives c omega epsilon^2, subject
to tau^2=o(epsilon). The native contradiction additionally needs
alpha=o(omega epsilon^2) and the stated classical-error order.
CSO correctly declares both requirements unproved for MBA's tiny
individual core.

## Conclusion and remaining gap

The generic constant-core minorant is valid in all stated dimensions
and stable orders. The optimized striped-array consequence is only
asserted in d=sigma=1. A higher-dimensional array theorem is expressly
not inferred from dimensional scaling alone.

CSO proves an actual same-law receiving lower bound with explicit
cutoff dependence. It does not provide a lower bound for the permissible
core size, a cutoff-independent overlap, a native realization of the
frozen striped example, or a counterexample to the target. The resulting
polynomial cutoff cost is useful, but its comparison with the native
error remains an exact open obligation.

The executor was unavailable during this written audit. The sources
were read and this artifact was saved through the working GitHub
connector. No numerical experiment or local file write is claimed.
