# Finite noisy-position entropy for every actual stable row

Date: 2026-10-30. Author: /root/scalar_defect.
Status: complete auxiliary estimate, author reconstructed; independent
audit requested. The unrestricted target and the unblurred recent-source
entropy gate remain open.

This answers a specific question left by GQA and RSE: can infinitely many
small marks be paid without assuming finite total quadratic action?
They can after adding an independent spatial Gaussian observation. The
cost is an explicit power of its width. It does not bound RSE's entropy
relative to the original unsmoothed occupation.

Inputs read in full: CGC, cutoff_scalar_gaussian_coupling_information_gate.md;
GQA, cutoff_scalar_gram_quadratic_action.md,
ae9105d05414ada52e2324c29c989b9ae4b5a1a8; RSE,
scalar_recent_source_entropy_concentration.md,
27cfa85826d82e1dcf1447a959f7dddaac580156; CVR,
cutoff_cohort_volterra_and_reset_germ.md,
1f97f4d468bbab5e517fc7915cbe6a75963b1b65. Inherited entropy comparisons
NRE 782e51dba195d6c51f2967ebd54f087d2804187f,
BRC d81d66e5fba09a724b9f4c8ea0474f774643ae01,
GCE 26c53c81431ba9b09a13c18b4e917b8da093953d,
FFE 689c4ce2c5d1002fc5fbf1e6200224bcb1081745 and
SRE f2782d2082174433c74d4e4fdb1929b94e0d34d4 were also read fully.
Those concern different entropy measures or a finite reset. The present
estimate combines CGC's shared-large-jump construction with an exact
augmented Gaussian likelihood, instead of a relative-entropy triangle.
The parent independently reconstructed this mechanism before writing.

## NPE1. Exact theorem and initial information

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, a0>0 and h>0. Let P be any
EXISTING conservative kinetic semimartingale law on [0,h], with X'=V,
zero continuous velocity martingale, zero drift in symmetric truncation,
and predictable increment-even multiplier

    lambda<=k_t(w)<=Lambda,
    k_t(w)=k_t(-w),          nu(dw)=|w|^(-d-sigma)dw.

The row may depend on the full retained history and any initial label.
Let J be an arbitrary random variable measurable at the initial time,
including, if desired, the entire initial phase (X0,V0). No moment of
the initial law or of the large jumps is assumed.

Let P0 be the free scalar kinetic law with multiplier a0, with the SAME
joint initial law of (J,X0,V0), and scalar noise independent of it. Let
G be an additional independent standard Gaussian in R^d. For epsilon>0,
write p_epsilon and p0_epsilon for the laws of

    (J,X_h+epsilon G) under P and P0, respectively.

Then for every r>0,

    KL(p_epsilon || p0_epsilon)
      <=C [h r^(-sigma)+h^3 r^(2-sigma)/epsilon^2].     (NPE1.1)

In particular, taking r=epsilon/h gives

    KL(p_epsilon || p0_epsilon)
                    <=C h^(1+sigma) epsilon^(-sigma). (NPE1.2)

C depends only on d,sigma,lambda,Lambda,a0. The statement remains valid
conditional on any initial history for which the actual conditional law
has these same characteristics. Uniformity permits integrating those
conditional statements. Neither finite total scalar action nor a Markov
representation of the original law is a premise.

## NPE2. Scalarize only a finite-rate part of the given law

On the given space change P to Q so that marks |w|>r have multiplier
a0, while smaller marks retain their actual predictable multiplier k.
The density dQ/dP is the finite-rate jump likelihood with ratio a0/k
on |w|>r and ratio one elsewhere. The ratio is bounded above and below
by positive constants and its active total rate is bounded by C r^-sigma.
Consequently its stochastic exponential is a strictly positive true
martingale on [0,h], with finite moments of every fixed order. This follows
first by the exponential formula with a finite jump cutoff and then by
localization; the active part already has finite total intensity, so no
small-mark likelihood limit is involved.

The likelihood starts at one. Thus Q and P have the same initial law.
The change creates no velocity drift: the annular correction on the
symmetric difference of {|w|<=1} and {|w|<=r} integrates an odd function
against an even row. For each fixed r this annulus has an absolutely
convergent first moment. No first moment of |w|>max(1,r) is asserted.

Let Z=dP/dQ. Its exact entropy is

    E_P log Z
      = E_P integral_0^h integral_(|w|>r)
          [k_t(w)log(k_t(w)/a0)-k_t(w)+a0] nu(dw)dt
      <=C h r^(-sigma).                                (NPE2.1)

This is the finite-rate entropy formula in the P direction; all terms
are integrable because the two multipliers are bounded and positive.

Under Q the actual large-jump measure has deterministic compensator
a0 1_(|w|>r)nu(dw)dt. Its conditional exponential formula identifies it
as a Poisson random measure relative to the retained filtration, hence
its future increments are independent of the initial information. This
does NOT assert independence from the actual small future martingale.

## NPE3. A scalar proxy with the same large jumps

Enlarge the Q space by an independent scalar compensated Levy martingale
M0^r with multiplier a0 on |w|<=r. Write L^>r for the actual finite sum
of the large jumps and M^r for the compensated actual small-jump
martingale. Under either P or Q the actual velocity has the same
pathwise decomposition

    V_t=V0+L^>r_t+M^r_t.

