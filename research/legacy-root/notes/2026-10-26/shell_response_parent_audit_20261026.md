# Parent reconstruction of full-class spatial Fourier decay

Reviewer: `/root`. Date: 2026-10-26.
Complete source read: `shell_response_20261026.md`, frozen
`83949794a42407a05b5837b323d3658507410629`. The complete FDC source,
frozen `4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de`, was read before
this review, and its VS projected-slab input was checked in the source
reconciliation. SR8 uses only FDC1, valid for every 0<sigma<2; it does
not import FDC2's additional positive-dispersion premise.

Verdict: **NO_GAP_FOUND in the stated actual-law auxiliary scope.**
No spatial uniform-integrability or full-target conclusion follows.

## Exact identity and admissibility

Fourier transformation of partial_t q+v partial_x q gives
partial_t qhat-k partial_eta qhat, so the backward characteristic from
eta=0 reaches +k(t-s), as written. The additive damping is
exp[-kappa |k|^sigma (t-s)^(1+sigma)/(1+sigma)]. Its integral in age is
C |k|^(-sigma/(1+sigma)).

For the actual stopped process the same formula follows by applying the
bounded backward additive test to t wedge zeta. Retaining the triggering
exit state produces exactly the negative exit term in SR8.5. Its positive
exit-time measure has total mass at most one, so its integrated absolute
cost has the same damping bound as the initial term. No exit velocity
moment is needed. Velocity localization is legitimate: transport cancels
before expectation, while the even collision contribution is bounded by
C |k(t-s)|^sigma. Pure-jump zero-drift hypotheses are explicitly needed.

The adjoint shell coefficient multiplies the ORIGINAL measure before
translation. Increment evenness pairs w and -w at that source and gives
cos(eta e.w)-1. It does not supply pair symmetry and no pair-symmetry
identity is used. The d-dimensional shell mass is C r^-sigma, independent
of the chosen unit projection direction up to structural constants.

## Pair energy and frequency integration

Two independent stopped copies projected onto e have scalar difference
kernel comparable to |u|^(-1-sigma) until their first exit. The surviving
product marginal is exactly this independent-copy event. The VS slab
bound and the layer-cake integral give integrated inverse-pair energy
for beta below its positive exponent and below min(1,sigma), uniformly
in e. This remains valid if coefficients depend predictably on each
copy's own history.

For a complex measure nu dominated by B mu, pointwise Fourier domination
would be false. SR8 instead uses the NONNEGATIVE inverse kernel of a
triangular frequency weight. Its bound
R sinc^2(Rz)<=C R^(1-beta)|z|^-beta is valid off zero; finite energy
removes atoms on the diagonal. The frequency-band inequality follows
after taking total variations against this positive kernel. Dyadic bands
and Cauchy--Schwarz then give

    integral exp[-c(|eta|/R)^(1+sigma)] |eta|^j |nuhat(eta)|deta
       <=C B R^(j+1-beta/2) I_beta(mu)^(1/2),  j=0,2.

This estimate is uniform in the complex source multiplier, including its
time, radial and spatial dependence. Setting R=k^(1/(1+sigma)) and
r0=1/R, the direct shell estimate is
k^-1 r^-sigma R^(1-beta/2)=r0^(beta/2)(r/r0)^-sigma.
The second-difference estimate is
k^-1 r^(2-sigma) R^(3-beta/2)=r0^(beta/2)(r/r0)^(2-sigma).
Both dyadic tails sum because sigma>0 and sigma<2. The remaining
time integral of sqrt(I_beta) is paid by the actual FDC1 budget.

## Other displayed estimates

SR2's L2 source bounds use a nonsingular source-time/age change of
variables; they do not evaluate an arbitrary L2 Fourier representative
on a fixed exceptional line. SR3's triangle primitive has mass w^2,
giving the claimed r^(2-sigma) norm. SR5's smooth fixed-prior r gain and
concentrated-mixture sqrt(r) scale have the stated rescaling; arbitrary
moving phases can focus at one terminal time without contradicting
integrated-time bounds. SR7 uses an explicitly arbitrary singular prior,
so its nonvanishing response is not an admissible target counterexample.

## What remains unproved

The result bounds each spatial Fourier mode integrated in physical time.
Uniform polynomial Fourier decay with a small exponent permits singular
measures, and therefore does not imply spatial UI or a bound on OCS's
nonlinear posterior color loss. Uniformity over actual stopping rules
does not by itself authorize a path-dependent moving observation selector.
Additional physical-time overlap information is still needed. The
existing-law hypotheses also cannot be replaced by an unproved rough
martingale-problem construction; SCI's actual approximants remain the
specified PDE interface.
