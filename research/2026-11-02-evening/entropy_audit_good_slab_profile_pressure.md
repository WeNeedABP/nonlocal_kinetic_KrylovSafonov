# Independent audit of selected-law original-profile pressure

Date: 2026-11-03. Auditor: `/root/entropy_gate`.

Source: `copy_good_slab_original_profile_pressure.md`, frozen blob
`2fe470c66aa876e53a6ba8284c713754bc7ab4d4` (GSP1--5).
Result: **NO_GAP_FOUND** in the stated auxiliary scope.

I read the complete GSP source and the complete GSL/GSC proofs used
for its same-slab original square-error, stopping, post-source, drift
and new-law bracket inputs. I checked those interfaces rather than
assuming that the original profile remains a new-law martingale.

## Exact product and true posterrors

In the honest selected filtration there is exactly one distinguished
source per path. Removing its actual bounded-test velocity increment
leaves the original unselected row K-j_A before that event and the
complete original row afterward. Their drift and bracket bounds are
uniform in the forced hazard. The two paths therefore contribute
at most two bounded finite-variation increments to J-star.

For the product F(D) Z e-squared, the transport term is nonnegative
and equals g(D)W-squared e-squared before the genuine pair exit.
I expanded the jump product directly. The distinguished terms combine
as

    e_pre^2 Delta J-star + Delta J-star Delta(e^2)
                                          =Delta J-star e_post^2.

The square profile bracket multiplied by Z_pre remains separately,
so the source square/cubic terms have not been deleted or counted
twice. The residual cross bracket and residual cubic jump term are
exactly those displayed in GSP5. F(D) is continuous finite variation
and has no jump bracket.

## Every payment is in the actual selected law

The two product faces use GSC's stopping-square bound, including the
genuine post-exit velocity through bounded psi_R. The deterministic
residual drift uses the time-slice square bound. The profile drift
uses the separately paid integral of absolute e times absolute b.
The full profile bracket and bounded residual cubic term use GSC's
new-law quadratic energy.

For the residual cross bracket, pathwise Cauchy--Schwarz followed by
expectation gives the stated product of the weighted residual bracket
and the profile bracket. Compensation of the first factor is legal
because e_pre is predictable and the residual bracket rate is
uniformly bounded. Its time expectation is paid by the same stopping
bound, with left limits obtained by Fatou.

Each actual forced increment samples a bounded stopping postvalue.
For the other path's forced time, independence supplies either the
time-slice bound directly or the same optional argument after an
independent filtration enlargement. Original submartingality and the
source-clock density are unchanged by that enlargement. This also
pays the pair exit. Nonnegative restrictions may then be discarded
only in the upper estimates, as done in the source.

Localized stochastic terms have zero expectation. The nonnegative
transport integrand and uniform endpoint/finite-variation bounds
permit Fatou removal of the localizations without an unproved fourth
moment of the original error. Thus the pressure error constant is
uniform in h and does not contain the divergent terminal source hazard.

## Marked pressure and scope

The unweighted product gives the stated uniform total pressure mass.
Independent Gaussian observation of the genuinely surviving
one-particle laws reproduces the pair tube integrals exactly.
Fixed initial compact tags and bounded-velocity survival retain
compact latent positions. At each fixed profile and h, uniform
continuity then identifies the original U on every marked pressure
limit, with the explicit compensated-source error retained.

The pressure sees the ORIGINAL continuous profile, not a refitted
receiver profile. A paid original square budget is indispensable;
an L1 budget alone has not been substituted for it. The final
small-velocity-gap bound keeps its actual
`[1-delta^alpha]` denominator. No inverse-gap summability, positive
parallel born subcurrent, or receiving-log cancellation follows.
