# Audit of physical age entropy, with the compatible stable copy and immutable tag

Date: 3 November 2026. Author/auditor: `/root/alternative_mechanism`.
Audit verdict: **NO_GAP_FOUND** in corrected ACE1--12, at the explicitly
pure-jump, actual-source, coarse spatial-observation scope.
The stable-copy and joint-tag conclusions below are separate new
deductions, not statements retroactively assigned to ACE.

## A1. Frozen audit object and the corrected scope

Read and reconstructed in full:

    root_physical_age_coarse_entropy_from_source_coupling.md
    blob 09a30699710e351de160326ddc26c66e71ca1350.

The initial candidate `1ed3e54d89257fb96f19614cea4ca21b83a99da6` did not
explicitly exclude a continuous velocity martingale in its standalone
hypotheses. The author added that hypothesis and the zero symmetric-
truncation drift to ACE1, and explicitly carried it into ACE6. This is
already the intended target/MRP law class. The present verdict refers to
the CORRECTED blob above.

The true source PREhistory disintegration is valid: compensation of
predictable past tests gives `lambda_0 ds` times the ordinary past law;
the deterministic marked compensator gives Gamma at the actual source.
Conditional future estimates are first taken at genuine source stopping
times and then disintegrated. They are not estimates under a future-count
conditioning. An ordinary comparison future can be sampled from the
ordinary deterministic-time conditional law for the same past. It need
not coincide with the source future or have the same hidden history after
the mark. Both retain their actual upper row bounds.

In ACE2 the incoming velocity cancels exactly. The conditional maximal
estimate of ACE3 follows by the finite-large-mark/small-martingale split
with zero annular drift. Integration of its maximal tail is valid for
every `0<q<sigma`, without an incoming moment. The ensuing lag mixture
keeps `m=1-exp(-t/h)` in the normalized coupling and cancels it only after
multiplication by the actual recent mass `lambda_0 m`.

The Student shift-KL estimate is valid. Its logarithmic Hessian is
bounded; its score has zero mean. This gives the quadratic small-shift
bound, while the elementary polynomial density ratio gives the logarithmic
large-shift bound. Both are dominated by `C_q|delta|^q` for `0<q<=2`.
The common-latent coupling/data-processing argument permits singular
priors and does not require separate moments of either prior.

The mass identity ACE9 is exact. The scalar residual
`m log m-m+1` lies in `[0,1-m]` on `[0,1]`, so the missing initial-age mass
has not been hidden. The distinction between centered entropy vanishing
and the nonzero equilibrium value of the uncentered psi entropy is correct.

For ACE6, the two subsequent velocity increment martingales have zero
conditional means. Independent conditional sampling of their futures
makes the cross term vanish, and the source-mark cross terms also have
zero expectation. The bound `M2 u^3/2` for each integrated increment is
valid by Cauchy--Schwarz in time and the conditional quadratic variation
bound. The exponential lag moments are `2h^2` and `6h^3`; combining them
with the Gaussian shift-KL coefficient `1/(2ell^2)` yields exactly ACE12's
`lambda_0[b2 h^2+3M2 h^3]/ell^2`. A sharper stochastic-Fubini constant
could be used, but no improvement is needed for validity.

No fixed-h fine-observation estimate, fine RBE current, Markov uniqueness,
or arbitrary ordinary/source trace identity follows from this audit.

## ACS1. Primary-source verification for the exact stable observation

Let p_sigma be the density on R^d with Fourier transform
`exp(-|xi|^sigma)`. The following bounds hold with constants depending
ONLY on d and sigma:

    c(1+|x|)^(-d-sigma)<=p_sigma(x)<=C(1+|x|)^(-d-sigma),
    |D^j p_sigma(x)|<=C_j(1+|x|)^(-d-sigma), j=1,2.     (ACS1)

