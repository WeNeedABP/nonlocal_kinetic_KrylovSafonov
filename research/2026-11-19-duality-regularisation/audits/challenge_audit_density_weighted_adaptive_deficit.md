# Independent audit of density-weighted adaptive deficits

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate read in full:
`../notes/duality_density_weighted_adaptive_deficit.md`, frozen blob
`57e9e47ff52ad02ae0ad31d81cbf8d525e0978fd`.
The original ANC collision proof and AEC actual-history upper chain
rule were independently reconstructed previously; the weighted proof
below was checked afresh rather than inferred from their audit status.

Verdict: **NO_GAP_FOUND** in W1--W29, the stated source differentiation,
and the conditional implication W30 to W31--W32. The independent
absolute density-power collision bound W30 is an explicit external
input, not certified merely by this audit. No exact-X conclusion or
uniform removal of the spatial observation scale follows here.

## 1. Differentiate the density, not a frozen weight

At each y, the scalar conditional perspective is homogeneous of degree
one and bounded above by its point value. Its point first variation
therefore satisfies `u_y(V)<=F_delta` for every original V. Thus
`d_y(V)>=0` and its posterior mean is ell(y).

Differentiating `rho^(p-1)(F_delta rho-e)` gives exactly
`rho^(p-1)[d_y+(p-1)ell]` against the original observation kernel.
This verifies W5, nonnegativity, and Euler's identity
`int d_p dmu=pD_p`. The term `(p-1)ell` cannot be omitted.
The functional need not be convex when p>1; the proof correctly uses
its exact positive-segment first variation instead.

The coarser beta estimate in W7 is valid. In fact self-adjointness of
the scalar Bessel convolution gives the stronger identity

    aW int beta_p dmu=a(F_delta R_p-D_p).

No strengthening of the written proof is needed for the audit.

## 2. Weighted likelihood and derivative transfer

For p>1, Holder gives
`int rho^(p-1)tau<=||rho||_p^(p-1)||tau||_p`.
Translations preserve this norm and probability Gaussian convolution
contracts it. This proves both inequalities W9, with mass conservation
handling p=1. These bounds apply to the density weight rho^(p-1),
not an arbitrary rare-output indicator.

The source component Bregman identity is fiberwise before weighting.
After normalizing both ratios by r0, the scalar Bregman bound controls
`a W r0^q g_z |T_z^(q/2)-R_mu^(q/2)|^2`. Since
`f_z=r0 T_z g_z` and T_z<=1, this implies W11 exactly.

For the likelihood in W12, integrate the scalar Gaussian first while
holding y fixed. Its q moment is bounded by
`exp[qa |w|^2/(2epsilon^2)]`, uniformly in the arbitrary normal.
The spatial q tilt is an exact Gaussian with mean translated by qcw,
times `exp[qa |cw|^2/(2delta_x^2)]`. Integrating the original sources
then gives rho(y-qcw), which W9 pays. Since
`|c|/delta_x<=1/epsilon`, the two exponential factors give W12.

For derivatives through order two, the source derivatives differentiate
only these Gaussian means. Their Hermite polynomials, after taking the
q moment and tilting, are bounded by a fixed wider Gaussian times the
stated epsilon power. Its source integral is a widening and translation
of rho, also paid by W9. No derivative of eta(y) is taken.

Finally `|T^a-R^a|<=|T^(q/2)-R^(q/2)|^(2a/q)` on [0,1]. Holder
with exponents q and q/a combines the likelihood moment and W11,
giving exactly the factor `(E/a)^(a/q)` and the normalization
`C0 R_p` in W13. The point source ratio is held fixed when receiver
derivatives are taken, as required.

## 3. Positive Gaussian work

The Gaussian-mark conditional covariance is at least
`R^2 epsilon^2 I/2` because `|c|<=2h` and `L>=2R`. The output weight
rho^(p-1)(y) is unchanged under that conditional calculation; hence
the arbitrary measurable normal remains valid. The point alpha
estimate gives W15. A Gaussian whose variance is widened by at most
a factor two dominates `2^(-d/2)` times the original Gaussian
pointwise. Together with W9, this proves both sides of W16.

