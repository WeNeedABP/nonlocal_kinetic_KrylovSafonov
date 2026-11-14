# Independent audit of native product-source posterior spread

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.

Audited source: `notes/native_product_sources_have_posterior_spread_at_every_age.md`,
PSP v1, exact Git blob `f998306154b493f47ae87cacf99fb67493e367ec`.

Verdict: **PASS as the stated auxiliary extension of PLP.** No correction
to the saved source is required. This audit does not upgrade its
actual-velocity conclusion to physical position or reference velocity,
and does not infer a terminal-reaction or target closure.

## Independent reconstruction

1. For a genuine initial product source and an age a<=h, the ballistic
   likelihood is exactly eta(U)L(x+aU,U). Its derivative along any
   velocity line is bounded relatively by B+A/rho+A a/(h rho), hence
   C/rho. The density on a line therefore stays within a fixed factor
   of its value over a segment of length rho. Its pointwise value is
   at most C/rho times its whole line integral. Integrating a slab
   of width 2epsilon rho and then the transverse variables proves
   PSP7. This uses the literal source eta, with x and the immutable
   color retained; no source measure is replaced.

2. PLP11 supplies both a lower bound for the terminal likelihood
   mass conditional on U and a weighted terminal velocity-increment
   cutoff. On the complementary good event, a terminal slab pulls
   back to an enlarged slab for U. Integrating these two estimates
   against eta gives PSP9 with numerator and denominator weighted
   by the SAME ballistic likelihood. There is no unweighted
   denominator substitution. The estimate includes a=0.

3. At the fixed auxiliary scale rho=h^(1/sigma), GOP's exact natural
   channel has hazard <=C/h, with its annular canonical drift
   accounted for. For every cohort of age <=h, the killed-small
   factor is between e^(-C) and one. It changes relative posterior
   constants only by a structural factor. A no-event cohort older
   than u_*h may be split at t-u_*h and PLP12 applied to its last
   interval, retaining its earlier positive killed history.

4. PSP12 is the actual positive last-event expansion. Its no-event
   term is now covered at every age by the genuine initial product
   argument. Each other term is covered by PLP's genuine receiver
   argument. Since all estimates are relative to the respective
   cohort's own likelihood mass, they add. Cohorts older than h
   are covered by conditioning the full actual law at t-h.

5. The stated choice of u_* makes both
   epsilon^beta u_*^(-beta/sigma) and u_*^(1/(1+sigma)) equal to
   epsilon^[beta sigma/(sigma+beta(1+sigma))]. The remaining epsilon
   and u_* terms are smaller for 0<epsilon<=1. Thus the exponent
   and its uniformity in age, including zero, are correct.

6. The native original source r_0 transforms into eta=r_0 g/a_*.
   This density satisfies PSP3. The exact bounded Feynman--Kac
   conversion transfers the relative posterior estimate and keeps
   every previously established nonnegative native error linear.
   No Holder step is applied to a colored error budget.

7. The exact IRA likelihood and its component likelihoods satisfy
   PLP's derivative hypotheses at h=tau and at the displayed h_b.
   For tau<=1, h_b<=1, so the all-age product-source theorem applies
   even when h_b exceeds that cohort's physical age. The hidden
   reference-age conclusion PSP14 is just the positive integral of
   those relative component estimates, with their true posterior
   component weights. The sigma-finite prior creates no problem
   because the weighted IRA measure is finite. Gaussian convolution
   preserves the common relative derivative bounds.

## Scope and provenance

The audit uses the exact PLP v1 dependency
`e1fd82f6d88049969eaee1acc275396d9693b65e`, whose proof this auditor
wrote. The all-age product-source extension itself was independently
proposed and written by /root/repo_setup; the auditor requested a
separate source to preserve PLP's audit pin, then reconstructed the
saved PSP argument. Thus this is an independent check of the NEW
initial-source extension, with shared ownership of an explicit
dependency, rather than a claim of independent invention of PLP.

Finite second moments remain a separate condition. Future-selected
subpopulations and replacement of instantaneous source values by
descendant field values remain outside the result.
