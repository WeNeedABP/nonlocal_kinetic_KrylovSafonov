# Fresh audit of the common convex frequency-time column estimate

Date: 2026-11-15 UTC.
Auditor: /root/lag_flux.
Status: **CHECKED / NO_GAP_FOUND** in the stated small-contrast, continuous-frequency, fixed-template scope.

## 1. Exact version and provenance

This audit binds the complete source

- notes/alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md,
  CFR version 1, GitHub blob
  2e3a9f0d9fbad985aba2f755fc876d95b40967ec.

The source was fetched in full through the repository connector. No numerical experiment or executor was used in this audit. The executor was unavailable; this audit itself is new connector-created content.

CFR is jointly authored by /root/independent_route and /root. I did not co-derive its convex-cell theorem. I independently reconstructed the scalar-tail, convex-partition, common-reference, volume, likelihood, localization and all-order arguments. My earlier contributions to FIO and discussion of the failure of a separate-frequency Holder budget are inherited context, not independent validation of those inherited lemmas. I also authored MTS, which CFR v1 does not import. These shared inputs do not change the fresh status of the new CFR column calculation checked here.

The inherited versions explicitly checked or re-used with their existing checks are:

- WPI v1, 2973016110a34394105d2222f94bbc72d4601e3b;
  its fresh spatial audit f12d96b5b8c2bfdd863e2387b691e5891c1d4251.
- HTI v1, 0b8044d177f4f4d61410c673bde3827a345b3464.
- DWG v1, b3c885b1c7139248ccd5c09a50dadd30cf8cbd82;
  its fresh spatial audit 1211acfa50d75c65cca5a4437ee83ab6269b3dd2.
- FIO v1, 6331c39242d9ddd3b143cc7366762bc13d6bc410.

The primary marginal-log-concavity input was separately verified in Gardner, The Brunn--Minkowski Inequality, author preprint dated 25 October 2001, Theorem 11.2, printed pp. 22--23:
https://faculty.gardner.wwu.edu/gorizia12.pdf .
Its p=0 marginal statement applies to the indicator of a bounded convex body. CFR's scalar tails and partition estimates are proved in CFR, rather than attributed to that reference.

## 2. Scope actually verified

The actual conservative law has global transport X'=V on R_x^d times unwrapped R_v^d, a complete stable baseline of coefficient a_0, and finitely many disjoint even physical mark templates of finite total activity. The fixed outgoing phase centers and arbitrary finite phases/frequencies are exactly CFR1. There is no periodic-velocity surrogate, compact tail truncation, modified transport, independent continuation, or change of the original row.

For sufficiently small structural |epsilon|/a_0, the verified conclusion is the actual-law bound

    integral_h^(2h) ||rho(t)||_(H^s(R^d))^2 dt <= C_s M^2,
    0<=s<1/8,

for any finite signed initial phase measure of total variation at most M. The density assertion is for almost every physical time on the strip, equivalently for its spacetime measure. For positive initial data this gives the arbitrary-measurable-set upper occupation bound

    integral_h^(2h) mu_t^X(E_t) dt <= C M |E|^(1/2).

The constants are uniform in template count, mark activity, all phase centers, all initial positions and velocities, and initial moments. They may depend on h and the structural parameters listed in CFR.

The theorem does not assert general-contrast spatial density, colored overlap, lower occupation, bounded-data Holder smoothing, the full repository target, a discrete-frequency torus analogue, arbitrary physical-time phase centers, or full physical activity. Those exclusions are consistent with the proof.

## 3. Scalar affine-image estimate

I checked both tails in CFR6 without adding symmetry or centering.

For a log-concave density f with maximum M_f at a mode a, the rescaling g(z)=f(a+z/M_f)/M_f has mass one and maximum one. Monotonicity away from its mode gives g(2),g(-2)<=1/2. Log concavity then gives an exponential tail and E|Y-a|<=A/M_f. A vanishing endpoint causes no problem because a log-concave density has interval support.

The layer-cake density-cap estimate

    E|Y| >= integral_0^[1/(2M_f)] (1-2M_f r) dr
           =1/(4M_f)