The tail error in W17 is bounded source-integrally by
`q C0 R_p P(|W_G|>S epsilon)`. The declared tail threshold makes
this at most `(F_delta/16)R_wide`. The retained-mark error is W13.
The two thresholds W18 then give the factor F_delta/4 at receivers
and pay the sending value `int d_p dmu=pD_p`. This proves W19
with the stated positive constant.

## 4. Negative parts before variable-row multiplication

Pointwise nonnegativity of d_p gives W20 with no source-receiver
exchange. The point-alpha comparison in W21 has the correct sign:
at each of the two receivers replace the scalar profile by its
maximum A(0), then subtract the unchanged sending value. The result
is `-a F_delta delta_w^2 A_p`; therefore its adverse part involves
the POSITIVE spatial second difference of A_p.

The absolute spatial Gaussian Hessian is bounded by a widened Gaussian
times `C c^2/delta_x^2`. Integrate the second-derivative formula along
the segment between the opposite marks, then apply W9 at each
intermediate translation. This proves the source-integrated positive
part bound W21. Its sign was not discarded using a merely signed
integral.

The beta and H terms are positive convolutions of the same source
Gaussian kernel. The product Gaussian has precision at most
`2|w|^2/epsilon^2`, so its paired lower comparison gives their
stated semiconvexity estimate. Combining it with W7 and the derivative
version of W13 yields W22. The inner ball uses this quadratic bound;
every exterior mark uses W20. This checks W23 with the full tail.

For W24, the three positive-convolution terms sum to
`d_p+c_a A_p`. Apply the Gaussian lower second-difference bound to
that sum before subtracting `c_a delta_w^2 A_p`. The latter is paid
by W21 on the core and by the source-integrated bound 4R_p outside.
This proves the global affine adverse estimate before multiplying
by the upper original row.

The Gaussian minorization and lower row bound produce the signed
positive Gaussian work; the remainder measure is nonnegative and its
negative contribution is bounded by W23. The choices W25 cost at most
N0/4 for the baseline a, N0/8 for the remaining small core, and N0/8
for the exterior. Here E<=a<=1 implies `E<=(E/a)^(a/q)`, exactly as
needed. W26 and the affine extension W27 therefore establish W8.

## 5. Actual adaptive lower chain rule and moving focus

At a fixed observation scale and positive mass, rho has a uniform
upper bound, and the bounded ratio controls the first variation and
its first two original-velocity derivatives uniformly over all normals.
On output/source compacts, nonzero limiting priors give a positive
denominator minimum. Outside those compacts, the common source-kernel
envelopes dominate the tests. This gives the required uniform-in-normal
continuity under narrow convergence. Fractional density powers cause
no problem: they are locally uniformly continuous and globally bounded
in the places needed; a false global L1 claim for rho^(p-1), p<2,
is not necessary.

For a finite MINIMUM, an endpoint-minimizing index gives a LOWER
increment inequality. The exact segment formula with W5 can therefore
be inserted in the weak finite-jump source, without a Banach-space
measure derivative or convexity assumption. Uniform test continuity
replaces segment tests by current tests, while endpoint activity
compares the current selected deficit with the current minimum.
The AEC same-original-history truncation then applies, including its
paired omitted-core error and moment-free path-difference convergence.
Countable normal-field approximation has the correct decreasing-minimum
direction. This verifies Section 7's actual-law lower ledger.

For `c(t,u)=T0-t+hu`, free flight shifts c by the flight time and its
explicit derivative is -1. Equivalently c+t is constant in the free
frame. The transport cancellation is therefore exact at the VALUE
level, including the adaptive infimum; it requires neither a velocity
moment nor a density-doubling comparison. All current c lie in the
already checked interval [-2h,2h]. This proves W29.

## 6. Conditional normalized consequence and source scope

Assuming the separate W30 bound, differentiate
`z=Dbar_p/(F_delta Rbar_p)` and retain the derivative of Rbar_p.
Since C0/F_delta>=1, the resulting lower inequality is W31. Integration
over the h-long interval yields W32 from nonnegative initial z.
No unweighted global error is inserted in this normalized inequality.

The additional signed source pairs with d_p, and the reference density
power pairs with pA_p. Quotient differentiation gives W34 with both
terms. Positivity of d_p helps an unnormalized injected deficit but
does not remove the reference-mass charge. The displayed source bound
still carries A_p and its possible inverse spatial scale. These
limitations, and the continuing noisy-forecast conditioning, remain
essential in any subsequent spatial communication argument.