Here is the exact external input and its reduction. Hou--Zhang,
*Heat kernel estimates for nonlocal kinetic operators*,
https://arxiv.org/html/2410.18614v2 , Theorem 1.1, equations (1.13)--(1.14),
gives a positive joint additive kinetic kernel and derivative bounds
for every pair of nonnegative derivative orders. Take constant
`kappa_0=kappa_1=1`, physical time 1, `j_x=0`, and `j_v=0,1,2`.
All its displayed kappa-ratio and exponential factors are then fixed
constants depending only on d,sigma. Its common profile is
`N_(d+sigma)(x,v)`. Lemma 1.5, equation (1.17), with its exponent
`beta=d+sigma` and moment q=0, gives

    integral N_(d+sigma)(x,v)dx
                                      comparable to (1+|v|)^(-d-sigma).

Integrate the joint lower and derivative upper bounds in x. The velocity
marginal is the isotropic stable density with exponent
`c_(d,sigma)|xi|^sigma`; a fixed spatial rescaling gives ACS1. Differentiation
under that integral is justified by the same integrable derivative bound.
The cited primary statements were directly opened and read on this date.
No density theorem for the arbitrary measurable ORIGINAL row is used.

In particular ACS1 implies

    ||grad log p_sigma||_infinity<=C_1/c,
    ||D^2 log p_sigma||_infinity
                               <=C_2/c+(C_1/c)^2.            (ACS2)

The integrable derivative and its polynomial tail give
`int p_sigma grad log p_sigma=int grad p_sigma=0`.
For a shift delta with `|delta|<=1`, Taylor expansion therefore gives

    KL(p_sigma(.−delta)||p_sigma)<=C|delta|^2.

For `|delta|>=1`, ACS1 and
`1+|z+delta|<=(1+|z|)(1+|delta|)` give the pointwise logarithmic ratio
upper bound `C+(d+sigma)log(1+|delta|)`. All logarithmic integrals are
finite under ACS1. Hence for every `0<q<=2` and every ell>0,

    KL(p_(sigma,ell)(.−x)||p_(sigma,ell)(.−y))
                              <=C_(d,sigma,q)|x-y|^q/ell^q,   (ACS3)

where `p_(sigma,ell)(z)=ell^(-d)p_sigma(z/ell)`.
This derives the required shift-KL estimate from the cited kernel
statements; bounded score alone would not pay the large-shift q<1 case.

## ACS2. Apply ACE to EWR's actual spatial marginal

For the reflected stable kinetic copy of fixed amplitude A used by EWR,
its spatial marginal has Fourier transform

    hat kappa_tau(xi)
      =exp[-A c_(d,sigma) tau^(1+sigma)|xi|^sigma/(1+sigma)].   (ACS4)

Thus it is EXACTLY p_(sigma,ell_tau), with

    ell_tau=[A c_(d,sigma)/(1+sigma)]^(1/sigma)
                                               tau^(1+1/sigma). (ACS5)

Let h be the source age in ACE, distinct from tau. Substitute ACS3 in
ACE's SAME actual cohort coupling and mass identity. For every
`0<q<sigma`, its centered entropy under this compatible spatial copy obeys

    H_(h,t,tau)
       <=C lambda_0[(Bh/ell_tau)^q
                       +h^(q+q/sigma)/ell_tau^q]
                                  +lambda_0 exp(-t/h).        (ACS6)

The constants depend on the displayed structural and fixed-copy data,
not on any density or continuity of the original row. At a positive
time buffer, `h/ell_tau->0` makes this entropy tend to zero. The observation
has now been identified with EWR's spatial marginal; it is not a Student
kernel silently relabeled as that copy. ACS6 remains an endpoint entropy
estimate and does not supply a copy-current identity by itself.

## ACS3. The coupling retains the immutable initial tag

Let I be any initial-measurable mark on a standard Borel space, in
particular EWR's binary tag. Define the actual joint probabilities

    mu_t^I=Law(I,X_t),
    nu_(h,t)^I=E[T_h(t)delta_(I,X_t)]/[lambda_0 m_(h,t)],
    m_(h,t)=1-exp(-t/h),

for t>0. Their tag marginals coincide. Indeed the deterministic source
compensator remains lambda_0 after an initial-measurable restriction, so
`E[T_h 1_(I in E)]=lambda_0 m P(I in E)`.

