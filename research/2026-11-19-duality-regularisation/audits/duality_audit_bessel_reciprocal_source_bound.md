# Independent audit: logarithmic reciprocal Bessel source bound

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/root_bessel_reciprocal_source_bound.md`, Git blob
`16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`.

Verdict: **NO_GAP_FOUND in the stated auxiliary theorem and common-source
estimate.** The review covers the singular, logarithmic, and bounded
Bessel-kernel cases, arbitrary finite positive priors, the kinetic
disintegration, and the exact common-source first variation. Physical
coercivity and the target theorem remain open.

## 1. Reciprocal-kernel estimate

For `K=Psi_1`, its Gaussian--Gamma representation is proportional to

    integral_0^infinity q^(b-1-d/2)
                        exp(-q-|w|^2/(2q)) dq.

Splitting at the stated scales gives the three small-radius regimes:
`R^(2b-d)` when `2b<d`, `1+log(1/R)` when `2b=d`, and a positive finite
limit when `2b>d`. The tail is exponential after absorbing a fixed
polynomial. Radial monotonicity follows directly from each Gaussian
component. Thus `K(R)/K(6R)` stays bounded for `0<R<=1`, including the
part of that interval for which `6R>1`, where continuity and strict
positivity on a compact annulus suffice.

The innermost ball costs at most `C0` by the assumed reciprocal bound
`r<=C0/M(epsilon)`. On a dyadic annulus, the denominator at every
point dominates `K(6R)` times the total prior mass in the larger ball.
Integrating the numerator over the annulus gives exactly the bounded
ratio in (K6). If that larger-ball mass is zero, the numerator is zero
on the annulus. There are only logarithmically many such annuli.

For the far field, each small cube has diameter at most one quarter.
Hence `g(w)>=K(1) integral_Q f` on the cube, and its total `f/g` mass
is at most `1/K(1)`. Cubes meeting the unit sphere are uniformly finite
in number; the remaining cube suprema of `K` have a uniformly summable
exponential tail. This proves the global uniform bound in (K2).

No false power-kernel formula is used in the cases `2b>=d`. In fact the
bounded-kernel case admits some stronger local estimates, but the stated
logarithmic estimate is sufficient and valid in all three regimes.

## 2. Gaussian smoothing and the small-ball comparison

For each positive mixing variance `q`, enlarging the Gaussian covariance
from `epsilon^2 I` to `(epsilon^2+q)I` gives the pointwise factor
`(1+q/epsilon^2)^(-d/2)`. Its mixture is the exact lower comparison
factor `R(epsilon)`.

The probability that the same Gaussian component lies in the
`epsilon` ball is at most a dimensional constant times that determinant
factor. Integrating in the same Gamma mixture therefore proves
`M(epsilon)<=C_d R(epsilon)`, in the required direction. Consequently
`f/(K*f)<=C_d/M(epsilon)` uniformly over every finite nonzero prior.
This sharper comparison is essential when `2b>=d`; the coarser
`epsilon^(-2b)` estimate would not supply the innermost-ball bound there.

The `m` rescaling is consistent: the dimensionless smoothing width is
`sqrt(m) epsilon`. The quotient is invariant under amplitude changes
and transforms correctly under this spatial rescaling.

## 3. Kinetic covariance and arbitrary priors

At each fixed `x`, disintegrating a Gaussian component of `S_h mu`
leaves conditional velocity covariance `(h^p/2)I`. Its conditional
means may depend on the original point and on `x`; they form a finite
positive mixing measure because the Gaussian spatial marginal is
bounded and the original total mass is finite. The argument needs no
moment or density of the original prior.

Applying the scalar reciprocal estimate to this conditional mixture
gives (K13)--(K14), uniformly in `x`. The stated small-scale restriction
on `mh^p` avoids a negative logarithmic right side. Only fixed-parameter
constants enter; no original derivative or concentration constant is
hidden in this step.

## 4. Exact first variation and source charge

For the perspective `P_q(f,g)=f^q g^(1-q)`, the two derivatives are

    partial_f P_q = q r^(q-1),
    partial_g P_q = -(q-1)r^q.

A perturbation of the original measure by `S` changes the pair by
`(S_h S, Psi_m*S_h S)`. Moving both convolutions onto the test gives
exactly (K15), including the sign and coefficient of its second term.
Treating the two source components independently would lose this
essential common-source structure.

The critical prefactor cancels the power of the ratio supremum:

    h^(pb(q-1)) ||r||_infinity^(q-1)
       <= C m^(-b(q-1)).

Retaining one ratio inside the Bessel convolution then gives

    h^(pb(q-1)) Psi_m*(r^q)
       <= C m^(-b(q-1)) Psi_m*r,

which is logarithmically bounded by the reciprocal theorem. The outer
Gaussian convolution is a probability kernel. Thus the resulting
original-measure test is bounded as asserted in (K18), and pairing it
against any finite signed source has the total-variation bound (K19).
The elementary integral of `1+|log h|` on `(0,H)` gives (K20) in the
stated small-scale range.

For a direction that does not stay in the positive cone, `DF_h(mu)[S]`
means the bounded linear test supplied by (K15), rather than a claimed
two-sided variation through negative measures. For admissible positive
interpolation segments it is the genuine derivative. Along such a
segment the ratio bounds are uniform, and the perspective is finite;
differentiation can be justified by dominated convergence at fixed `h`.
Integrating the derivative gives (K21), including the zero-prior
endpoint by positive homogeneity and continuity.

If a spacetime source has atoms that jump the physical measure, a
nonlinear chain rule also has its finite jump increments. Those
increments are controlled directly by the proved total-variation
stability (K21); they need not be represented by a derivative at the
zero measure or by a missing pointwise time derivative. The source
estimate is therefore usable for true entrance and exit measures,
provided their action on the pair is the common one specified above.

## 5. Surviving scope

At `p=2/sigma`, the source estimate is logarithmically integrable for
every `0<sigma<2`. This removes the indicated restriction from the
crude separate-component estimate. It does not control the physical
matrix-flux terms, convert a `mu_h`-weighted Fisher estimate into a
`g_h`-weighted one, or discard the derivative and boundary face of the
critical auxiliary weight. Those remain separate obligations.
