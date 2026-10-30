# Independent audit of the recent-age information certificate

Date: 2026-10-30. Auditor: `/root/fixed_cutoff`.
Frozen source: `scalar_recent_age_information_scale_criterion.md`,
`ba014eaca171d25c7c966f021132501c2f0f05a8`.
Verdict: **NO_GAP_FOUND in the stated conditional comparison and
certificate obstruction.** No unrestricted communication conclusion
or actual-law counterexample is supplied by this audit.

The full RAI, NPE and RSE sources were read, and RCD1--4 were reread at
the exact cohort interface. Their verified blobs are respectively
`0629e97dc8f3dc0944b6c9b93819b0eb84f92ed8`,
`27cfa85826d82e1dcf1447a959f7dddaac580156`, and
`883317ab28d93ef52cc9f03d30dc763028048fb6`.
RUD's fixed-denominator blurred-entropy counterdiagnostic was also read;
RAI does not attempt the inference that RUD disproves.

## RAIA1. Risk and actual cohort domination

The inequality delta C_delta<=beta is retained on the FULL tagged phase
measure. Applying the common independent Gaussian observation kernel
therefore preserves that inequality for the observed tagged measures.
For any classifier, its zero-one error is a nonnegative bounded test;
after normalization, its C_delta/L error is at most B/(L delta) times
its beta/B error. Taking near-minimizers of the latter proves the first
term of RAI1.1 without assuming balanced birth tags or a common density.

NPE is applied conditionally on the same birth data and independent age,
retaining the tag and physical observation time. The scalar denominator
is exactly the scalar continuation of that source. Pinsker followed by
the elementary Lipschitz property of minimum classification error gives
the second term C delta^((1+sigma)/2)epsilon^(-sigma/2). No relative-entropy
triangle, source-prior substitution, or removal of the Gaussian is used.

The birth continuations here retain NPE's actual stable characteristics.
In particular CVR's underlying actual cohort kernels qualify; RCD's
optional additional finite-reset spine is not silently imported into
NPE without its own reset comparison debit. This is the stated source
scope, not an additional regularity premise.

## RAIA2. Optimization and its logical direction

For p=1+sigma, differentiating
c1 R/delta+c2 delta^(p/2)epsilon^(-sigma/2) gives exactly

    delta_*=[2c1/(p c2)]^(2/(p+2))
                    R^(2/(p+2))epsilon^(sigma/(p+2)).

Substitution yields a constant multiple of
(R^p/epsilon^sigma)^(1/(p+2)). Therefore this numerical upper certificate
tends to zero precisely under R=o(epsilon^(sigma/p)), with the zero-risk
case interpreted by an infimum as delta tends to zero. Under that
condition delta_* tends to zero and eventually satisfies any fixed
positive remaining birth horizon. A restricted allowable age interval
cannot lower the unconstrained minimum.

The Dini example [1+log(1/epsilon)]^(-2) has finite integral against
d epsilon/epsilon near zero and violates every positive-power decay
requirement. It is also monotone in the correct noise direction near
zero, so no basic monotonicity of Bayes risk repairs this rate inference.
The source correctly labels it a numerical certificate countertest,
not a realized stable-process risk law.

## RAIA3. All normalized bounded age weights

If w is a deterministic probability density bounded by M, the actual
cohort is dominated by M beta and NPE's conditional entropy integrates
to C epsilon^(-sigma) integral h^p w(h)dh. This proves exactly RAI3.1.

The tail bound P_w(h>t)>=1-Mt for 0<t<1/M gives

    integral h^p w(h)dh>=1/[(p+1)M^p].

The uniform density M on (0,1/M) attains equality. Normalization on an
admitted interval (0,H) forces M>=1/H, so this optimizer is admissible
whenever that cap is feasible. Substituting delta=1/M reproduces the
same two-term numerical minimization, with only a fixed constant change.
The source does not turn this lower bound for an AVAILABLE UPPER
certificate into a lower bound for the true risk.

Unbounded caps and future-dependent age weights are explicitly excluded
from this comparison. The total source mass L remains in the normalization
throughout. Making the unnormalized cohort vanish cannot communicate a
fixed fraction of that same cohort.

## RAIA4. Exact remaining obligation

The proof leaves both genuinely needed ingredients visible: a sufficiently
strong information rate for the SAME tagged population, and a positive
overlap/risk conclusion for the chosen scalar-born comparison if that
is to be used for communication. Dini finiteness alone supplies neither
the power rate nor a uniform lower risk for changing cohorts. A new
source/transport identity or unblurred recent-base uniform-integrability
estimate remains necessary. The frozen RAI source does not claim it.
