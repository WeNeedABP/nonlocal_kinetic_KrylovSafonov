# The exact age/noise information certificate and its optimal weighting

Date: 2026-10-30. Proposal and optimization: /root and
/root/scalar_defect. Written and reconstructed by /root/scalar_defect.
Status: proved conditional comparison and certificate obstruction;
independent audit requested. No actual-law counterexample is claimed.

Inputs read in full: NPE, scalar_noisy_position_relative_entropy.md,
0629e97dc8f3dc0944b6c9b93819b0eb84f92ed8; RSE,
scalar_recent_source_entropy_concentration.md,
27cfa85826d82e1dcf1447a959f7dddaac580156; the exact recent-cohort
domination in RCD, scalar_recent_cohort_covariance_trace_budget.md,
883317ab28d93ef52cc9f03d30dc763028048fb6. The independent-noise and
same-birth-reference conventions of NPE are retained throughout.

## RAI1. One tagged population and its actual recent cohorts

Let beta be a finite tagged actual phase occupation of mass B>0,
and let the retained actual tagged Gaussian birth source have mass L>0.
Write C_delta for its normalized-age actual cohort, of mass L, so

    delta C_delta<=beta.

The inequality is for the full tagged phase measures. Let R(epsilon)
be the Bayes risk for the probability beta/B when the observation is
(physical time, X+epsilon G), with independent standard Gaussian G.
Let C_delta^0 be the free scalar cohort from the SAME tagged birth
source, with the same independent uniform age in (0,delta).

Applying the same Gaussian observation kernel preserves domination.
Any classifier with risk arbitrarily close to R(epsilon) therefore
has risk under C_delta/L at most B R(epsilon)/(L delta). NPE and
Pinsker compare that noisy cohort to C_delta^0/L with error at most
C delta^((1+sigma)/2)epsilon^(-sigma/2). Hence

    Risk(C_delta^0/L after noise epsilon)
       <= (B/L)R(epsilon)/delta
                   +C delta^(p/2)epsilon^(-sigma/2),
    p=1+sigma.                                         (RAI1.1)

Physical time and the initial birth tag are retained in both compared
laws. There is no change from beta's denominator to an unspecified
source prior. The scalar cohort's own risk may depend on delta; this
inequality alone supplies no positive lower bound for it.

## RAI2. Exact optimization of the available certificate

For positive R,epsilon and fixed positive constants c1,c2 consider

    F(delta)=c1 R/delta+c2 delta^(p/2)epsilon^(-sigma/2).

Its unconstrained minimum over delta>0 is attained at

    delta_*=[2c1/(p c2)]^(2/(p+2))
                          R^(2/(p+2))epsilon^(sigma/(p+2)),

and equals, up to constants depending only on p,c1,c2,

    inf_delta F(delta)
                    =C [R^p/epsilon^sigma]^(1/(p+2)). (RAI2.1)

Thus this explicit two-term certificate can tend to zero only if

    R(epsilon)=o(epsilon^(sigma/p)).                    (RAI2.2)

Conversely, under (RAI2.2), the displayed delta_* tends to zero and
lies inside every fixed positive allowable birth horizon for small
epsilon, and both terms tend to zero. When R=0, the infimum is zero
by taking delta->0; the same convention is consistent with (RAI2.1).
The necessity concerns this upper certificate, not a lower bound for
the true scalar-cohort risk.

Even granting the Dini budget

    integral_0^(epsilon0) R(epsilon) d epsilon/epsilon<infinity,

one cannot infer (RAI2.2). The numerical function
R(epsilon)=[1+log(1/epsilon)]^-2 has finite such integral near zero
and exceeds every positive power of epsilon asymptotically. This is
an elementary rate counterdiagnostic, not a claim that this exact
function is the risk of the intended actual law. If a Dini budget is
known only for another source prior, that additional prior transfer
must also be paid before (RAI1.1) can be used.

## RAI3. Normalized age weighting cannot improve this certificate

One might replace uniform ages by a nonnegative deterministic density
w(h) on an admitted age interval (0,H), with integral w(h)dh=1. Let
M=||w||_infinity<infinity, and form the corresponding actual and scalar
cohorts C_w,C_w^0, each of mass L. Their actual domination is

    C_w<=M beta.

NPE conditional on birth and age, followed by the entropy chain rule,
gives the comparison cost

    KL(noisy C_w/L || noisy C_w^0/L)
                     <=C epsilon^-sigma integral h^p w(h)dh.

Consequently the paid risk certificate is

    (B/L) M R(epsilon)
            +C epsilon^(-sigma/2)
                             [integral h^p w(h)dh]^(1/2). (RAI3.1)

Among all probability age densities bounded by M on the positive
half-line, the minimum of the p-th moment is attained by the density
M 1_(0,1/M). A direct proof uses the layer-cake tail formula:

    integral h^p w(h)dh
       =integral_0^infinity p t^(p-1) P_w(h>t)dt
       >=integral_0^(1/M) p t^(p-1)(1-Mt)dt
       =1/[(p+1)M^p].                                  (RAI3.2)

The restriction to (0,H) does not improve this lower bound; its
normalization already forces M>=1/H. Substituting (RAI3.2) into the
NUMERICAL certificate (RAI3.1), and writing delta=1/M, returns the
same optimization as (RAI2.1), up to fixed constants. Uniform recent
ages achieve this moment/cap tradeoff. Redistributing a normalized
age mass therefore cannot improve the exponent in this argument.

This lower bound is again about the size of the available upper
certificate, not the actual risk. If w is unbounded, the domination
step used here has infinite M and supplies no finite estimate.
Weights depending on the future continuation are not covered: NPE
cannot be conditioned on such weights as if they were initial data.

## RAI4. Retained mass and the unresolved interface

Leaving the cohort unnormalized multiplies both its mass and the
comparison error by L, or by a chosen additional total age mass.
It does not improve the relative error needed to communicate a fixed
fraction of that cohort. Discarding its vanishing mass would remove
the very positive source that the argument is meant to use.

Thus neither a separate Dini risk bound nor deterministic age weighting
eliminates the 1/delta domination cost by itself. A stronger SAME-POPULATION
information estimate, or a source/transport identity that replaces this
cap by uniform integrability, remains necessary for this particular
NPE comparison route. No incompatibility of the actual dynamics is
inferred merely from the failure of the displayed certificate.
