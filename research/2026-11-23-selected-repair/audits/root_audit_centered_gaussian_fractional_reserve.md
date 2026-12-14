# Audit of the centered Gaussian fractional reserve

Date: 23 November 2026 UTC. Reviewer: `/root`.
Source: GGR37, `../notes/potential_centered_gaussian_feature_fractional_reserve.md`,
Git blob `fe0bb1b966915d4aeee36a0d33b59610b4269430`.
Verdict: **PASS in the stated centered Gaussian prior/feature class.**
This is a finite-parameter auxiliary theorem, not a general-prior or
native selected-current theorem.

I read the complete source and independently reconstructed the Gaussian
integrations, noncommuting matrix inequalities, full stable integral and
broad-Gaussian bound. GBF's exact relaxed current and its scope had already
been independently audited at `0679d6fd79ca4ca02fbd9bacde227825ab75d37c`.

## Actual source and Gaussian formulas

Domination nu<=mu implies the stated covariance order and a sufficiently
small Gaussian mass ratio. The actual density ratio after observation is
`R=C exp(-y^T G y/2)`, with `G=W^(-1)-V^(-1)>=0`. Its p-tilted
output covariance is M. Direct differentiation gives the Fisher formula
G3. The inequality `M^(-1)>=pG` implies `p G M G<=G` by congruence
and approximation when G is singular; no simultaneous diagonalization is
needed. The final bound uses `L^T L=kappa^2 I_d`.

Convolving `f^(2-m)=C^(p-1)exp(y^T(1-p)G y/2)` gives G5 with
the displayed determinant and H. The source weighting B nu has covariance
S and mass I by the exact source/output identity. Completing the Gaussian
square in each translated expression then gives exactly A and E in G6.
Thus G7 is the literal relaxed current, not a guessed Gaussian surrogate.

Its nonnegativity and zero value at h=0 imply G8 by taking the Hessian.
The stronger Young-square term from GBF has second-order coefficient
`(1-p)p^2 I G M G/4`; comparison with `I D/2` gives G9 and G10.
All integrals in this step are finite for the displayed Gaussian class.

## Noncommuting covariance estimate

From `G<=(I+Omega)^(-1)`, the order-reversing inverse gives
`H<=(1-p)(Omega+pI)^(-1)`. Hence the nonzero spectrum of
`H^(1/2)Omega H^(1/2)` lies below 1-p. The exact resolvent identity
in G12 is valid without commuting H and Omega: it follows by writing
S through `Omega^(1/2)(I-Omega^(1/2)H Omega^(1/2))^(-1)Omega^(1/2)`.

Substitution into `E=epsilon H-epsilon^2 HSH` gives
`E>=pH/(2-p)^2>=p(1-p)G/(2-p)^2`. The simpler constant `3p/16`
is valid on p<=1/4. This also verifies the positivity and finiteness
of S used earlier.

## Every stable mark and the fractional reserve

The characteristic-function representation G14 is correct by positive
Fubini and the stable normalization. It proves both Loewner monotonicity
and degree-beta homogeneity. Rewriting G7 as the combined difference of
two finite `1-exp` integrals yields G15. Since `A_L<=E_L/r`, its
lower bound is exactly
`I(2-p)[1-r^(1-beta)]T_beta(E_L)`.

The factor remains positive for every fixed sigma<2. The spherical
estimate G17 uses only eigenvalues in `[0,kappa^2]`, and its trace
constant is `E|Z_d|^sigma/d`. Combining G3 and G13 proves G18 with
the stated explicit coefficient. No small-mark truncation, tail removal,
or comparison of separately infinite Euler tails occurs.

## Broad Gaussian bound

For a mark covariance `tI_d`, Gaussian integration yields the two
determinants in G20. If the E determinant factor is small, the current
is at least I/2; G3 then gives `V_L/(2d kappa^2)`.

In the other case, `Phi(E_L)>1/4` implies every eigenvalue of
`I+tE_L` is at most 16. The function Phi is convex as the exponential
of the convex negative half log determinant; thus F=1-Phi is concave.
Along the ordered segment from rA_L to E_L, its derivative is at least
`t tr(E_L-rA_L)/128`. Matrix order suffices for the trace bound and
requires no commutation. G10 then gives `b V_L/(256 kappa^2)`,
which verifies the uniform minimum constant in G19.

## Scope retained

The result is uniform in p<=1/4, masses and arbitrary noncommuting
centered Gaussian covariances satisfying actual feature domination.
It is not an extremizer reduction for arbitrary mixtures. Centeredness
is used in the exact two-exponential formula; shifted feature means
require additional terms. The true receiving field has the nonnegative
surplus from GMS, but the source-dependent residual row still needs its
actual optimization and material-price allocation. The original target's
proved parameter range is not enlarged by this auxiliary theorem.
