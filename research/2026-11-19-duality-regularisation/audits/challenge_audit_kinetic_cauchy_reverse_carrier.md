# Independent audit: kinetic Cauchy reverse-carrier budget

Date: 19 November 2026 UTC. Reviewer: `/root/regularisation_challenge`.

CANDIDATE_VERSION: `../notes/duality_kinetic_cauchy_reverse_carrier_budget.md`,
Git blob `4a9168ad1eb25196cc028315b507eab448b079a3`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate and
reconstructed its Levy decomposition, polynomial density lower bound,
all-prior entropy contraction, auxiliary dissipation, integration by
parts in the slope parameter, and both Gaussian matrices. Reread the
exact Gaussian covariance and obstruction formulas in
`duality_relative_fisher_carrier_obstruction.md`, blob
`669138f08cfec423d9d9f3421389d2abe2863165`, and the relevant complete
commutator formulas in my earlier physical ledger
`2386d17c4a931a736fd75f2d10c7897ff1158a12`. The new kernel argument is
self-contained; no unproved sharp kinetic heat-kernel profile is used.

SCOPE_CHECKED_AND_NOT_CHECKED: C1--C19, including the all-finite-prior
reverse entropy bound, the Gaussian reverse-Fisher budget with every
strictly positive auxiliary power, and the physical-plus-auxiliary
convolution identities. No source test, physical coefficient coercivity,
fine auxiliary boundary, unsmoothed density, or target conclusion is
deduced by this audit.

VERDICT: **NO_GAP_FOUND in this scope.** Mathematical review, not formal
verification.

## 1. Positive evolution and exact anisotropic scaling

Each `|eta+s xi|` is a symmetric Levy exponent on phase space. Its
positive s mixture therefore defines a probability convolution, and
differentiation of the upper integration endpoint gives C2 with the
positive Markov generator `h^(a-1)L_h`. Its sign is the negative Fourier
symbol, not a positive multiplier. Adding an increasing Gaussian
covariance gives the common evolution C4 for both f and g.

The substitution s=hu gives

    F_h(xi,eta)=h^a int_0^1 u^(a-1)|eta+h u xi|du
              =F_1(h^(a+1)xi,h^a eta).

This proves the scaling map in C5. For natural Gaussian exponent
`p=2/sigma`, the choice `a>=p/2` makes its core no wider than the
Gaussian in both coordinates when h<=1. Its polynomial tails are still
present and essential.

## 2. The two finite components really yield a full phase lower density

The integrated exponent is continuous, homogeneous of degree one and
strictly positive on the phase unit sphere. Its exponential consequently
has every polynomial frequency moment, so Fourier inversion gives a
bounded smooth density.

Choose two slope intervals strictly inside (0,1), separated by a fixed
distance. On them, `s^(a-1)` has a positive lower bound. The normalized
finite Cauchy density q(w) is bounded above by a constant times the
stable Levy density at every nonzero w, including near zero. Hence the
two finite pushforward measures in the candidate can be subtracted from
the original Levy measure while leaving a positive symmetric measure.
The two compound-Poisson components are independent of that remainder.

The event of exactly one jump from each component has fixed positive
probability. At fixed slopes the map from (w_1,w_2) to (x,v) has
determinant `(s_1-s_2)^d`; its inverse and Jacobian are the displayed
ones. Uniform separation of the slopes implies
`|w_1|+|w_2|<=C|(x,v)|`. The product of their densities is therefore
bounded below by `c(1+|(x,v)|)^(-2d-2)`, uniformly in the slopes.
The remainder is a probability law, so a fixed ball contains at least
half its mass. Convolution over that ball preserves the polynomial
lower bound. Neither extracted jump was required to be a large jump;
the finite density is legitimately dominated at all marks.

The phase Levy tail is `O(R^(-1))`; the second moment below radius R is
`O(R)`. Splitting the original symmetric Levy process at radius R and
using the small-jump martingale inequality gives `P(|Z|>R)<=C/R`.
It proves the logarithmic moment and every positive moment below one.
Together with bounded density and the polynomial lower bound, it also
proves finite ordinary entropy of this particular kernel. No moment of
the later prior has been introduced.

## 3. Translation entropy and arbitrary original priors

After translating its integration variable, the kernel relative entropy
is bounded above using only `log k<=log||k||_infinity` and
`-log k(z+e)<=C+N log(1+|z+e|)`. The logarithmic triangle inequality and
the kernel logarithmic moment prove C7. Scaling gives C8, with a vertical
translation divided by h^a and no additional spatial translation.

