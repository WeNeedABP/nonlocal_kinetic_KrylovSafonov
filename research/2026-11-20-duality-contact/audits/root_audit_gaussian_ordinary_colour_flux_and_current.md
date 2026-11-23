# Independent audit of GFC35

20 November 2026. Reviewer: `/root`.

**Verdict: NO_GAP_FOUND in the stated fixed-source/current scope.**
Exact candidate:
`notes/alternative_gaussian_ordinary_colour_flux_and_positive_current.md`,
Git blob `5bb431c7a59df2ad3bbfd07627edaad71977cbd0`.
The full candidate and the exact SFM35/AFV35 sources were read.
This is not a proof of the FHK/BHK source-constrained communication gate.

## 1. The full unnormalized covariance derivative

Write `M=e^beta P A` and
`C=e^beta P E[a(g-b)|Y]`. Direct differentiation gives

    partial C/(e^beta P)
      =E[(g-b)(partial a+a score)]-A partial b,
    partial b=E[(g-b)score].

Thus the remaining factor is exactly
`partial a+(a-A)score`, as in G9. In Gaussian normalized
coordinates the score is -N. The derivative is taken BEFORE dividing
by P. This distinction is essential: it retains the common density
score left open by an estimate on `grad(C/P)` alone.

For shifts of length at most e, normalized Gaussian shift vectors have
bounded length. Every finite moment of the normalized segment
coefficient a and its scaled derivative follows by Jensen from
Gaussian exponential moments. The same holds after multiplying by any
fixed polynomial of N. No source phase moment is used.

The bound on the conditional product involving A and N is legitimate:
conditional Jensen followed by Holder controls it by separate
unconditional higher Gaussian moments. It does not assume the two
posterior factors are independent.

Conditional Cauchy--Schwarz gives the factor V, and weighted Holder
with exponents 1/theta and 1/(1-theta), using V<=1, yields

    integral |D C|^2/P
        <=C_theta e^(2beta) M^(1-theta) V_e^theta.

The conversion from D to an ordinary vertical derivative costs e^-1
by the inverse covariance bound for vertical shifts. This verifies
the exact exponent `2beta-2` in G14.

## 2. Positive physical small-mark current

The spatial and mixed Gaussian flux blocks are exactly proportional
to their corresponding observed mass. Their coloured covariance is
therefore zero; only the vv covariance C remains. Expanding the two
Brier Hessians gives

    J_small
       =2 integral grad b^T mathsf G grad b
          -2 integral C:D_vv^2 b
       =2 integral grad b^T mathsf G grad b
          +2 integral div_v C dot grad_v b.

The signs and factors two are correct. SFM's full positive matrix
lower bound controls the vertical Young term as well as the retained
spatial/mixed energy. The lost factor is e^-beta, so the debit is
`e^(beta-2)=e^-sigma`, exactly as stated.

At a fixed observation scale, posterior Gaussian moments also bound
the needed first and second derivatives of b. Together with G13--14
they justify the expanding-output cutoff integration by parts.
In particular the error involving C, grad b, and the cutoff gradient
vanishes by absolute integrability. The static current identity does
not require a moment of the original source location.

## 3. Full large marks and original source convention

At output y, expanding the true loss change before conditioning gives

    E[k((b(y+w)-g)^2-(b(y)-g)^2)|y]
      =A(y,w)|Delta b|^2-2c_g(y,w)Delta b.

This uses the unshifted source posterior and the original row.
It introduces neither an incoming symmetry condition nor a receiver
row. The row lower bound and conditional Cauchy--Schwarz give the
retained lambda/2 jump energy and debit
`C nu(|w|>e)V_e=C e^-sigma V_e`.
Combining with the small-mark calculation proves G23.

For a general bounded passive tag, the same Hessian expansion applies
to the conditional square loss. A time-dependent physical field has
additional real material/carre source terms, as the candidate states.
Those terms cannot be discarded by applying the passive-tag formula.

## 4. Scale payments and limitations

Velocity-only native energy pays the risk by VPR on precisely that
carrier. Multiplication by the natural age measure gives the
integrable power `e^(sigma theta-1)`. This pays the ordinary
covariance estimate; it does not create the spatial positive matrix
for a velocity-only observation.

For a genuinely separated full-phase source, nearest-support
classification and the largest Gaussian covariance eigenvalue give
the stated exponential risk. Its resulting debit integrates as
`exp(-c/e^2) de/e` down to zero. Every row remains attached to the
same latent source.

No age derivative of a moving segment coefficient was taken here.
Thus these static-current bounds do not silently omit an annular
normalization term from a coefficient heat equation. If such an
equation is later used, AFV's genuine annular source/debit must still
be retained.

In a physical-time application the actual source, killing, jump exits
and time faces must be included separately. Usual kinetic cutoffs
can be chosen with position radius much larger than velocity radius
when cancelling the integrated transport; this avoids introducing an
unstated first velocity moment. The candidate does not use its static
identity to erase those physical terms.

The constants may diverge as theta approaches one. A theta=1
endpoint, a coefficient pointwise upper bound, and a fine-risk
estimate on an unrelated spatially blurred law are not proved.
The new estimate therefore improves a specific common-score
resource while leaving the fixed coarse-band and source-feasibility
obligations explicit.
