# Directional point deficits control posterior hyperplane concentration

Date: 2026-11-19. Author: `/root`.

Status: proved geometric observation lemma; independent audit requested.
The final corollary is conditional on the separately established/adapted
actual-law maximum-gap theorem named there. It does not replace a noisy
forecast conditional law by a conditional law at an exact spatial point.

The adaptive-normal observation is defined in
`challenge_adaptive_normal_forecast_collision.md`, Git blob
`6131e5f1148e904ea850258aa46e565b4fc030ab`. The elementary scalar
point estimates below use the Gaussian--Gamma bounds already proved in
`duality_sharp_power_point_prior_collision_test.md`, blob
`67cec2e7f8a88c7f4d733191304df49202d98bbf`.

## 1. Scalar q=2 point test, with a uniform quadratic deficit bound

Let J be the ONE-DIMENSIONAL Bessel probability kernel of shape
`b=1-sigma/2`, rate m, and let `phi=G_(epsilon^2)`, with
`m epsilon^2<=1`. Put

    k=J phi, r=phi/k, k0=k(0), r0=phi(0)/k0,
    W=integral_(-epsilon)^epsilon Psi_m,
    C0=W r0,
    F(nu)=W integral (phi*nu)^2/[k*nu],
    F_delta=F(delta_0).                                 (G1)

Here nu is a scalar probability measure. The point first variation is

    U_0(s)=W[2(phi*r)(s)-(k*r^2)(s)].                    (G2)

There is a constant C, depending only on b, such that

    0<=F_delta-U_0(s)
       <=C C0 min{|s|^2/epsilon^2,1} for all s.          (G3)

Here is a proof retaining the normalization uniformly in epsilon and m.
The point Gaussian--Gamma bounds give

    0<r(s)<=C r0 exp[-s^2/(4epsilon^2)],
    sup_s k(s)=k0,
    integral r(s)^2 ds<=C r0^2 epsilon,
    k0 r0 epsilon=(2pi)^(-1/2).                         (G4)

Consequently `||U_0||_infinity<=C W r0=C C0`. The same bounds control
its second derivative without a reciprocal-potential logarithm. Indeed

    ||phi''||_1<=C epsilon^(-2),
    |phi''(s)|<=C epsilon^(-2)G_(2epsilon^2)(s).

After convolution with J, the last Gaussian has a maximum no greater
than k0, because Gaussian smoothing decreases the maximum of the radial
decreasing kernel `J phi`. Thus

    ||k''||_infinity<=C epsilon^(-2)k0,
    ||U_0''||_infinity<=C C0 epsilon^(-2).               (G5)

The test U_0 is even, so its derivative at zero vanishes. Positive
homogeneity gives `U_0(0)=F_delta`. Convexity, applied to a translated
point prior whose functional value is also F_delta, gives
`U_0(s)<=F_delta`. Taylor's formula near zero and the global bound
then prove (G3).

## 2. Every scalar prior: deficit bounded by truncated squared spread

For an arbitrary scalar probability nu and every center a in R,
convexity at the point prior delta_a gives

    F(nu)>=integral U_a(s)nu(ds), U_a(s)=U_0(s-a).

Combining this supporting-hyperplane inequality with (G3),

    F_delta-F(nu)
       <=C C0 integral min{|s-a|^2/epsilon^2,1}nu(ds).   (G6)

No moment of nu is needed. The first variation is bounded, so the
supporting-hyperplane argument is legitimate for arbitrary probability
measures by positive interpolation and approximation. The truncation
in (G6) is essential for this moment-free statement.

## 3. Disintegration at a noisy forecast position

Return to d-dimensional original phase variables. Fix a spatial blur
factor L>0, put `delta_x=L h epsilon`, and define

    rho_c(y)=integral G_(delta_x^2)(y-X-cV)mu(dX,dV),
    pi_(c,y)(dX,dV)=G_(delta_x^2)(y-X-cV)mu(dX,dV)/rho_c(y). (G7)