Indeed the small-mark compensator is unchanged, and annular drifts vanish
as above. Define on this enlarged space

    V*_t=V0+L^>r_t+M0^r_t,
    X*_t=X0+integral_0^t V*_s ds.                       (NPE3.1)

Under Q this is exactly the free scalar law P0, jointly with J. It is
not claimed to be scalar under P. The added M0^r remains independent
of the original path after tilting by Z because Z uses only that path.

Under P, therefore,

    X_h-X*_h=integral_0^h (h-s)d(M^r_s-M0^r_s).

The two small martingales have predictable quadratic variation bounded
by C r^(2-sigma)dt. Ito's isometry, or its sum-of-squares version, gives

    E_P |X_h-X*_h|^2 <=C h^3 r^(2-sigma).              (NPE3.2)

All common initial values and all common large jumps cancel exactly.
This is why infinite initial or large-jump second moments cause no issue.
The proof is valid also for r>1: the compensated integral over |w|<=r
is square integrable for every finite r, and the finite annular first
moment vanishes by evenness.

## NPE4. One augmented likelihood, not an entropy triangle

Let g_epsilon denote the Gaussian density of covariance epsilon^2 I.
On the space consisting of the original path, the added M0^r, and an
observation y, define the reference probability R by using the enlarged
Q law and conditional density g_epsilon(y-X*_h)dy. Its (J,y) marginal
is p0_epsilon.

Define a new probability Rhat by the single density

    dRhat/dR
       =Z g_epsilon(y-X_h)/g_epsilon(y-X*_h).          (NPE4.1)

Integrating first in y proves that this density has expectation one.
Under Rhat the original path has its actual P law, the added M0^r has
its unchanged independent law, and the conditional observation is
Gaussian with mean X_h. Thus the (J,y) marginal is p_epsilon.

Conditional Gaussian entropy and (NPE2.1)--(NPE3.2) give exactly

    KL(Rhat||R)
      =E_P log Z + E_P |X_h-X*_h|^2/(2epsilon^2)
      <=C[h r^-sigma+h^3 r^(2-sigma)/epsilon^2].       (NPE4.2)

Data processing under the map (path,M0^r,y)->(J,y) proves (NPE1.1).
This argument keeps every correlation between the actual velocity,
large jumps and small feedback. It does not insert an invalid triangle
inequality for relative entropy.

## NPE5. Recent birth cohorts and a genuinely summable age budget

Let a finite actual birth measure be lambda0(ds,dx)gamma(dv), of total
mass L>0, with the actual postbirth continuation kernels of CVR. Retain
any hidden past in the conditional kernel. Assume every admitted birth
has a remaining horizon at least delta. Sample a birth with its normalized
law, sample an independent age H uniformly in (0,delta), and evolve its
ACTUAL continuation for that age. Let C_delta/L be the resulting normalized
recent cohort. Its scalar comparison C_delta^0/L uses the same birth law
and age and the free scalar continuation after the birth.

Apply (NPE1.1) conditionally on the full birth data and H, with one common
r=epsilon/delta. Convexity, or the entropy chain rule retaining all this
data before projection, gives

    KL(Law(s+H,X_(s+H)+epsilon G) under C_delta/L
       || Law(s+H,X_(s+H)+epsilon G) under C_delta^0/L)
                <=C delta^(1+sigma) epsilon^(-sigma). (NPE5.1)

The physical observation time is retained. A retained birth tag can be
included in the same inequality. Arbitrary source-position singularity
does not affect this comparison, since its distribution is common to
the two laws and was conditioned upon.

For epsilon=delta, (NPE5.1) is at most C delta. More precisely, on any
dyadic age sequence h_j=h0 2^-j with observation widths epsilon_j=h_j,
the corresponding CONDITIONAL comparison entropies have the summable
bound

    sum_j KL(p_(h_j,h_j)||p0_(h_j,h_j)) <=2C h0.        (NPE5.2)

This is a sum of separately compared observations, not a claim that
their joint multiscale entropy is bounded by that sum. A common-noise
joint construction would require its own chain-rule estimates. At the
natural kinetic width epsilon=h^(1+1/sigma), the estimate is O(1),
and at smaller widths it increases.

Pinsker also gives the explicit recent-cohort noisy total-variation
comparison C delta^((1+sigma)/2)epsilon^(-sigma/2).

## NPE6. Exact remaining denominator and noise obligations

RSE concerns the UNBLURRED recent-base density
r_delta=d projection(C_delta)/d tau, where tau is the original born
population's base occupation. Its necessary concentration conclusion
uses the same original tau on every delta. In contrast, (NPE5.1)
compares two independently blurred measures, one of which is a scalar
continuation of the birth source. That scalar reference is not tau.
No bound for its density relative to tau has been proved. Even if it
were available at positive noise width, data processing only decreases
entropy and cannot remove that noise with the bound above uniformly.

The Gaussian G in this proof must be independently added at observation.
It cannot be absorbed into the Gaussian birth velocity V0: the actual
row and future feedback may depend on V0, so conditioning on the future
path destroys the Gaussian translation calculation. Equating those two
Gaussians would wrongly give an unblurred endpoint conclusion.

Thus an actual summable small-mark decomposition is now proved, but its
comparison has a quantified spatial-resolution cost and the wrong
reference for RSE. A closing argument would need either an entropy
transfer from this scalar-born reference to the SAME original tau that
is uniform as epsilon decreases, or a direct unblurred recent-base
uniform-integrability estimate. Neither follows from (NPE1)--(NPE5).
