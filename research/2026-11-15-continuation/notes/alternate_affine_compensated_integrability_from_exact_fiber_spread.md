# Exact fiber spread gives quantitative projected occupation

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **FPI**, version 1.
Status: complete written auxiliary theorem; independent audit requested.
The exact unrestricted target is unchanged and unresolved.

This refines the older PWI/PSH moment-tensor route using FVC's exact
conditional-fiber formulation. It is not a new proof of Serre's
compensated-integrability theorem. The affine tensor estimate and the
optimized cutoff argument below give explicit quantitative consequences.
No lower bound for native conditional fiber dispersion is assumed proved.

## 1. A componentwise affine form of compensated integrability

Let `n>=2`, and let `M` be a finite positive symmetric `n` by `n`
matrix-valued measure on `R^n`. Suppose its row divergence is a finite
vector measure. Write

    D_j = ||(Div M)_j||_TV,             j=0,...,n-1.

Serre's measure theorem, in the whole-space form already established in
PWI2, says that the degree-one determinant measure

    Delta_M = (det M)^(1/n)

has a density `g_M` in `L^(n/(n-1))`, and

    ||g_M||_(n/(n-1)) <= C_n ||Div M||_TV.             (FPI1)

There is the useful componentwise refinement

    ||g_M||_(n/(n-1))
                  <= C_n (product_j D_j)^(1/n).       (FPI2)

To prove it, take a positive diagonal matrix `B=diag(b_0,...,b_(n-1))`,
put `y=Bx`, and define the transformed matrix measure by

    M' = B (B_# M) B^T.

For smooth matrix densities this means
`M'(y)=B M(B^(-1)y) B^T/det B`; the pushforward formula defines the
same object for measures. Testing against a compact smooth vector
function and applying the chain rule gives exactly

    Div_y M' = B B_#(Div_x M).

