# Audit of the exact slope equation and retained score squares

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: SLO27 v1, blob 678d7bdfc3a702ec8bba83f0303fa0d83488ab94
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker complete reconstruction.
 The reviewer authored PJF/BAM pressure and moment dependencies, but
 did not author the normalized moment/slope equations or SLO's source
 refit calculation. All displayed new cancellations were checked.
SCOPE_CHECKED_AND_NOT_CHECKED: Full-V/partial-X centered moment equations,
 slope forcing, centered-intercept/slope score splitting, sharpened Bessel
 inequality, literal signed-source refit and q=1 product-edge forcing.
 No closing hypocoercive estimate, zero-noise commutator passage,
 arbitrary-source integrability, or target theorem checked.
VERDICT: NO_GAP_FOUND
```

The complete frozen SLO text was read and its hash checked. This is a
written mathematical audit, not formal verification.

## 1. Normalized moments have the declared full-dimensional indices

The observed transport velocity is P mu, with mu in R^D. Writing
K=grad_y mu as a D-by-m matrix, centered expansion of the exact
moments of 1,I,V,IV,VV^T gives

    D_t p=-rho^(-1) div_y(rho P c),
    D_t mu=ell-rho^(-1) div_y(rho Sigma P^T),
    D_t Sigma+K P Sigma+Sigma P^T K^T
                     +rho^(-1)sum_j partial_j(rho T_j)=Xi,
    D_t c+K P c+Sigma P^T grad p
                     +rho^(-1)sum_j partial_j(rho D_j)=f.

I reconstructed the IV flux as
p mu(Pmu)^T+mu(Pc)^T+c(Pmu)^T+p Sigma P^T+[D_j].
Subtracting the scalar color continuity and mean velocity equations
produces exactly the K P c and Sigma P^T grad p terms. In the VV^T
equation there are two distinct K terms, as written. The collision
product rule gives both centered drift terms and the complete positive
jump bracket in Xi. Xi as a whole need not be positive.

## 2. The slope cancellation is exact

Set c=Sigma b and D_j=H_j+T_j b. Inserting these into the c equation
and replacing D_t Sigma from its own equation cancels K P Sigma b.
It also cancels [rho^(-1)sum_j partial_j(rho T_j)]b after expanding
the derivative of rho T_j b. The remaining K contribution is
-Sigma P^T K^T b. Hence the exact result is

    Sigma[D_t b+P^T(grad p-K^T b)]+sum_j T_j partial_j b
          =f-Xi b-rho^(-1)sum_j partial_j(rho H_j).

No commutator was dropped, and the D-by-m H convention matches the
column contraction in the current. At fixed output and velocity,
partial_j F=g_j+(partial_j b)dot A. Conditional centering eliminates
the cross term, so the full predictor score energy is G_0+G_b.
The physical pressure current contracts only against partial_j b.

## 3. Both unused squares survive the exact Young payment

The sharp contraction used is |T|<=2sqrt(Pcal G_b), not the larger
bound involving the whole predictor gradient. With Bbar dominating
the pressure coefficients, Young gives

    |T|<=4Bbar G_b+Pcal/(4Bbar)
                         <=4Bbar G_b+R/4+J/4.

The immutable collision then gives
R_t>=-4Bbar G_b-(2C_L+1/4)R+J/4. Since SEE says
L_nu R=-2(E_n+G_0+G_b), this is precisely SLO10 with the favorable
4Bbar(E_n+G_0) retained. All factors of two and the physical-time sign
agree. The frozen-product calibration cancels these two retained
terms against the extension term exactly; the source does not claim
that these scalar squares alone resolve the boundary.

## 4. The external source is the actual current-optimizer refit

For a finite source with the displayed moments and loss integrable,
normalization contributes -s_1 times each current normalized moment.
Differentiating c=E IV-p mu gives
[s_((I-p)A)-c s_1]/rho; differentiating Sigma gives
[s_(AA^T)-Sigma s_1]/rho. In Sigma db=dc-(dSigma)b, the s_1
terms cancel by c=Sigma b and leave exactly s_(e A)/rho.

For S=(B-nu)/h, the current-law part of s_(e A) is zero by the
same affine normal equations. The incoming B part is generally
nonzero and has no sign. The forward risk source is the squared
current loss, hence

    h^(-1)[R_B+E_B(F_B-F_nu)^2-R_nu].

This is the literal positive incoming refit, with the sign appropriate
to forward time. It is not identified with a product receiver at the
current prior. The formal source section is read under its necessary
integrability/localization assumptions; it does not license arbitrary
signed sources with infinite required moments.

## 5. Actual product-edge forcing and legality

For q=1, eta_D proportional to g_D^2 is invariant by the symmetric
off-diagonal conductance g_D(v)g_D(v')|v-v'|^(-D-sigma). At a genuine
eta-product birth, the conditional mean is zero, covariance is the
constant Sigma_eta, and c=b=H=0 at every positive spatial output.
The independent receiver gives f=0; stationarity gives ell=0.
Thus the right derivative, at a classical stage where it exists, is
c_t=-Sigma_eta P^T grad p and b_t=-P^T grad p. No claim that the
product structure persists at later positive times is made.

At fixed positive width, relative kernel derivatives are bounded.
Transport of moments through VV^T uses third velocity moments; the
natural collision production grows at most quadratically. BAM/NML
supply those moments uniformly in the stated fixed parameters.
On compact output sets the positive density and Gram permit the
normalized time product rules, while PCM gives the positive elapsed
time covariance floor. The equations therefore admit their declared
local distributional/absolutely continuous reading without a spatial
derivative of the original row. Global score squares are separately
controlled by projection contraction.

## 6. The unresolved limit is not an omitted algebraic cancellation

Even if an extracted native color becomes a Borel function of exact
position, finite moments can at most make relative moments c,H,f
small in L1 under fine observation. The slope/covariance equations
still contain c times grad mu and Sigma grad p, and kernel derivative
bounds cost an inverse observation width. The logarithmic fine budget
does not justify setting those products to zero. A compensated sign
or a valid distributional pairing is still required, as SLO states.

Supporting sources fully read: PCM27 `6cc817637fb8b69842e01e71e1bdaba4457a3731`,
PJF27 `0352461eec735d72ba6aaee31b351df48c361325`, BAM27
`411ff2a60d1f636cd59959d7b51bb281222bd43a`, SEE27
`bba22b78d98bab5da37db48fb3fcd6a37c871b9a`, BND27
`a4aef614305a92f05e037910e5e8cd9f69ee95dd`, and ZAF26 v2
`d2c5c15fb8a85feff665ae64adb598835bb55ad9`.
