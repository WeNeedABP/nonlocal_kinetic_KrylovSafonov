# Independent audit of Gaussian regression heat geometry and the fifth-flux calibration

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Identifier: **HPG26-A**.
Verdict: **NO_GAP_FOUND in the stated positive-ridge heat identity,
same-prior transfer, and wrapped-observation actual-law calibration.**

## Target and scope of reconstruction

The complete target is HPG26 version 1,
`notes/challenge_gaussian_regression_pressure_geometry_and_fifth_flux.md`,
Git blob `b0481fe61d15db68aa63e9efaaa8ebdece200ace`.

The complete NVR26 version 1,
`9076534d2c74641282dcd294fae3d4d1a6f0c625`, was read to verify the
normalization, actual-law hypotheses and positive-parameter moment scope.
BCV26 v2's full natural moment argument was independently reconstructed
in this auditor's prior audit
`d456a76d35b1e986e3e734a5ecbbb492802cc809`.
PWW26 v2 was independently reconstructed in
`8bf212d6de82e3850322f2dababb32f0cfddba65`.

This auditor had independently suggested the scalar affine Gaussian
heat metric to the parent before reading HPG. The complete normalized
decomposition, pressure transfer and actual wrapped-X calibration below
were reconstructed from the frozen note. No new law existence theorem
or unwrapped conditional-tail theorem is certified here.

## 1. Positive-ridge decomposition and exact heat factor

Let A=1+rho and eta_r=zeta/A. The NVR value is
r_X-int m c^T(A Sigma+zeta Id)^(-1)c. Since

    (A Sigma+zeta Id)^(-1)
         =A^(-1)(Sigma+eta_r Id)^(-1),

it is exactly (rho/A)r_X+(1/A)R_(eta_r), including at positive zeta.
Thus all heat and transport terms may be combined linearly at these
fixed parameters. No zero-ridge inverse is taken.

For the ordinary affine risk, let M be the full second-feature moment
matrix including eta_r m diag(0,Id), N its U numerator, and alpha=M^(-1)N.
The output heat equations have coefficient 1/2 because h is the
Gaussian covariance, not the heat time for generator Delta.
Differentiation gives

    d_h int N^T M^(-1)N
      =int alpha^T Delta N-(1/2)alpha^T(Delta M)alpha.

Integrating by parts, the terms involving a first derivative of M
cancel exactly. The remaining term is

    -sum_j int (partial_j alpha)^T M(partial_j alpha).

Therefore the heat derivative of the risk has the positive sign and
the coefficient one in HPG2. At fixed latent V,
grad_y F=grad u-(grad vbar)^T gamma
                 +(grad gamma)^T(V-vbar).
Conditional centering removes the cross term, giving exactly HPG3
after adding the raw-position Fisher term with weight rho/A.

The second-moment legality claimed in Section 2 is sufficient at
fixed positive Student width and ridge. Indeed K=k_epsilon*gamma_h
inherits uniform relative first and second spatial derivative bounds
from k_epsilon. One may represent the ridge by an independent
centered feature perturbation of covariance eta_r Id. Differentiating
the regression normal equation then bounds the predictor derivative
in its own moment metric by the residual squared loss times the
relative-score square. This supplies an integrable bound for the
matrix square. The observed quadratic value is at most E U^2.
Spatial localization and the relative derivative bounds therefore
pay the integration-by-parts boundary terms. The same argument
permits the one-sided h-down-to-zero passage. No derivative of q or
fourth velocity moment is required for this heat identity alone.

## 2. Complete affine transport and the pressure sector

The affine normal equations are E_y e=0 and
E_y[e(V-vbar)]=eta_r gamma. Before centering V, reverse transport
has the loss term 2E[e V dot grad F] and the ridge-base term

    -2eta_r int m sum_(j,i) vbar_j gamma_i partial_j gamma_i.

The part of the first term containing vbar is exactly the opposite
of this ridge-base term. This leaves HPG4,
2E[e(V-vbar) dot grad F], with no missing covariance or penalty
transport. The analogous raw-risk expression is also exact.

Cauchy--Schwarz applied simultaneously with weights rho/A and 1/A
gives 2sqrt(M F). The Fisher factor from the first application is
at most HPG3 because the latter additionally contains the positive
ridge-gradient square. Young then gives HPG6 for every lambda_0>0.

This estimate requires finite M. It must not be used as M<=C P.
The affine residual contains a term linear in V; hence M can involve
a fourth moment even though the original signed transport needs
only a third moment. The strict sufficient condition d+2sigma>4
is correct.

For the sign convention: along a physical noise path h(t), the
FORWARD risk derivative gains +h'(t)F. Equivalently the reverse
derivative gains -h'(t)F. A favorable absorption can only be assigned
after specifying that path and its endpoint faces. HPG does not
discard that scheduling issue.

## 3. Same-prior pressure-norm transfer

