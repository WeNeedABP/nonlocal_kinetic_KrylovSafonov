# Independent audit: affine fiber compensated integrability

Date: 2026-11-15 UTC. Auditor: /root/spatial_trace.

CANDIDATE_VERSION:
research/2026-11-15-continuation/notes/alternate_affine_compensated_integrability_from_exact_fiber_spread.md,
FPI version 1, exact Git blob 33dc01e04581a0e1cd37b03fe72d82fba0ddb18b.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
An actual separate worker read the entire frozen candidate and the complete
PWI source, independently reopened Serre's primary PDF, and reconstructed
the affine pushforward, the stopped row currents, the fiber determinant,
the cutoff optimization, and the strong endpoint passage. No formal
verification or outside expert review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED:
The abstract componentwise determinant estimate and FPI's conditional
grounded/unweighted spatial occupation bounds. The actual exact-fiber
slab hypothesis remains an additional premise. This audit does not prove
that premise for the native sharp family, establish common-color overlap,
or supply FST/OBV's same-field spatial derivative trace.

VERDICT: NO_GAP_FOUND within the stated auxiliary scope.

ISSUES:
No material correction requested. The phrase “uniform weak L^p” in
Section 3 should be read with the displayed set bound and total-mass
control, not as an assertion of a strong endpoint when beta<1. This is
already the source's stated scope. A global weak norm can be bounded
using the total mass at most T; alternatively FPI4 at center zero yields
mu(1)<=K_beta/(eta r^beta), so the same structural budget also controls
that mass.

## 1. External theorem and whole-space use

The primary source was reopened as
https://arxiv.org/pdf/1803.02641,
arXiv:1803.02641v3, dated 7 May 2018.

On printed page 5 Serre defines the determinant measure of a positive
symmetric matrix of measures by using its trace as a dominating measure.
On printed page 6, Theorem 2.2 bounds the integral of the determinant
to power 1/(n-1) by the boundary normal-trace and row-divergence masses.
The paragraph immediately following explicitly extends the statement
to matrix-valued measures and says that their degree-one determinant
measure has an L^(n/(n-1)) density, with no singular part.

PWI2's cutoff reduction is legitimate: for a scalar cutoff equal to one
on B_R and supported inside B_(2R), the additional divergence is bounded
by C ||M||/R. One applies the bounded-domain theorem in a still larger
ball, where the cutoff tensor has zero normal trace, and passes R to
infinity. This gives FPI1 with a dimension-only constant.

The determinant measure may be computed against ANY dominating positive
measure. If M=A mu, it is exactly (det A)^(1/n) mu, also where mu has a
singular part. No entrywise density is silently assumed.

## 2. Affine transformation reconstructed

For y=B x and M'=B(B_#M)B^T, test against a compact smooth vector field
phi(y). The chain rule gives

    -integral partial_(y_j) phi_i dM'_ij
        =-integral partial_(x_l)[B_ik phi_i(Bx)] dM_kl
        =integral B_ik phi_i(Bx) d(Div M)_k.

Hence Div M'=B B_#(Div M). For diagonal positive B, the j-th component
mass is b_j D_j.

