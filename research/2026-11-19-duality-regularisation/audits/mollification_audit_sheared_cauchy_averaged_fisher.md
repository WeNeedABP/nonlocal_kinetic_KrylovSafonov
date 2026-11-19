# Independent audit: sheared Cauchy carrier comparison and averaged Fisher

Date: 19 November 2026 UTC. Reviewer: `/root/kinetic_mollification`.

CANDIDATE_VERSION: `../notes/duality_sheared_bessel_cauchy_entropy_and_averaged_fisher.md`,
Git blob `1bfbdaf90477b4718f982997fa7f79e58e9a8814`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate and reread
the complete three-density ledger `47a7da9f7dcf89165252625868829279c1a38a6d`.
The complete KC input `4a9168ad1eb25196cc028315b507eab448b079a3` and its
independent audit were read during the present subscale-entropy audit.
Reconstructed all moving-shear signs, latent-variable carrier bounds,
the weak shear-average test and its endpoints. The historical GHO note
is cited by the candidate for provenance; no unaudited mathematical
claim from it is needed for S1--S15 here.

SCOPE_CHECKED_AND_NOT_CHECKED: both entropy orientations in S3--S4,
exact S5--S10 identities, positive-weight averaged Fisher S11--S15,
and the expressly retained physical carriers. No zero-weight endpoint,
physical signed-collision coercivity, or physical source test follows
from this audit.

VERDICT: **NO_GAP_FOUND in this scope.** Mathematical review, not formal
verification.

## 1. Logarithmic comparison uses the same latent data

Condition on the same original point, Gaussian noise and Bessel mark W.
The two conditional Cauchy laws differ by the spatial translation
`(-lW,0)`. The exact KC scaling makes its normalized size
`|lW|/h^(a+1)`. The KC translation entropy bound in either orientation,
followed by joint convexity/data processing and the finite Bessel first
moment, proves S3. Restricting `|l|<=Kh` gives S4. No phase moment or
ordinary entropy of the original prior is needed.

The Bessel convolution is self-adjoint because its phase noise is an
even image of W. Differentiating its Fourier multiplier gives precisely
`M_l=-(b/m)(D_v-lD_x)P_l J_l`, including the sign. Differentiating its
real-space formula gives `partial_l J_l=div_x M_l`.

## 2. The moving terms retain their proper carrier

At fixed l the two pair members solve the same positive auxiliary
Gaussian+Cauchy equation. The common relative-entropy identity therefore
pays Fisher with the numerator's carrier in each orientation. Along
`l=kappa h`, the extra derivative of z has first variation
`log(z/g)` in D(z||g) and `-g/z` in D(g||z). Integration by parts gives
exactly the minus sign in S8 and plus sign in S9.

The posterior identity `M_l f/z=E[W|observation]` proves
`int|M_l f|^2/z<=M E|W|^2=M db/m`. It cannot be transferred to the
g carrier. For a point prior, bounded Lipschitz approximations to W
provide L2 estimators from W plus noise tending to zero in probability.
Their boundedness removes any need for a Cauchy second moment. The
optimal conditional mean then has vanishing mean-square error, so its
norm tends to the full Bessel second moment as claimed.

## 3. Shear averaging and the weak derivative

Write F(h,l)=D(g_h||z_(h,l)). At fixed l, `-partial_h F=I+J` in the
smooth case. Along l=hu,

    Fbar'=-(Ibar+Jbar)+(1/h)int omega(u)u partial_u F(h,hu)du.

The compactly supported C1 weight has no boundary term. Integration
by parts yields `-(1/h)int(omega+u omega')F`, exactly S11.

For general priors, use the fixed-l integrated dissipation inequality
with the nonnegative test `h^(theta-1)omega(l/h)`. Its h derivative is
`h^(theta-2)[(theta-1)omega-u omega']`. Changing variables l=hu only
after that step gives the same weighted S11 inequality. This avoids
assuming a classical l derivative of a limiting density. On positive
h strips the KC common-mixture regularization proves the fixed-l
inequality; its uniform entropy bound on the compact shear range
permits integration over l and lower-semicontinuous passage.

Multiplication by h^theta gives the positive initial boundary
`epsilon^theta Fbar(epsilon)`, the favorable negative terminal boundary,
and the entropy integral with coefficient at most theta+C_omega.
The first tends to zero by the logarithmic S4 bound. Integrating
`h^(theta-1)[C+Nlog(1+AK h^(-a))]` gives exactly S12, including both
`1+C_omega/theta` and `Na/theta`. This works in either orientation.
Strict theta>0 is necessary for the displayed certificate.

## 4. Passive labels and the physical scope

For a fixed bounded original label, numerator and denominator in S13
have a common auxiliary evolution at fixed l. The Pearson perspective
Hessian is `2n|grad(q/n)|_B^2`; its common jump part is nonnegative.
Its total potential is at most `C_A^2 M`. The same weak shear-average
calculation consequently gives S15 with factor one half and
`1+C_omega/theta`. The label is frozen during this derivative, not
assumed to obey a physical equation.

The final application to additionally convolved pairs is legitimate:
relative entropy contracts under the common convolution, and one
THEN applies the common-flow identity to that new pair at fixed l.
No pointwise Fisher contraction under an arbitrary convolution is
asserted. The actual physical flux remains carried by J_l g, not z,
and the moving-shear term has its displayed sign. The single-density
adverse Cauchy payment is not imported for an unproved pair perspective.

ISSUES: no material issue found. The averaged positive-weight resource
is proved, while the critical fine face and physical flux/source
obligations remain exactly visible.