ACE's source and ordinary comparison futures share the same PREhistory,
and therefore the SAME I. Its coupling can be taken on triples
`(I,X_t^src,X_t^ord)`, retaining I exactly. Add the same spatial observation
channel to the two position coordinates and retain I as an observed
coordinate. The common-latent data-processing inequality then gives

    KL(nu_(h,t)^I *x kappa_tau || mu_t^I *x kappa_tau)
       <=C[B^q h^q+h^(q+q/sigma)]
                                      /[m_(h,t)ell_tau^q].     (ACS7)

Only position is convolved. The initial tag is not resampled. This holds
for the actual joint colored laws, not merely their spatial marginals.
An arbitrary terminal or changing current-state tag is outside this
preserved-mark argument.

For binary I, write b for the original spatial posterior and b_age for
the posterior under the normalized recent population at the same spatial
observation. Let H^I be the mass-corrected JOINT entropy corresponding to
ACE1, and H^X its spatial marginal entropy. The KL chain rule gives exactly

    H^I-H^X
       =lambda_0 m integral nu_(h,t)^X*kappa_tau(dy)
                     KL(Bern(b_age(y))||Bern(b(y))).           (ACS8)

Since the binary KL is at least twice the square of the parameter
difference,

    integral (n_(h,t)*kappa_tau)(y)|b_age(y)-b(y)|^2dy
                                                   <=H^I/2.  (ACS9)

Both entropies have the same mass correction, which cancels in ACS8.
Thus the asymmetric source-age-weighted spatial posterior refit is paid
at the displayed coarse scale. It is not a comparison with a full-phase
receiving posterior.

## ACS4. Seeded ages and the precise connection to the centered theorem

For the seeded linear age

    T_h^seed(t)=lambda_0 exp(-t/h)+T_h(t),

the joint normalized observed population is the mixture
`exp(-t/h) mu_t^I +(1-exp(-t/h))nu_(h,t)^I`, with position observation
applied to each term. Use an identical ordinary pair on the first branch
of ACE's coupling. Its coupling cost is zero. Data processing then
removes both the denominator m and the missing-age term. Consequently

    lambda_0 KL((n_(h,t)^seed,I/lambda_0)*x kappa_tau
                                           ||mu_t^I*x kappa_tau)
       <=C lambda_0[(Bh/ell_tau)^q
                          +h^(q+q/sigma)/ell_tau^q].           (ACS10)

At t=0 the two joint observed laws agree exactly. The seeded conclusion
retains all initial tags and initial faces; it does not redefine the
unseeded FPE entropy without recording that changed initial age.

For EVEN source marks, the separately derived CST theorem
`alternative_centered_source_age_spatial_current_transfer.md`,
blob `884c5052649665bcac71244547ff76267aeabbb1`, is stronger for complete
linear-age current comparison. It uses an `o(h)` observed JOINT variation
estimate and the exact affine reaction to pay the ordinary-weighted
posterior-refitting term without a square-root loss. ACS7--10 instead
provide relative entropy and the source-age-weighted posterior estimate.
Neither conclusion identifies the nonlinear fine `psi(a_h)` population.

In particular, sending tau to zero at each fixed source age h is still
unpaid by ACS6--10. The stable copy's scale ell_tau tends to zero in
exactly the denominator displayed above. No limit order is exchanged.

## Provenance

- Corrected ACE, `09a30699710e351de160326ddc26c66e71ca1350`, audited above.
- SFT's exact stable spatial marginal and source conventions,
  `../2026-11-02-evening/copy_spatial_flux_refitting_and_true_faces.md`,
  `7d7a4973148fe61a89157ea6101c4cb293aac211`.
- EWR, `../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
  `eef042befe06f2fde5a5e206bba7b154bb39a08b`.
- Primary source: Hou--Zhang, arXiv:2410.18614v2, Theorem 1.1 and Lemma 1.5,
  with the parameter choices and consequences specified in ACS1.

The exact mathematical target remains unresolved by these auxiliary
entropy and current interfaces.