For densities, the transformed determinant density is

    g_(M')(y)=(det B)^(2/n-1) g_M(B^(-1)y).

At p=n/(n-1), its L^p norm changes by
(det B)^(2/n-1+1/p)=(det B)^(1/n). This verifies the Jacobian factor
that determines the optimized estimate. The same formula follows for
measures by homogeneity of the determinant measure under a pushforward.

Applying FPI1 and choosing b_j=1/(D_j+epsilon) gives

    ||g_M||_p <=C_n [product_j(D_j+epsilon)]^(1/n),

with a harmless dimension factor from the sum. Sending epsilon down
to zero proves FPI2 even if one row divergence is zero. Raising to p
gives FPI3. There is no hidden isotropic replacement of the product.

## 3. True stopped endpoints and all jump marks

For f_j(v)=g(v)a_j(v), each test and its first two derivatives is
bounded. The paired small jump integrand is bounded by
C ||D^2 f_j|| |w|^2 and the large jump integrand by C ||f_j||.
Their integrals against the full upper stable row are finite at every
0<sigma<2. Predictable dependence of the row on the past does not alter
these deterministic bounds.

Apply the actual martingale identity to psi(t,X_t) f_j(V_t), stopped at
tau and first localized if necessary. Its drift is

    f_j(V_t)(partial_t+V_t.grad_x)psi(t,X_t)
                          +psi(t,X_t)L_(k_t)f_j(V_t).

The time/space coefficients multiplying derivatives of psi are bounded
because v_k f_j(v) is bounded by the stipulated ground assumptions.
The generator term is uniformly bounded and the time horizon is finite.
The bounded endpoint tests permit passage through localization, retaining
the genuine value at (tau,X_tau,V_tau), including an overshoot.

Moving the transport term to the distributional divergence gives exactly
the initial plus / final minus / integrated generator plus signs in
FPI6. Neither a first velocity moment nor a coefficient derivative is
needed. Initial and terminal masses are not removed by restricting
attention to an open-time interior.

## 4. Grounded conditional determinant

The weighted phase measure is finite. Its total second velocity moment
is finite because (1+|v|^2)g is bounded. Therefore the normalized conditional
law pi^g has finite second moments at mu_g-almost every fiber.

Since the top-left block entry of A_g is one, the Schur complement gives

    det A_g = det Cov_(pi^g)(V).

The exact all-center slab condition supplies
E|e.V-b|^2>=eta r^2 for every unit e and every b. Minimization over b
gives the matrix lower bound used in FPI7.

The determinant measure has density, and its multiplier relative to mu_g
is bounded below by (eta r^2)^(d/(d+1)). Thus mu_g has no singular part.
After raising the determinant-density inequality to (d+1)/d, its weight
is (det A_g)^(1/d)>=eta r^2. Taking the final norm gives precisely the
factor (eta r^2)^(-d/(d+1)) in FPI5. The ground mass was already absorbed
in mu_g, so there is no unjustified division by a small conditional ground.

## 5. Cutoff growth and the optimized exponent

For chi_R(v)=chi(v/R),

    ||L_k chi_R||_infinity <= C Lambda R^(-sigma),
    ||L_k(v_j chi_R)||_infinity <= C Lambda R^(1-sigma).

These follow by the change of mark variable w=R z and the full paired
increment bound for the fixed smooth scaled profiles; no homogeneity
of k beyond its upper estimate is used. The actual endpoint moments
bound |v_j|chi_R by (2R)^(1-beta)|v|^beta.

Because beta<=sigma and R>=1, the spatial row divergences have growth
R^(1-beta), whereas the mass row remains bounded. Applying the PRODUCT
estimate FPI3 gives the determinant integral growth R^(1-beta), as in
FPI12. Using only the largest row would indeed lose this exponent.

On G_R, the mass of { |V|<=R } outside any directional slab is at least
eta/2. Thus the normalized cutoff covariance is at least
eta r^2/(2m_R), with m_R>=1-eta/2. The block determinant is

    m_R^(d+1) det Cov_cutoff
          >=m_R (eta r^2/2)^d,

which verifies FPI14 including its factor of m_R.

The bad-fiber mass is paid by the ACTUAL occupied beta moment. On the
good fibers, Holder with p=(d+1)/d gives the power
R^(d(1-beta)/(d+1)) |E|^(1/(d+1)). Choosing
R=|E|^(-1/(d+beta)) gives the same exponent beta/(d+beta)
in both terms. The density weak exponent is its conjugate
1/(1-beta/(d+beta))=1+beta/d.

## 6. The beta=1 endpoint is strong

When beta=1 the integral estimate on G_R is independent of R. The sets
G_R increase to a full-mu set because each conditional velocity law is a
probability on finite velocities. Absolute continuity has already been
obtained by the null-set argument. Monotone convergence therefore gives
the global strong L^((d+1)/d) bound FPI10. This is not a conclusion from
weak endpoint interpolation.

The cutoff-generator premise requires beta<=sigma. Thus the strong
first-moment case is available at sigma>1 from the stable maximal
estimate, while sigma=1 retains an explicit additional finite first
moment including the stopped overshoot. No generic Cauchy first moment
is imported. The full lower stable row was never used to infer fiber
dispersion.

## 7. Source and weight extensions

Integrating the literal stopped-current identity over a finite birth
measure retains both receiving and true final endpoint terms and pays
them by bounded tests. Finite accumulated occupied time pays its generator
term. A deterministic smooth time or age factor creates its displayed
derivative contribution. Arbitrary future-dependent or path-dependent
reweighting is not free. These restrictions match the source's statement.

The result remains a conditional quantitative density theorem. Two
separate density bounds do not produce a common positive component, and
none of the reconstructed estimates supplies a native conditional-fiber
lower bound. Those limitations are correctly retained.
