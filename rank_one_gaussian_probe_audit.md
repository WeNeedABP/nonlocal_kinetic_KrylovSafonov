# Audit of the rank-one Gaussian probe

**CANDIDATE_VERSION:** Complete `rank_one_gaussian_probe.md`,
ROG0.1 and ROG1–ROG4, corrected frozen Git blob
`c27b73d6a123b85cdb4f1ffd6ca8be27e54f559f`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Written separate-worker review
by `proof_route` on 2026-10-24. The candidate was authored by
`theorem_interface`; root supplied the proposed variational mechanism
and the requested delicate interfaces. The reviewer read the complete
candidate and its BP/GLP dependencies and reconstructed the estimates,
matrix algebra, and entropy normalization. This was a shared-context
review, not a blind review. A requested child subcheck could not be
started because the agent-thread limit was reached; no second-reader
claim is made for this report. The reviewer identified an overbroad
general-slope sentence in the initial frozen version
`1046b88350e6985cbafa26bec47a02a24970c60e`; the author restricted it
to positive slopes tending to zero before this final verdict. No
formal verification is claimed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Dimension one, 1<sigma<2,
beta=2-sigma, finite prior mass 0<=M<=1, the BP positive-potential
coefficient bounds, fixed positive m,c,kappa, and 0<theta<2.
ROG1 uses the stipulated bounded original velocity support. ROG2
does not require that support. ROG4 also uses bounded original
position support, to ensure finite fixed-h entropies. The reviewed
conclusions are the directional and vertical relative-Fisher bounds,
directional Fisher-deficit identity, explicit matrix obstruction, and
renormalized entropy comparison. No physical-time mixed-flux estimate,
projected-occupation bound, or target Hölder result is obtained.

**VERDICT: NO_GAP_FOUND** in the corrected frozen scope.

**ISSUES:** The initial general-slope paragraph did not distinguish
positive and negative slopes. The fixed Gaussian contributes -m r,
which is unfavorable for r>0 and favorable for r<0. The corrected
candidate explicitly restricts that obstruction to small positive
slopes and makes no negative-slope claim. The original family r=h>0
and all its formulas were unaffected. No other material issue was
found.

## 1. Finite-measure potential and latent representation

The exact coefficient/KL input is `gaussian_label_potential.md`,
`f9c03c8dd16c92e0b824d567f5297c0e6100ab10`, GLP1, with BP1–BP2
from `bessel_potential_bridge.md`,
`ec1a7315d199f68aac831d57d81caf6d6eebdcc7`. These files were read.

The Bessel increment W_beta is independent of the original prior,
is centered, and has second moment beta. The Q latent coefficient
is evaluated at `a(X0,V0+W_beta)`, after that increment and before
the fixed Gaussian. This is the correct evaluation point for
`G_m(a J_beta mu)`. Its bound between ell and U gives Q mass between
ell M and U M. Comparing the two joint latent measures before
observation gives generalized KL at most

\[
 M\left[\max_{\ell\le a\le U}(a\log a-a+1)
                  +\frac{U\beta}{2m}\right].
\]

The Gaussian likelihood contribution is `a W_beta^2/(2m)`.
Marginalization and subsequent common convolution contract this
finite-measure divergence. Mass equality is nowhere needed. Likewise
the symmetric-Gaussian ratio and the Bessel second moment give
`Q>=ell exp(-beta/(2m))P` as positive measures. The lower bound is
constant in h and does not provide an upper bound for Q/P.

For the new S_h, add its independent vertical Gaussian before its
independent Gaussian along (-h,1). In the coordinates `y=x+h v`,
the latter noise leaves y unchanged. Thus the latent pair is exactly

\[
 W=V_0+Z_m+Z_{2\kappa h},\qquad y=X_0+hW
\]

for P, with the additional Bessel increment and the stated bounded
weight for Q. The final observation is `(y,W+Z_(2A))`.
The coordinate Jacobian is one, and differentiation in the observed
velocity holding y fixed is `D_h=partial_v-h partial_x`.
For nonzero M, the existing fixed vertical Gaussian makes the y
marginal absolutely continuous, and the final observation has a
positive full density. Conditional means are normalized probability
conditionals of each finite measure. Differentiating the Gaussian
observation therefore gives exactly

