# Independent audit of SCW35

Date: 22 November 2026. Auditor: `/root/original_communication`.
Source: `challenge_saturated_power_cap_paired_scalar_and_headroom_window.md`,
exact **7088fe67d26e4d509651a761cc66de3a164ddeca**.
Verdict: **NO_GAP_FOUND in the exact constrained-scalar scope**.

I read the complete source and its FPC35 parent. I authored FPC's
full product-current interface, but did not originate the challenge
agent's constrained saturation calculation audited here.

The true receiver cap is 0<=r<=1/u. Differentiating the convex scalar
in S2 yields min(1/u,s^(-1/(k-1))), hence the two branches S3 with
matching derivative. In the logarithmic variable, the derivative is
bounded by exp(ell) on both branches, including their junction.

The reciprocal-pair formulas S5 follow by locating exp(-z) relative
to exp(-(k-1)ell). At ell=0 they reduce to S6. Its derivative is
positive for k>2; for k>=4 and z<=1 it is at least
(2/3)exp(-1)z. This proves the stated lower quadratic bound after
integration; the upper bound and finite large-z limit are exact.

I checked every range in S8. On z<=h the exact cosh formula is at
least -z^2/2 in the stated k,h range. On z>=h, convexity of exp gives
S10 because k(exp(ell)-1)<=2h. The thresholds 48h and 1 then give
the claimed half-reserve with the -2z^2 window correction. The
small-z ratio test S12 is exact and excludes a pointwise vanishing
relative coefficient on the window.

For a positive Gaussian backprojection, log-semiconvexity gives the
paired logarithmic lower bound -b_w. Raising a negative average log
to zero costs at most exp(ell)b_w by the exact logarithmic Lipschitz
bound. This proves S14--15 with the correct sign and factor. The
original q u^k phi/2 prefactor and the complementary source region
are retained. Its near-saturation leverage term uses the true Euler
mass identity int u_i^k phi_i dmu=pE, without altering the source law.

The same-observer headroom estimate S16 follows from b_i<=a_i^obs,
then Holder with exponents 1-2p,p,p. Its mass factors add to one.
The note correctly does not integrate an epsilon^p/(T-t) error at
the fine face, nor identify the bounded-in-z saturated scalar with
the entire Gaussian Fisher. The local-jet comparison remains an
auxiliary estimate, not a native counterexample or a target proof.

No repair requested.