Normalize the arbitrary finite prior by its mass. Convolving both
translated kernels with the same Gaussian/prior probability decreases
relative entropy. Convexity in the first argument then averages the
result over the independent Bessel mark. Its first moment is at most
`sqrt(db/m)`, so Jensen gives C9. Thus relative entropy is finite even
when the individual observed densities have infinite negative ordinary
entropy due to heavy prior tails. Only the kernel's ordinary entropy was
used in the preceding proof.

## 4. The common evolution pays the stated carrier

The perspective Hessian of `g log(g/f)-g+f` is exactly
`g|grad log(g/f)|_B^2`. Symmetric jump pairing gives the nonnegative
monotonicity pairing in C10 with its factor one half. This proves the
identity at smooth levels where the integrations converge.

Here is one detailed justification of the integrated inequality at
arbitrary finite priors. On a compact positive auxiliary interval, mix
both components with the SAME reference `(f+g)/2`, with mixing parameter
delta>0. Their ratio is then bounded above and below, their masses stay
equal, and joint convexity bounds the regularized entropy by the original
finite entropy. All these mixtures follow the same common evolution.
Positive Gaussian smoothing gives L1 first and second derivatives on
the fixed interval. The bounded-ratio entropy chain rule is therefore
legitimate. First pair on a finite jump annulus; omitted Cauchy cores
contribute at most `C_delta r` through the L1 second derivatives, and
the outer tails are integrable. Remove the annuli, then the common
mixture regularization, retaining nonnegative Gaussian and jump
dissipations by Fatou. The initial entropy boundary is controlled by C9.
This proves the integrated form of C11 with no prior moment assumption.

For a positive power theta, integrating `-dD_rev` against h^theta gives
the lower boundary `epsilon^theta D_rev(epsilon)`, the nonpositive upper
boundary, and `theta int h^(theta-1)D_rev`. C9 makes the lower boundary
vanish. The two elementary integrals of one and `log(H/h)` give exactly
C12, including the term `Na/theta`. This argument pays the full g carrier
directly. It does not change a carrier in the older Gaussian-only bound.

The strict condition theta>0 is material. C9 allows a logarithmic
divergence at zero, so it does not provide an unweighted zero-age Fisher
budget.

## 5. Commutator signs and endpoint in the slope integration

With the stated Fourier convention, `v.grad_x` becomes
`-xi.grad_eta`. Commuting it with `exp(-F_h)` therefore gives the symbol
`+xi.grad_eta F_h`. Along s, this is the derivative of
`|eta+s xi|`, integrated with weight `s^(a-1)`. For a>1, integration by
parts gives

    h^(a-1)|eta+h xi|-(a-1)int_0^h s^(a-2)|eta+s xi|ds.

Since L_s has the NEGATIVE of the absolute-value symbol, this is exactly
C14. When a=1 the lower endpoint survives and gives C15, including L_0.
Adding the auxiliary endpoint generator leaves the positive mixture of
Markov generators in C16. Its contribution to any common convex pair
entropy is nonpositive. No physical-minus-auxiliary cancellation has
been substituted.

The slope derivative exists almost everywhere and is bounded; zeros of
the absolute value do not invalidate this one-dimensional integration
by parts. Constant-coefficient Gaussian and Cauchy convolutions commute,
so their two physical commutators and two auxiliary generators add
exactly as in C17.

## 6. Both Gaussian matrices and the remaining scope

For the old covariance
`[[2h^(p+2),-h^(p+1)],[-h^(p+1),h^p]]`, adding its derivative divided by
two to the physical commutator gives precisely C18. Its coordinate
determinant is `(p^2+2p-4)h^(2p)/4`, which is negative at p=1. The
candidate correctly does not assume positivity for the whole range.

For the diagonal covariance, the physical commutator is only
`-h^p D_x.D_v`. Adding the positive diagonal auxiliary generator gives
C19, with determinant `[p(p+2)-1]h^(2p)/4>0` for p>=1. The auxiliary
Gaussian matrix itself is also positive. Thus this alternative supplies
the claimed common positive Gaussian sector without altering C9--C12.

The additional Bessel observation still has its own physical transport
commutator when its equation is written separately. C17 is an identity
for the original observed mass, and the candidate does not replace its
rough physical flux by a common diffusion on both pair members. It also
does not bound the reverse-perspective common-source test, which contains
an unbounded ratio in general. These are explicit physical obligations.

ISSUES: no material issue found. The result changes the observer and
keeps its positive auxiliary Levy generator, so it does not contradict
the exact Gaussian-only carrier obstruction. The strict auxiliary power
and the physical fine boundary remain indispensable in any application.
