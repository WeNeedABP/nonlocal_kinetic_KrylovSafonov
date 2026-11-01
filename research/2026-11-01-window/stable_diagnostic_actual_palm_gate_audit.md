# Independent audit of the actual Palm-endpoint information gate

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_actual_palm_gate.md`, APG1--8.
Final inspected Git blob hash:
`0e8ec7da652f85a20263b92bde52a9eb795c7d5a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent mathematical
reconstruction of measure domination, entropy data processing, Poisson
Mecke normalization, and the initial-time comparison.

SCOPE_CHECKED_AND_NOT_CHECKED: The admitted RDG construction, conditional
on its complete non-A clock, with a deterministic rate-kappa A time
process. State-dependent endpoint dynamics may be arbitrary within
that construction. No proof of APG6 for unrestricted rows is asserted.
Take `kappa>0`; if kappa is zero all accepted-source measures vanish
and there is no Palm probability to normalize.

VERDICT: NO_GAP_FOUND in APG1--8 as a conditional reduction. The
additive initial-edge assertion in APG4 is valid using APG8 as
reconstructed below; it does not follow from the weighted acceptance
cap alone. The author has added this clarification to APG4.

## Measure and entropy reconstruction

Fix a non-A clock value omega in the full-measure set where the
conditional construction is valid. Set `P=Law(Y_t|omega)` and
`C=C_h(t)`. Since `E C=a_h(t)>0`, the probability obtained by weighting
the complete history by `C/a_h(t)` projects to APG2. Its endpoint
Radon--Nikodym derivative is the conditional expectation
`E[C|omega,Y_t]/a_h(t)`. This requires only ordinary conditional
expectations on the supplied standard measurable spaces, not a phase
density, a Gaussian decomposition, or a strong solution map.

The pointwise path bounds `G>=1` and
`Z_h(t)<=C_h(t)/(2h)` give exactly `mu>=P` and
`n<=a_h(t)Q/(2h)`. Let `p=1`, `q=dQ/dP`, `n=d n/dP`, and
`m=d mu/dP>=1`. These derivatives exist in this construction because
all four endpoint measures are weights of the same endpoint law.
More generally, any extra singular part of mu is irrelevant to n.
Then

    n log(n/m)<=n log_+n<=c q log_+(c q),
    integral q log_+q<=KL(Q||P)+1/e.

This proves APG5 with `c=a_h(t)/(2h)` and its stated normalization.
The negative part of the unnormalized entropy is bounded by
`mass(mu)/e`, as in the other notes. Thus the reduction is valid
directly at exact spatial observation even when the phase law is
singular.

Integrating APG5, the terms `c/e+c log_+c` are bounded independently
of h because `c<=kappa/2`. APG6 therefore bounds the accepted-source
labeled entropy. Conversely, divergence of that entropy forces
divergence of the integrated c-weighted Palm information. Neither
direction claims that a bounded entropy controls the signed current.

## Generic information ceiling reconstructed

The full-history probability with density `C/a` relative to the
original conditional law has entropy

    E[(C/a)log(C/a)]=(E[C log C])/a-log a.

Since `C<=N_A(t)`, its positive term is bounded by
`E[C log_+N_A(t)]`. Conditional on omega, only the A time process
is involved in this expectation. Poisson Mecke adds one point,
increments the total count from N to N+1, and yields exactly

    E[C log_+N]=kappa integral_0^t exp(-(t-r)/h)dr
                                     E log(1+N)
                    =a_h(t) E log(1+N).

Jensen gives `E log(1+N)<=log(1+kappa t)`. Projecting the weighted
history to Y_t decreases entropy, proving APG7--8. The conditional
endpoint dynamics do not enter this bound. There is no omitted h
or factor one-half: the one-half belongs to c_h only, not to Q.

For fixed h, the ceiling remains integrable after multiplication by
c_h. For `0<t<=h`,

    a_h(t)>=kappa(1-exp(-1))t,
    c_h(t)<=kappa t/(2h),

so its integral over `[0,h]` is O(h[1+log(1/h)]) for sufficiently
small h, with constants depending on fixed kappa,T. For `t>=h`,
the logarithmic ceiling is at most `log(C/h)` and `c_h<=kappa/2`.
Thus the generic full-time cost is O(1+log(1/h)); it is not the
uniform estimate APG6.

## Additive initial-edge implication: precise extra step

In the additive law, STE3--5 apply to the actual Palm translation
mixture itself and give

    E[c_h(t)KL(Q_(h,t)||P_t)]
                       <=C_R+C h^2 t^(-2-1/alpha).

This is valid before the accepted n-versus-m domination. It is
nonintegrable at zero if used alone. Also the accepted weighted
cap `h n<=m` does NOT hold for the unweighted Palm cohort
`C_h/(2h)` in general; one must not transfer that cap to Q.

Instead take `delta=h^beta`, `beta=alpha/(1+alpha)`, and apply APG8
on `[0,delta]`. The interval `[0,h]` costs
O(h[1+log(1/h)]) by the preceding calculation, and `[h,delta]`
costs O(delta log(1/h)). On `[delta,T]`, STE's estimate costs
`C_R T+C h^2 delta^(-1-1/alpha)=C_R T+O(h)`.
These bounds prove APG6 in the additive class and justify APG4,
using the actual Palm probability throughout. The needed ingredient
was already proved as APG8; no new hypothesis is required.

## Limits of the result

The real adaptation issue is unchanged: a forced A event can alter
every subsequent state-dependent endpoint law, so the actual Palm
probability need not be a translation mixture of P. The proof above
only identifies its information as a sufficient gate and supplies a
generic logarithmic upper bound. Its uniform bound after endpoint
observation remains unproved for the unrestricted target rows.

