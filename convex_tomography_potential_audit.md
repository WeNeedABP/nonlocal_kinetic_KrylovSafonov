# Review of the convex tomography and focused Riesz budgets

Reviewer: theorem-interface worker, 2026-10-24. Verdict:
**NO_GAP_FOUND for CTP1--CTP5 in their stated actual-law scope.**
Frozen source `convex_tomography_potential.md` has blob
`b6b9e0c47e52438fc4a7d8e8c252fc383c256300`.

The complete source was read and all constants, identities and
limiting arguments reconstructed. Provenance: the author proposed
the joint convex potential; the reviewer suggested the two-copy
quadratic extension, which the author then proved. This is a
separate-worker shared-discussion audit, not a fresh-context
independent discovery or a formal verification.

The law is explicitly un-killed, one-dimensional, with order
1<sigma<2 and finite initial first moments. Upper stable bounds and
the compensated small-jump construction give finite first moments
on bounded horizons. No velocity second moment is inserted. In
particular the hh Hessian measure is locally finite after integrating
over (h,y): the interval in h hitting a bounded y window has length
at most a constant divided by |v|, cancelling one power of v.
The displayed matrix Hessian is positive semidefinite pointwise as
a matrix-valued measure. Its determinant formula is restricted to
points where the indicated densities and conditional moments exist.

For the absolute-value potential the centered increment is
`2(|hw|-|r|)_+`. The target's first-difference generator therefore
has production `int (|hw|-|r|)_+ K dw`. Direct integration against
the lower and upper stable kernels gives exactly the factors
`2lambda/[sigma(sigma-1)]` and
`2Lambda/[sigma(sigma-1)]`. The potential exponent 1-sigma lies in
(-1,0), ensuring its local integrability in y uniformly over the
source point. Compact convex mollifications of absolute value have
bounded first derivatives; small jumps are controlled by their
second derivatives and large jumps by the finite first tail moment.
These facts justify the distributional equation and its sign
without evaluating an infinite generator at a cusp.

On a focus characteristic `h=T_*-t`, exact kinetic transport leaves
the weighted velocity martingale `dY=h dV`. Splitting jumps at a
threshold in |hw| gives both the large-jump compensator bound and
the small-jump quadratic-variation bound with the scale
`Lambda int |h|^sigma`. Evenness cancels the removed compensator
drift. Integrating the resulting tail bound is valid precisely for
sigma>1 and gives the stated power 1/sigma. Convex mollification
and lower semicontinuity then justify the all-y integrated potential
bound. This is a bound along an actual focus line, not a restriction
of an arbitrary spacetime distribution to a curve.

For the two independent copies, the second copy's reversed
increment rate is still even. The joint-filtration rate of their
velocity difference is therefore bounded below by 2lambda and
above by 2Lambda. Simultaneous jumps have zero probability in the
independent Poisson constructions. Applying the same convex
mollification argument gives the lower constant
`4lambda/[sigma(sigma-1)]` in CTP5.1. The endpoint difference is
bounded above by the first moment of the martingale increment,
so neither its bound nor CTP5.2 depends on the size of the initial
first moments. Those moments only justify the endpoint quantities.
Independence identifies the quadratic expectation with the pair
integral of the common marginal.

The Gaussian-mixture Fourier computation in CTP5.3 was checked
with the stated unnormalized forward transform and inverse factor
1/(2 pi). It yields exactly
`2^(-alpha) Gamma((1-alpha)/2)/(sqrt(pi) Gamma(alpha/2))`.
All exchanges use nonnegative integrals and remain valid for
singular measures and infinite individual energies. The identity
`int(1-U_y^2)=2 E|Y^1-Y^2|` follows from the one-dimensional CDF
formula, including distributions with atoms.

The Bessel comparison paragraph correctly warns that its source
potential needs a first absolute moment, not just finite total
variation. The main argument avoids this source entirely by using
the original full kernel. Its final limitations are essential:
these are weighted potential and negative-Sobolev budgets, and
the Hessians share one convex potential, but no uniform estimate
on arbitrary small sets in the shear-zero projection is proved.
Neither a full projected occupation theorem nor the target Holder
estimate follows from the note as written.

## Addendum: complete CTP6 review

The candidate was subsequently extended by CTP6 only and frozen at
`d1133b95a39f3f5671b69f4883e905dd08d1b34f`. Removing the appended
section and its separating blank line reconstructs the earlier
`b6b9e0c47e52438fc4a7d8e8c252fc383c256300` bytes exactly. No earlier
mathematical argument changed. The reviewer read and reconstructed
complete CTP6 after this freeze. **NO_GAP_FOUND for CTP6**, so the
combined review now covers complete CTP1--CTP6 at the new hash.
Provenance: the reviewer suggested the physical convexity identity;
the author supplied the first-moment localization proof. This is
another shared-discussion separate-worker review, not independent
discovery.

The stochastic-integral claim has the needed integrability. A bounded
predictable real multiplier of the centered velocity jump martingale
preserves increment evenness and gives stable upper tail and
truncated quadratic-variation bounds with structural constants
depending on the multiplier bound. The same maximal-tail estimate
therefore gives an integrable running supremum for sigma>1. The
initial velocity only adds its integrable absolute value. These
bounds supply uniform integrability of both stopped H and the
stopped stochastic integral in CTP6.2.

The variable `X_t-a t-b` is continuous and has finite variation on
each compact sample horizon. Hence its smooth composition has no
quadratic covariation with V; the product differential in CTP6.2 is
exact. Its drift is nonnegative. Stopping, taking expectations, and
then using uniform integrability and monotone convergence proves
the displayed expectation identity even when the instantaneous
second-moment integrand is infinite at exceptional times. Integrable
velocity supremum also justifies the first time derivative of the
expected smooth convex function. Its derivative is increasing, so
its restriction along every nonvertical affine line in (t,y) is
convex. Vertical line restrictions are convex directly. Uniform
mollification of absolute value then proves joint convexity of W.

For the tt Hessian measure, choose a smooth convex test with bounded
first derivative and second derivative at least one on any fixed
bounded spatial interval. The same expectation identity bounds
`E int V_t^2 1_(|X_t|<=Y)dt` by the two first-moment endpoints.
Thus the candidate's receiving-space localized second moment is
finite without a global second velocity moment. It dominates the
level-variable mollifications on compact time-space sets and
identifies their distributional limit as the tt entry of CTP6.1.
One transport derivative gives the mixed entry with its negative
sign, and the absolute-value second derivative gives the yy entry.
All three entries are therefore the stated locally finite positive
matrix measure.

This physical-time convexity is restricted to the un-killed centered
martingale law. Neither killing nor signed sources were silently
added. The argument does not permit restricting transport to a
singular component and does not contradict the existing annular
trace example. No quantitative projected density conclusion is
drawn from convexity alone.
