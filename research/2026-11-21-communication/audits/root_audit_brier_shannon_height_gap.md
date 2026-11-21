# Independent audit of BSG36

21 November 2026. Reviewer: `/root`.

**NO_GAP_FOUND in the auxiliary measure/geometry counterexample and
moment criterion.** Source:
`../notes/direct_brier_dini_does_not_imply_shannon_dini.md`, Git blob
`b1d333bcc2712310f5720ec433e47ab725997b53`.
The model is not asserted to be an HSP law or a native PDE failure.

## Explicit example

The masses p_n proportional to 1/(n^2 log^2 n) have finite first
height moment and tail comparable to 1/(N log^2 N). The extended
height fields are lower semicontinuous: their finite sublevels are
finite unions of closed velocity slices; accumulation at zero sends
the opposite colour's height to infinity. The displayed kinetic
distance bounds the logarithmic separation as claimed.

The classifier with radius exp(-tau/2)/2 misclassifies only the
unresolved source tail or a Gaussian displacement of size at least
exp(tau/2)/2. The exact Gaussian tails are retained. On the ball
|y|<=exp(-tau)/2, atoms beyond ceil(tau+log 2) have their entire
rescaled displacement in a fixed ball, giving the matching lower
bound for min-overlap. The finite source masses and Gaussian density
factors are consistent in both directions. Thus Brier overlap is
comparable to 1/(tau log^2 tau), with a finite logarithmic-scale integral.

The homogeneous binary Shannon functional increases in either mass.
Replacing b by the unresolved tail is consequently valid for the
lower bound, and its ratio to a is comparable to the tail mass. This
gives the additional log(1/T) factor. For the upper bound, normalize
the total output mass, exactly two, and apply Jensen to binary entropy
of the smaller posterior. Its mean is O/2. The resulting order
1/(tau log tau) has a divergent logarithmic-scale integral.

## General unbounded rare-error factors

The block construction has source first moment
n_0 T_1+sum L_j T_j=n_0 T_1+sum 1/j^2. This is an exact nonnegative
Tonelli rearrangement; no convergence of a subtracted divergent series
is required. Disjoint scale intervals have length L_j-2>=L_j/2.
Their unresolved tail is T_j within a fixed rescaled Gaussian ball.

For a nonnegative concave binary entropy with zero endpoint values,
the homogeneous perspective is nondecreasing in each input mass.
Concavity at zero, symmetry, and the fixed multiplicative comparison
of small posterior probabilities give the stated c h(T_j) bound.
The choice h(T_j)/T_j>=j^2 therefore makes the total entropy integral
diverge while the height first moment stays finite. This applies even
to arbitrarily slow unbounded entropy/error ratios.

## Additional moment criterion and scope

Weighted layer cake converts a separately assumed receiver
H log(2+H) moment and the stated logarithmic noise moment into an
integral of O(tau)log(2+tau). The binary entropy variational inequality
with a=2log(2+tau) has an integrable residual log(1+exp(-a)). The
extra moment thus suffices for the indicated Shannon bound.

That extra moment is absent from the present general receiver theorem.
The example prevents inferring it, or the Shannon integral, solely
from the finite first-height reservoir and native-type geometric gap.
It does not obstruct an estimate using additional actual native
dynamics or a signed cancellation, and it is not a counterexample to
the repository's exact Hölder target.