\[
 D_h\log(q_h/p_h)
   =\frac{\mathbb E_Q[W\mid y,v]
                  -\mathbb E_P[W\mid y,v]}{2A}.
\]

If M=0, both measures vanish and all integrated assertions have the
trivial zero interpretation; conditional values on zero-mass sets
can be ignored.

## 2. Generalized KL pays the cross-law latent moment

Bounded V0 and the fixed Gaussian variances give
`integral exp(tau W^2)dP_lat<=C M` for one sufficiently small tau>0
uniform in 0<h<=1. The Q latent second moment is at most C M by
the bounded coefficient weight, bounded V0, the Bessel variance, and
the two Gaussian variances. An exponential Bessel moment is not
required.

Put `g=E_P[W^2|y,v]`. Conditional Jensen yields
`integral p_h exp(tau g)<=C M`. For b>=0,

\[
 bu\le b\log b-b+1+e^u-1.
\]

Taking b=q_h/p_h and u=tau g, then integrating against p_h, gives

\[
 \tau\int q_h g
 \le D(q_h\mid p_h)+\int p_h(e^{\tau g}-1)
 \le (K+C)M.
\]

This is exactly where generalized KL, rather than probability KL
with an unstated renormalization, is needed. The mass correction
terms are included in the displayed divergence. Jensen in the Q
conditional mean and in the P conditional mean now bounds the
squared score difference by C M/A^2. Consequently