For a finite nonzero prior, rho_c is positive everywhere and pi is a
probability kernel. Choose any Borel unit normal eta(y) and any Borel
scalar center a(y). The scalar observed density is

    f_eta(y,s)=rho_c(y) integral
                         phi(s-eta(y).V)pi_(c,y)(dX,dV),
    g_eta=J_s f_eta,
    F_(c,eta)=W integral f_eta^2/g_eta dy ds.             (G8)

The scalar Bessel potential acts at fixed y. Positive homogeneity
on each conditional fiber and (G6) give

    M F_delta-F_(c,eta)
      <=C C0 integral rho_c(y) integral
          min{|eta(y).V-a(y)|^2/epsilon^2,1}
                                      pi_(c,y)(dX,dV)dy. (G9)

Neither eta nor a is differentiated. They may depend measurably on
the forecast parameter as well as y.

Let `F_c^star` be the supremum of F_(c,eta) over Borel unit-normal
fields. Equivalently, take the pointwise supremum on each y fiber.
Define the posterior truncated hyperplane spread

    R_c(y)=inf_(|eta|=1,a in R) integral
                       min{|eta.V-a|^2/epsilon^2,1}d pi_(c,y). (G10)

Then (G9), or measurable near-minimizers of its right side, yields

    M F_delta-F_c^star
                        <=C C0 integral rho_c(y)R_c(y)dy. (G11)

For measurability one may take a countable dense set of normals and
centers and then pass to the infimum. Dominated convergence makes the
truncated scalar integrals continuous in those parameters for every
conditional finite measure. Exact minimizers are not required.

## 4. Consequence of an adaptive actual-law maximum gap

Let omega be the compact forecast probability weight from the root
ledger. Suppose a given original law satisfies the adaptive gap

    M F_delta-integral omega(u)F_(hu)^star du
                                      >=eta_* M F_delta. (G12)

For example, this is the proposed actual-law consequence of the
adaptive-normal collision theorem and its separate upper chain rule;
those prerequisites must be proved before invoking (G12).

Since this point value is scalar,
`F_delta/C0>=2^(-1/2)`. Integrating (G11) and using (G12) gives

    (1/M) integral omega(u)rho_(hu)(y)R_(hu)(y)dy du
                        >=gamma, gamma=eta_*/(sqrt(2)C)>0. (G13)

Enlarge C harmlessly so `0<gamma<=1`. This is a statement about the
ORIGINAL velocity V, conditioned on a Gaussian-noisy forecast position;
it is not merely a lower variance of the added observation noise.

Because `0<=R<=1`, the joint posterior-mass set

    { (u,y): R_(hu)(y)>=gamma/2 }

has normalized measure at least `gamma/(2-gamma)>=gamma/2` under
`M^(-1)omega(u)rho_(hu)(y)du dy`. On every such posterior state,
EVERY unit normal and scalar center has truncated squared spread at
least gamma/2. Thus a structural fraction of the forecast posterior
mass has this uniform natural-scale hyperplane spread.

If the conditional second velocity moment is finite, choose its mean
as the center of each scalar projection in (G10). Since the truncated
square is no larger than the full square, on the same good set,

    Cov(V | noisy forecast y) >=(gamma/2)epsilon^2 I.    (G14)

This last covariance conclusion is a corollary with a moment hypothesis;
the truncated statement (G13) has none.

## 5. Limitations

The conditioning includes a blur of width `L h epsilon` and an average
over forecast times c=hu. It cannot be replaced by conditioning at the
exact current X. Taking that limit would require quantitative control
of how posterior normal fields vary on the same kinetic scales.

Nor does (G13) supply a negative moment of the exact conditional pressure
or a spatial Lq estimate. It supplies a structural good fraction at
each declared observation scale. A summation, localization, or genuine
two-color argument is still needed to turn that fact into the target
spatial communication estimate.