At a fixed prior, conditional centering and ridge prediction are
linear in the target. Thus HPG5 is the square of a seminorm, and its
square root obeys the triangle inequality.

For Delta=F_1-F_2 with |Delta|<=1 and d_y=E_y|Delta|, the covariance
Schur bound and the spectral maximum of
x/(x+eta_r)^2 give

    |gamma_Delta|^2<=C eta_r^(-1)d_y.

The centered-target terms in the pressure norm are bounded by the
actual weighted errors with |V-vbar|^2 and have exponent 1-2/p.
The slope term is bounded by

    C eta_r^(-1) int m d_y E_y|V-vbar|^4.

Holder, d_y<=1 and conditional Jensen bound this by
C eta_r^(-1)d_0^(1-4/p), using the same actual p moment. Conditional
centering costs only a fixed factor in that moment. Taking square
roots proves the exact exponent and ridge dependence in HPG8.
There is no dependence on the spatial observation scale in this
argument, and no replacement of the prior by eta.

At a true eta product birth, the immutable bit's slope vanishes.
Both components of M then equal r_X(I) times the eta second moment,
so their convex weights sum to one and HPG9 is exact. This initial
identity is not a propagation theorem.

## 4. Actual stationary velocity and wrapped-position chronology

For q=1, the natural jump conductance under eta is a constant
multiple of g(v)g(u)|u-v|^(-1-sigma), symmetric in v,u. Thus eta is
reversible for the actual conservative natural velocity process.
Its strongly continuous reversible semigroup supplies the L2
continuity used in HPG11. The same true eta reset is a subchannel
of this full law; no reset has been added a second time.

The physical position remains REAL. Initial X is uniform on one
compact interval and is independent of the whole autonomous
velocity process. Conditional on any entire velocity path,
X_t modulo one is an additive translate of the same Haar variable.
It is consequently independent of that path. Adding independent
periodized observation noise preserves this statement. In
particular the conditional velocity law at every wrapped output
is exactly eta. This argument would fail for an unwrapped output;
HPG explicitly confines the calibration to the wrapped observation.

For A_Delta=int_0^Delta V_s ds, stationary L2 continuity gives
A_Delta/Delta -> V_0 in L2. The squared family is uniformly
integrable, while A_Delta tends to zero in probability. The bounded
sinc factor then proves sin(kA_Delta)/Delta ->kV_0 in L2.
It follows that B_Delta/Delta ->k E_eta V^2>0. Choosing Delta_0
small once makes B_Delta positive on [Delta_0,2Delta_0], with a
fixed future gap on the stated positive-age strip.

The terminal payoff is a smooth bounded SPATIAL sinusoid scaled
by a_n. The same harmonic field lies in [0,a_n]. Ordinary and
product-receiver one-color fidelities are therefore O(a_n).
The actual bracket and every fixed count-weighted bracket scale
as a_n^2; bounded-martingale BDG and the actual count moments pay
the fixed unscaled factor. The example does not supply a
nondegenerate two-color coarse face.

## 5. Exact nonzero slope and the fifth absolute flux

The wrapped Student-plus-Gaussian Fourier coefficient at k is
strictly positive. Symmetry (V,A)->(-V,-A) kills
E[V cos(kA)] and leaves E[V sin(kA)]=B_Delta. Integration over
the Haar position therefore gives exactly

    c_V(t,y)=a_n c_0 Khat(k) B_(T-t) cos(k y),

with zero conditional velocity mean and constant variance.
The positive-ridge slope is nonzero on an open output set
throughout the physical strip.

For each such output, U_n-u_n is bounded, whereas the fitted
predictor has nonzero linear slope. Thus at sufficiently large
|V|, |e_n|>=|gamma_n||V|/2, uniformly in the remaining latent X.

For d=1 and 3/2<sigma<2, eta has finite p moments exactly for
p<1+2sigma. Its fourth moment is finite and its fifth absolute
moment is infinite. The pressure norm is therefore finite, but

    E_y[|V|e_n^2|V-vbar|^2]=infinity

at these outputs. This reconstructs HPG15 for every a_n>0.

The conclusion is precisely a failure of AUTOMATIC ABSOLUTE
integrability for a naive differentiated pressure hierarchy. The
leading fifth-degree term is odd under this example's even eta;
a symmetric cutoff can cancel it, and the remaining lower-degree
terms have finite moments. HPG correctly does not rule out such
a signed renormalization or a different potential. Nor does this
auxiliary flux divergence contradict classical regularity.

## Outcome and remaining gate

The normalized heat identity, exact ridge-base cancellation,
pressure-sector norm, same-prior positive-power transfer, and the
full-row fixed-gap one-color wrapped calibration all check.
The moment restrictions and wrapped/unwrapped distinction are
necessary and explicit. No bound propagating M<=C P, no favorable
coarse-to-fine Gaussian schedule, and no target communication
closure has been proved by these calculations.

Storage: GitHub blob only; the parent owns tree and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