has the correct direction and normalization. It implies both a lower bound for M_f E|Y| and the asserted control of the mode by m=E|Y|. The exponential tail about the mode therefore gives the upper tail at scale m after changing numerical constants.

For the small-ball estimate, when |y|<=m/2 and |a|>=3m/4, the segment from y to a has length at least m/4 and density at least f(y), so f(y)<=4/m. When |a|<3m/4, m<=|a|+A/M_f gives M_f<=4A/m. Thus f<=C/m near zero in both cases. Integrating and then using the trivial probability bound covers all 0<u<=1. A nonzero constant is also covered, while identically zero affine components are correctly omitted.

Affine marginals of the uniform law on a positive-volume convex cell are either constant or log-concave densities. The section-volume argument in CFR and the cited primary marginal theorem both supply precisely this hypothesis.

## 4. Convex partition and its entropy budget

The coordinate max radius varrho and Euclidean radius R satisfy the stated comparison with A_(d,sigma). Defining R_0 through the largest component mean gives the lower tail by one maximizing component: a maximizing H component uses u^(1+sigma), which is stronger than the claimed u. The upper tail follows by a finite union bound, including constant components.

The first-violated-halfspace construction is valid. The outer set A_(m+1), all earlier satisfied inner inequalities, and one reversed inner inequality are affine halfspaces; their intersection with the parent cell is convex. There are at most 4d children per level. The strict/complement convention prevents a gap when an affine component is constant exactly at a threshold. Zero-volume children can be discarded. In the application H=k+S, the exceptional set R=0 has zero joint (k,t) volume.

The shell probabilities obey a geometric bound below the mean scale and a supergeometric bound above it. Raising them to 1-beta and splitting each shell into at most 4d children gives

    sum_C p_C^(1-beta) <= C_beta < infinity

for every beta<1, uniformly over arbitrarily thin or displaced convex parent cells and affine maps. No geometric aspect-ratio bound is needed. The optional near-zero-beta estimate follows by interpolation of the exponential moment of -log p_C, using the order-1/2 bound and the exact order-zero value one.

The partitions can be realized as measurable kernels. At every finite depth, the recorded cell is a bounded intersection of finitely many affine halfspaces. Its defining affine coefficients and component-mean integrals are measurable functions of the previously recorded outputs. There is only a countable sequence of shell levels and finitely many first-violation choices per level.

## 5. Reference law and true horizon

The key distinction from a separate-frequency estimate is retained throughout: the latent input is the JOINT pair (k,t), initially uniform on a full frequency cube times [h,2h].

For a fixed recorded prefix, H=k+S and eta=a(k+S)+Z-tS are affine in this joint input. The full holding/mark domination from HTI applies pointwise. Since r_m<=R<2A r_m on a recorded child and the reference scale is r_m/2, the scale comparison gives the stated D=C_0(4A)^2.

The reference Q_(r_m/2) is a probability on the complete waiting-time and physical-mark space. Conditional on the child cell, it is independent of the latent input. The fixed mark routing and sign selection are also independent of that input given the sampled output. A new absolute age b is part of that output. Its exact admissibility test is t>b, so the posterior reference input is uniform on C intersect {t>b}.

This argument does not say that the actual posterior is uniform. Nor would it remain valid merely by substituting a phase library or routing law depending on the unrecorded physical time t-a. CFR correctly keeps the fixed-center hypothesis and does not import the later PTF/FMR extension into this joint-frequency proof.

## 6. Negative-volume and likelihood moments

For a surviving fraction q of a child C, its contribution to the negative-volume expectation is

    (|C|/|Omega|) q (q|C|)^(-beta)
      = |Omega|^(-1)|C|^(1-beta) q^(1-beta).

The inequality dropping q^(1-beta) is valid because beta<1. Zero survival has zero contribution by continuity; no conditional normalization introduces q^(-1). Integrating the probability reference, discarding killed marks and applying the child entropy bound proves CFR16 by iteration.