\[
 \frac{-A'(h)}{A(h)^2}
   =\frac{2-\theta}{c}h^{1-\theta}
\]

is integrable at zero precisely in the stated range theta<2. This
proves the finite budget ROG1.4, with constants allowed to depend
on the already fixed smoothing parameters and latent moment bounds.

For the single P law, its score is
`-E[Z_(2A)|y,v]/(2A)`. The conditional variance identity for that
Gaussian noise gives

\[
 \frac{M}{2A}-\int\frac{|D_hp_h|^2}{p_h}
 =\frac1{4A^2}\int p_h\operatorname{Var}_P(W\mid y,v).
\]

Indeed, the posterior variance of Z_(2A) equals that of W at a fixed
observation. The right side is nonnegative and bounded by C M/A^2.
This confirms both the coefficient and the direction in ROG1.5.
It is not a formula for the ordinary vertical Fisher information.

## 3. The separate vertical relative-Fisher estimate

For a common vertical Gaussian of variance m, the score of p is
`E[-Z/m|x,v]`. Convexity of the exponential of a square gives, for
0<gamma<1/2,

\[
 \int p\exp(\gamma m|\partial_v\log p|^2)
 \le P_0(\mathbb R^2)\,\mathbb E e^{\gamma Z^2/m}.
\]

Generalized-KL Young bounds the p-score squared integrated against
q by
`[D(q|p)+C P0(total)]/(gamma m)`. Conditional Jensen also gives
`integral q|partial_v log q|^2<=Q0(total)/m`. Applying the elementary
squared-difference bound proves ROG2.1 with a numerical multiple of
1/m. Singular spatial marginals can first receive the additional
common full smoothing stated in the candidate; in the actual
application S_h supplies this smoothing. The fixed vertical G_m
commutes with every translation convolution, so after S_h it remains
an independent Gaussian observation. KL contracts and the masses
are unchanged. This proves ROG2.2 uniformly in h, without a bound
on the unsmoothed original velocity support.

## 4. Exact matrices and the sign of the obstruction

Differentiating the multiplier exponent gives

\[
 B_h=A'D_h^2-2A D_h\partial_x+\kappa\partial_{vv}.
\]

In (x,v) matrix coordinates this is

\[
 \begin{pmatrix}
 A'h^2+2Ah&-A'h-A\\
 -A'h-A&A'+\kappa
 \end{pmatrix}.
\]

The common observation exponent, including fixed variance m, is
`A(eta-h xi)^2+(kappa h+m/2)eta^2`. Its transport commutator has
matrix

\[
 \begin{pmatrix}
 2Ah&-A-\kappa h-m/2\\
 -A-\kappa h-m/2&0
 \end{pmatrix}.
\]

Subtracting B_h and adding the positive-potential vertical
coefficient d_h=b_h/beta gives exactly ROG3.2. Testing on
`n=(1,h)` annihilates the full rank-one term `(-A')(-h,1)(-h,1)^T`
and leaves

\[
 (d_h-3\kappa)h^2-mh.
\]

Thus pointwise positive semidefiniteness requires
`d_h>=m/h+3kappa`; a fixed positive lower bound for d_h cannot
ensure it. In particular a large xx entry of the rank-one term
cannot be used while discarding its off-diagonal entry. The relative
Fisher bounds established earlier do not assign a favorable sign to
the remaining cross quadratic form.

There is also an allowed static witness to failure of a universal
matrix positivity assertion: take mu to be a unit atom at (0,0) and
a to be a positive constant in [ell,U]. In (y,v) coordinates,
W=y/h is fixed by y for both latent laws. At y=0,

\[
 b_h=a\frac{(J_\beta*G_{m+2\kappa h})(0)}
                    {G_{m+2\kappa h}(0)}\le a,
\]

because the centered Gaussian is maximized at zero. Hence d_h is
bounded there and the displayed null-direction form is negative
for small h. This witness is a static admissible prior/coefficient
pair for the smoothing calculation; it is not a proposed actual
forward solution or a counterexample to the target.

For a general direction (-r(h),1), both its rank-one derivative
term and its direction-derivative term vanish quadratically on
`(1,r(h))`; the corresponding transport part does so as well.
The fixed Gaussian contributes -m r(h), while the local collision
contributes d_h r(h)^2. This is an obstruction when r(h)>0 tends
to zero. The correction explicitly excludes negative slopes, where
the fixed Gaussian term has the opposite sign.

## 5. Entropy normalization for arbitrary finite mass

With the stated bounded x and v support, p_h and the y marginal
rho_h have finite entropy for each fixed h>0: they are nondegenerate
Gaussian mixtures of bounded shifts. Conditional on y, the observed
velocity is W+N(0,2A), with an ordinary normalized conditional law.
The entropy decomposition is

\[
 \operatorname{Ent}(p_h)
 =\operatorname{Ent}(\rho_h)
     -\int \rho_h(y)\,\mathsf h(W+N(0,2A)\mid y)\,dy,
\]

where mathsf h is the usual differential entropy of a probability
conditional. Adding `(M/2)log(4 pi e A)` subtracts exactly the
Gaussian conditional entropy, multiplied by the total mass M.
There is no omitted M log M term: both Ent(p_h) and Ent(rho_h)
already contain the same M log M contribution.

Independent Gaussian addition has conditional entropy at least that
of its Gaussian noise, either by conditional mutual information or
entropy concavity. The maximum-entropy inequality at fixed variance
gives the upper excess

\[
 0\le\mathsf h(W+N(0,2A)\mid y)
                -\tfrac12\log(4\pi e A)
 \le\tfrac12\log\left(1+
                  \frac{\operatorname{Var}(W\mid y)}{2A}\right).
\]

Integrating against rho_h and using log(1+u)<=u bounds that excess
by `(4A)^(-1) integral W^2 dP_lat<=C M/A`. This proves both signs
and the exact mass factor in ROG4.1, including M<1 and cases where
the Gaussian differential entropy itself is negative. The zero-mass
case is again trivial under 0 log 0=0.

Finally, rho_h is the law of
`X0+h(V0+Z_m+Z_(2kappa h))`, which converges weakly to the original
spatial marginal. The uniform moment bounds make the added term
converge to zero in probability. ROG4 correctly treats a uniform
bound on the renormalized entropy as an additional unproved input;
the entropy identity does not supply that bound or remove the
spatial matrix obstruction.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** The cross-law conditional second
moment in ROG1 is paid by generalized finite-mass KL and the P-law
Gaussian exponential moment, without an exponential Bessel moment
or bounded q/p. The entropy comparison uses normalized conditional
probabilities while retaining the common total mass in the outer
entropy. Both interfaces have the stated constants and signs.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The lower/upper potential coefficient
bounds, correct latent coefficient evaluation, unequal finite masses,
support assumptions, Gaussian variance conventions, and positive-slope
qualification were all retained. The procedure hash remains
`64805277286a091ae28f0cbea6b485e5fb8ce8d3`; SUMMARY-first recovery was
used. No claim is made that these instantaneous identities control
the unresolved signed physical-time flux or solve the full target.
