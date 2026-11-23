# Independent review of the nonaffine tail-weight receiving estimate

21 November 2026. Reviewer: `/root`.

Reviewed WNC36, `particle_weibull_nonaffine_original_row_cost.md`,
Git blob `6a6f7d885c48c8fb4185272a5f4b9380f4d5afb9`, using WTA36
`b2871c04fcbef90f07a5fa9b5b36f5c694d55e43` and its matching written
review `a4f6b398bdf8a49065617f3e20dfb8a0f5a1cf98`.
**Verdict: NO_GAP_FOUND in the stated full original-row receiving estimate.**
The complete mathematical sources were read and the rescalings and
expectation bounds below were reconstructed. This does not audit a closing
kinetic copy clock, which the candidate explicitly does not claim.

## Homogeneous perturbation and both scale regimes

For the power pair at source y>0, scaling physical marks by y/|zeta|
produces the exact prefactor |zeta|^sigma y^(q-sigma) and parameter
gamma=c y^(r-1)/|zeta|^r. The even Pucci lower integrand is legitimate
because the same original row weights both orientations. At gamma=0,
WTA's strict choice lambda P_q-Lambda N_q>0 gives a strictly positive
dimension-dependent integral.

Uniformly for 0<=gamma<=1, the normalized numerator near zero is
O(|z|^2+|z|^r). Away from zero its negative part is bounded by two and
its positive part by C(1+|z|)^q. The three strict conditions
r>sigma, 2>sigma, and q<sigma give an integrable common majorant.
Dominated convergence, followed by the Lipschitz property of the scalar
Pucci integrand, proves a positive lower bound on one structural
interval 0<=gamma<=gamma_0. This argument is uniform over all original
measurable rows; it does not differentiate a row or take a nonuniform
pointwise continuity limit of a row family.

For gamma>gamma_0, the second mark scaling (y/c)^(1/r) produces
c^(sigma/r)y^(q-sigma/r). Its dimensionless affine score has size at
most gamma_0^(-1/r). Uniform control of the negative paired integral
on that bounded score set gives the claimed negative bound. The desired
positive term divided by this prefactor is gamma^(-sigma/r), hence
bounded on this regime. Increasing the negative constant proves N6
with both terms present. Zero score and zero curvature cases are covered
by the respective limiting scales, as stated.

## Exact true-height conjugate and signed integrability

The WTA identity expresses the conjugate as kappa(u) times an exponential
average of increments of psi(y)=(y_+^q-1)_+, with y=u^p+E>=1.
The difference between psi and y_+^q is minimized at each such sender.
Its receiving correction is therefore nonnegative even after adding
the nonlinear negative remainder -c|w|^r. Monotonicity of f_H then
permits the stated lower replacement of the log multiplier.

For completeness, the signed power-pair integral can be justified before
using its homogeneous estimates. Choose one small mark radius on which
|zeta.w|+c|w|^r<=1/2. Since y>=1, its negative absolute part is bounded
uniformly in y by C(|w|^2+|w|^r), using q<1. Outside that radius it is
bounded by 2y^q, whose exponential average is finite. The positive part
has at most polynomial growth in y and |w| and q<sigma pays its tail.
The additional threshold correction is nonnegative and can be passed
by Fatou. Thus N11 is not an interchange of two undefined signed terms.

The positive expected power is bounded below by Jensen at the negative
exponent q-sigma, together with kappa(u)>=p u^(p-1). This produces
u^(p(1-sigma)). For the negative term, q-sigma/r can have either sign.
For a nonpositive exponent use monotonicity at u^p; for a positive
exponent use its concavity and the mean-one exponential variable.
Both give the upper factor u^(p(1-sigma/r)) after multiplying the
upper hazard bound. In particular p>r/sigma is allowed and has not
been lost by an incorrect Jensen direction.

## Frozen losses, explicit observers, and actual receivers

For B(z)=integral beta(Y)J(Y-z)dY, normalize beta(Y)J(Y-z) by B(z).
The kernel's lower log remainder, followed by Jensen for the exponential,
gives log[B(z+a)/B(z)]>=grad log B(z).a-C_J|a|^r. The sign in the
gradient comes from Y-z. B need not have a positive uniform lower bound.
For the stated bounded losses its derivatives are justified by the
bounded integrable derivatives of the declared kernels. Passing a
physical mark through a linear map M gives exactly the factors in N16.

The product remainder N17 contains the genuine receiving height H' and
the true linear height tangent. It is bounded below by minimizing over
all allowed nonnegative receiving heights. The original compensated
physical linear term is still paired using the original even row.
This is an inequality on the original law, not an assertion about a
tilted process with row k g'/g.

For Student order m, the logarithmic Hessian is bounded by m and the
logarithmic gradient by C m. Splitting displacement lengths at one
gives the global (r-1)-Holder gradient bound C_r m for every 1<r<2.
The resulting receiving cost has the explicit sublinear factor
m^(sigma/r). Its normalization constant cancels. For the stretched
exponential, the Hessian decays as <z>^(r-2); the local/far segment
split gives the asserted global Holder seminorm. These are bounds on
the same log multiplier, not replacements by a different observation.

Finally, with eta=1-sigma/r in (0,1), the function
w[1+log(1/w)]^eta is concave on (0,1]. Since each actual Euler loss is
between zero and one, its weight w=g beta is at most g. WTA's bound on
u^p and Jensen on the full original probability-kernel base give N20.
The base mass, receiving heights, and observer are unchanged.

## Limit of the conclusion

The source proves the receiving term with explicit powers, including
the promising legal range max(1,sigma)<r<sigma p. A self-similar light-tail
observer still has its actual material derivative. A causal observer
instead has its exact auxiliary jump generator, whose action on a live
height weight creates another mixed term. Neither term is paid merely
by N4 or N20. The favourable original-row score and all these remaining
terms must occur in one complete current before comparing the resulting
log-risk exponent with the native fine face.