Also

    Delta_(M') = (det B)^(2/n) B_# Delta_M,
    ||g_(M')||_(n/(n-1)) = (det B)^(1/n)
                                      ||g_M||_(n/(n-1)).

The latter exponent is `2/n-1+(n-1)/n=1/n`; it is important to keep
the density Jacobian. Applying FPI1 to `M'` gives

    ||g_M||_(n/(n-1))
       <= C_n (sum_j b_j D_j)/(product_j b_j)^(1/n).

If every `D_j>0`, choose `b_j=1/D_j`. Absorb the factor `n` in `C_n`.
If a component is zero, use `b_j=1/(D_j+epsilon)` and send epsilon
to zero. This proves FPI2 in all cases. In particular,

    integral g_M^(n/(n-1))
                   <= C_n (product_j D_j)^(1/(n-1)).   (FPI3)

No smoothness or absolute continuity of the entries of `M` was used.
The determinant density is the object supplied by the external theorem.

## 2. Ground-weighted actual laws need no unweighted velocity moment

Let `(X_t,V_t)`, `0<=t<=T`, be an existing kinetic semimartingale with
`X'=V`, zero symmetric-truncation velocity drift, no continuous velocity
martingale, and a predictable increment-even jump density satisfying

    0<=k_t(w)<=Lambda |w|^(-d-sigma),       0<sigma<2.

The coefficient may depend on the entire past. Let `tau<=T` be any
stopping time. Its true endpoint, including an overshoot, is retained.

Take a fixed strictly positive `g` for which each of

    g(v),   v_j g(v),   their first two derivatives,
    and (1+|v|^2)g(v)

is bounded. A sufficiently decaying smooth Student weight is an example.
The conditions here are explicit, rather than inferred from the name of
a weight used in another note. Define the finite ground-weighted phase
occupation and its projected measure by

    nu_g(dt,dx,dv)
        = E[1_(t<tau) g(V_t) delta_(X_t,V_t)(dx,dv)]dt,
    mu_g(dt,dx) = integral nu_g(dt,dx,dv).

Disintegrate `nu_g=mu_g pi^g_(t,x)`. Suppose that for `mu_g`-almost
every `(t,x)` the EXACT conditional velocity law obeys

    sup_(|e|=1,b in R) pi^g_(t,x){|e.V-b|<=r} <=1-eta,
                r>0,  0<eta<=1,                       (FPI4)

with the same fixed `r,eta` throughout the population.

Then `mu_g=rho_g dt dx` and

    ||rho_g||_(L^((d+1)/d)(R^(1+d)))
       <= C_(d,sigma,g) (1+Lambda T)
                                  (eta r^2)^(-d/(d+1)). (FPI5)

This is a density estimate for the time-retaining SPATIAL projection,
not a full phase density theorem or an overlap lower bound.

### Full stopped-current proof

Put `a(v)=(1,v)` and `n=d+1`. The matrix measure

    M = E integral_0^tau g(V_t) a(V_t) tensor a(V_t)
                                              delta_(t,X_t)dt
      = A_g mu_g,
    A_g(t,x) = integral a(v) tensor a(v) pi^g_(t,x)(dv)

is finite, symmetric and positive. Its row `j` has the bounded velocity
test `f_j(v)=g(v)a_j(v)`. The even stable generator has the bound

    sup_(t,v) |L_(k_t) f_j(v)|
       <= C_(d,sigma) Lambda
                     (||D^2 f_j||_infinity+||f_j||_infinity).

The small-mark estimate uses the paired second difference, and the
large-mark estimate uses the full stable tail. Ito's product formula
and optional stopping, first localized and then passed to the limit,
give the exact row divergence

    (Div M)_j
       = E[f_j(V_0)delta_(0,X_0)]
          -E[f_j(V_tau)delta_(tau,X_tau)]
          +E integral_0^tau L_(k_t) f_j(V_t)delta_(t,X_t)dt.
                                                               (FPI6)

Thus `D_j<=C_(d,sigma,g)(1+Lambda T)`. There is no derivative of a
coefficient, no conditional density of velocity, and no unbounded
endpoint test in this identity. The sign of the final endpoint is
negative. All true overshoots are evaluated through bounded `f_j`.

The conditional second moments of `pi^g` are finite almost everywhere:
their unnormalized numerators are integrable and the ground-weighted
conditional mass is strictly positive. Its block determinant is exactly

    det A_g = det Cov_(pi^g)(V).

For every unit `e` and every center `b`, FPI4 gives
`E_(pi^g)|e.V-b|^2 >=eta r^2`. Minimizing over `b` yields

    Cov_(pi^g)(V) >=eta r^2 I,
    det A_g >=(eta r^2)^d.                             (FPI7)

Serre's theorem applied to `M=A_g mu_g` first eliminates every singular
part of `mu_g`, because the determinant is bounded below. It then gives

    integral rho_g^((d+1)/d) (det A_g)^(1/d)
                                  <= C_d ||Div M||^((d+1)/d).

Substitution of FPI6--7 proves FPI5. Equivalently this is PWI4.2
with the weighted projection `mu_g` chosen as the dominating measure;
its extra factor `z_0` is already in `mu_g` and must not be divided out.

This implication needs no spatial-decoder derivative substitution.
It still needs FPI4 for the ACTUAL weighted population. A spread
statement after spatial or phase smoothing is not FPI4.

## 3. Unweighted occupation from a finite fractional moment

There is a quantitative conclusion without an endpoint ground.
Use the same actual law and stop, and define

    nu(dt,dx,dv)=E[1_(t<tau)delta_(X_t,V_t)(dx,dv)]dt,
    nu=mu(dt,dx) pi_(t,x)(dv).

Assume the exact-fiber hypothesis FPI4 for `pi`, and fix

    0<beta<=min(1,sigma).

Assume the finite moment budget

    K_beta = E|V_0|^beta + E|V_tau|^beta
                         + E integral_0^tau |V_t|^beta dt <infinity.
                                                               (FPI8)

Then, for every Borel spacetime set `E` with `|E|<=1`,

    mu(E) <= C_(d,sigma,beta,r,eta)
                    (1+Lambda T+K_beta) |E|^(beta/(d+beta)).
                                                               (FPI9)

In particular the projected occupation is absolutely continuous and
has a uniform weak `L^(1+beta/d)` density. It belongs strongly to
every smaller `L^p`, `1<p<1+beta/d`, using also its total mass at
most `T`. No strong endpoint claim is made for `beta<1`.

For `beta=1` the argument improves to the strong endpoint:

    ||dmu/(dt dx)||_(L^((d+1)/d))
            <= C_(d,sigma,r,eta)(1+Lambda T+K_1).       (FPI10)

The explicit first-moment premise must remain when `sigma=1`.
For the unrestricted stable upper class, the standard maximal
moment estimate supplies FPI8 at every `beta<min(1,sigma)` from
a bounded initial beta moment. It supplies `beta=1` when `sigma>1`.
It does not supply a first moment at Cauchy order.

### Cutoff currents and the benefit of the affine tensor bound

Choose one smooth radial `chi` with `0<=chi<=1`, equal to one on
`B_1` and zero outside `B_2`, nonincreasing in radius. For `R>=1`
put `chi_R(v)=chi(v/R)` and

    M_R = integral chi_R(v) a(v) tensor a(v) nu(dt,dx,dv)
        = A_R mu.

The row tests are `f_(0,R)=chi_R` and
`f_(j,R)=v_j chi_R`, `j>=1`. Stable scaling of their full paired
increments gives

    ||L_k f_(0,R)||_infinity <=C Lambda R^(-sigma),
    ||L_k f_(j,R)||_infinity <=C Lambda R^(1-sigma).

The endpoint estimate
`|v_j|chi_R(v)<= (2R)^(1-beta)|v|^beta`, together with
FPI6 for these cutoff tests, yields

    D_(0,R)<=2+C Lambda T,
    D_(j,R)<=C(1+Lambda T+K_beta) R^(1-beta), j>=1.     (FPI11)

Here `beta<=sigma` makes `R^(1-sigma)<=R^(1-beta)`. Evenness is
used in the full-generator scaling; an arbitrary drift or reset
cannot be inserted without rechecking FPI11.

The old isotropic norm estimate would bound every row by the
largest `D_(j,R)`. FPI3 instead keeps the bounded mass row:

    integral g_(M_R)^((d+1)/d)
             <=C (1+Lambda T+K_beta)^((d+1)/d) R^(1-beta).
                                                               (FPI12)

Only `d` of the `d+1` divergence components grow with `R`.

### Fiber truncation and set optimization

Let

    G_R = {(t,x): pi_(t,x)(|V|>R)<=eta/2}.

Markov's inequality in the base measure gives

    mu(G_R^c)<= (2/eta) R^(-beta)
                           E integral_0^tau |V_t|^beta dt.      (FPI13)

On `G_R`, let `m_R=int chi_R dpi>=1-eta/2`. For every unit `e`
and center `b`, the mass both in `B_R` and outside the slab is
at least `eta/2`. Therefore

    int chi_R(v)|e.v-b|^2 pi(dv)>=eta r^2/2.

The normalized cutoff law has covariance at least
`eta r^2/(2m_R) I`, so its block moment determinant gives

    det A_R >=m_R (eta r^2/2)^d
                   >=(1-eta/2)(eta r^2/2)^d=:kappa_0>0
                         on G_R.                       (FPI14)

In particular `mu` has no singular part on `G_R`. By FPI12,

    integral_(G_R) rho^((d+1)/d)
        <=C (1+Lambda T+K_beta)^((d+1)/d) R^(1-beta).

Holder's inequality and FPI13 now yield

    mu(E) <= C K_beta R^(-beta)
       + C(1+Lambda T+K_beta)
           R^(d(1-beta)/(d+1)) |E|^(1/(d+1)).           (FPI15)

Take `R=|E|^(-1/(d+beta))` for `0<|E|<=1`. Both terms have
exact exponent `beta/(d+beta)`, proving FPI9. Null sets follow
by sending `R` to infinity. The weak density exponent is
`1/(1-beta/(d+beta))=1+beta/d`.

When `beta=1`, the integral bound on `G_R` is independent of `R`.
These sets increase to the whole base space up to a `mu` null set.
Monotone convergence proves FPI10, which is stronger than merely
optimizing the set bound. The actual final velocity moment in FPI8
includes any overshoot; dropping it is not permitted.

## 4. Actual source cohorts and scope of weights

FPI5 can also be applied to a finite positive mixture of genuine
stopped source descendants. For each birth, FPI6 begins at its actual
receiving state and ends at its true stopped endpoint. Integrating
that identity over a finite birth measure pays the divergence by
bounded birth/endpoint tests and the total occupied time. The
constant depends on the total birth mass and occupied time. Such
mixtures do not require independence of the birth location and
future coefficients.

A deterministic `C^1` time or age weight adds the exact derivative
of that weight times the row current. Its total variation must be
included. Arbitrary nonnegative path weights, future-dependent
conditioning, or a clock with unbounded derivative do not preserve
FPI6 for free. Rate-normalized native sources must be checked using
their literal source ledger before this extension is invoked.

The lower stable bound was not used in these density implications;
it remains a possible source of the unproved native hypothesis FPI4.
FVC identifies that premise precisely. Its single-graph calibration
shows that all-age joint likelihood spread does not imply it.
RFD verifies a fiber-spread premise for its particular inherited
singular law, not for every native sharp-family law.

Even FPI5 or FPI9 for both colors separately does not force their
densities to have a common positive component. The older CAO
open-region elliptic-adjoint overlap criterion has additional
premises. No part of this note proves those premises or the native
same-field transport trace. A complete target proof still requires
one of those missing communication/trace mechanisms or another
closing argument.

## 5. Exact source versions and review boundary

- PWI: `research/legacy-root/notes/2026-10-27a/projected_weighted_compensated_integrability_20261027a.md`,
  Git blob `1d762b3b0f152ea96e8d4ef8a0125599f144223c`.
- PSH: `research/legacy-root/notes/2026-10-27a/projected_singular_velocity_hyperplane_20261027a.md`,
  Git blob `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`.
- FVC: `research/2026-11-14-continuation/notes/conditional_velocity_fiber_dispersion_and_exact_transport_coercivity.md`,
  Git blob `51672f7ed7c6f88610ddb4c0b660290f45356397`.
- Serre, *Compensated integrability. Applications to the Vlasov--Poisson
  equation and other models in mathematical physics*,
  [arXiv:1803.02641v3](https://arxiv.org/pdf/1803.02641),
  Theorem 2.2 and measure extension on printed page 6; determinant
  measure on printed page 5. These exact primary statements were
  opened and read in this run. PWI2 supplies the whole-space cutoff
  reduction, also reconstructed here.

New contributions are the componentwise affine estimate FPI2, the
explicit actual grounded-fiber interface FPI5, and the optimized
unweighted moment consequence FPI9--10. They refine an established
conditional route; they do not create a new unconditional target input.
The author checked the Jacobian, determinant, row-divergence and
optimization exponents directly. Independent written audit is pending.