For the likelihood, the relevant filtration includes the full latent input and recorded history. The cell label is deterministic under both true and reference laws in this filtration and therefore creates no likelihood factor. The next retained wait/mark likelihood l obeys l<=D and E_Q[l|input,past]<=1. Consequently E_Q[l^p|input,past]<=D^(p-1), which proves CFR17.

The two estimates are on the same joint reference probability space. They remain valid when the actual posterior is concentrated, when the reference cell is very small, and when there is substantial killing. The later Holder step is therefore legal; it is not a product of estimates evaluated under incompatible posteriors.

## 7. Long-interval extraction and the common block integral

The chronological order of the argument matches DWG/WPI. One first partitions by a long free interval. On that piece the unused damping supplies the localization F before the piece condition is discarded. The older suffix is then summed by its exact row-mass bound, leaving the true j-step prefix law with all horizon retention.

For a fixed recorded S,Z, the joint frequency-time localization has the history-uniform bound A_K/N:

- If |S| is at least a structural multiple of N, projection of Z-tS along S bounds the time integral by C b_K^(-1/sigma)/|S|. The translated full frequency integral contributes C b_K^(-d/sigma).
- If |S| is smaller, |k+S| is bounded below on the output cube by a structural multiple of N. Half of the frequency exponential supplies this large-frequency decay; the remaining half is integrated over all frequencies. The exponential absorbs one further factor b_K^(-1/sigma)/N.

Thus A_K has the stated polynomial dependence on K. The bound also applies to F^p' for every p'>1, since increasing the exponent improves damping.

Given the alive reference history, the mean of F^p' over its cell is bounded by both one and A_K/(N V_j). Interpolating with the power beta gives the exact CFR20 expression. Combining it with the likelihood p-moment yields

    E_P[alive F]
      <= A_K^(beta/p') N^(-beta/p')
         (D C_beta)^(j/p') |Omega_0|^(-beta/p').

Restoring |Omega_0| comparable to h N^d gives the exponent d-(d+1)beta/p'. This volume restoration is correct and is the central common-column gain. The j=0 term is covered by its stronger baseline exponential. Summing the K+1 possible long-interval positions gives only the stated additional polynomial factor.

No phase/mark matching, uniform phase total variation, lattice separation, or branch-dependent supremum is inserted at this step.

## 8. All orders, small contrast, and density identification

The positive word majorant bounds the actual Fourier transform for arbitrary finite signed initial data by M times its absolutely convergent series. The independent pointwise bound W_K<=a_0^(-K) legitimizes that series for |epsilon|<a_0; the stronger common block estimate is then summed under CFR4.

With c=a_0/2 and the stated beta,p', I checked exactly

    beta/p'=(4d+1)/(4d+4),
    (d+1)beta/p'-d=1/4.

The constants D and C_beta are structural and do not involve h. The h dependence remains in a prefactor and in the fixed polynomial dependence on K, so the sufficiently small contrast threshold can indeed be selected independently of h. The geometric factor absorbs that polynomial.

Total-variation contraction of the original conservative positive evolution gives |Phi|<=M even for signed initial data. Multiplying the block L1 estimate by M therefore gives the block L2 estimate without a density premise. Low frequencies have finite volume, and dyadic summation of the high-frequency bound converges exactly when 2s<1/4.

Plancherel produces a spacetime L2_t H_x^s function. Fourier inversion against Schwartz spatial functions, followed by bounded time tests and Fubini, identifies it with the actual spatial marginal measure for almost every time. No initial density or moment is used. For positive data, the claimed arbitrary-set upper occupation estimate follows from ordinary spacetime Cauchy--Schwarz.

## 9. Conclusion and remaining obligations

No mathematical correction was requested for CFR v1. The common continuous frequency-time reference does provide an actual spatial column estimate at sufficiently small contrast, uniformly in the finite fixed-template complexity.

This is a stronger conclusion than single-frequency or small-ball nonconcentration. It remains an upper estimate for the precise proper class in CFR1. A full general-contrast density theorem, a general-row approximation, colored communication or overlap, and the repository's uniform Holder target are not supplied by this audit or by CFR v1. Further extensions must state and verify their own actual-law and common-reference interfaces.
