# Riesz energy, Hausdorff scope and countable full-law closure

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: **FHE26**, version 1.
Status: explicit corollary and actual-law closure; independent review requested.

This note records two precise consequences of the single-mode bounds and
reconciles them with their inherited scope. FMP14 already proves the
same type of mode decay for a broader Fourier-measure class than FHR26.
Neither the countable-band regime nor mode nonconcentration is claimed
as a new regime. The Riesz-energy argument below is a direct implication
of either inherited FMP14 or the independently reconstructed FHR bound.

## 1. Exact source bindings

- FHR26 v1, `versions/fourier_fractional_history_resolvent_and_single_mode_decay_v1.md`,
  blob `25e41ea8f0be6185da6a0e23cf4d4edb15ab789b`, mathematical audit
  `ca0380dc4b2849c4355430df143126cb08e54f4e`. Its provenance-only v2 is
  blob `5c45da62c6108f0ef9aba5a040f00ac82d5c19df`.
- FMP v1, `research/2026-11-16-continuation/notes/fourier_measure_full_activity_martingale_problem.md`,
  blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`, independently audited
  in blob `0b02deaf61f031ad5797c7af79dff6864a9435e5`.
- FMR v1, blob `68d9efd70150f679283e132eb511add385a67936`, and PTF v1,
  blob `8e9a5b77ad8741b2d02ae86656658b522e001d1e`, supply the prior
  arbitrary timewise Fourier-routing mode estimates used by FMP14.

All these complete sources and the FMP audit were read for this interface.
FMP's existence and uniqueness theorem is an inherited checked input;
the following does not purport to re-audit all of its probability proof.

## 2. From a single-mode bound to a mixed-time Riesz energy

Let mu_t be the ACTUAL positive spatial marginal on R^d, with mass M,
and suppose, for some 0<alpha<d and fixed p>=0,

    int_h^(2h) |muhat_t(xi)|^2 dt
       <= C_h M^2 (1+|xi|)^(-alpha)
                                  (1+log(2+|xi|))^p.      (FHE1)

FHR3 has p=alpha/sigma. FMP14 has p=0 with its own structural exponent.
FHR's proof does not use integrality of the observed spatial frequency,
so its estimate is equally valid for real xi when the process is on R^d.

For every 0<beta<alpha, define the Riesz energy

    I_beta(mu)=int int |x-y|^(-beta) mu(dx)mu(dy).

Then

    int_h^(2h) I_beta(mu_t)dt <= C_(h,beta) M^2.          (FHE2)

Indeed the positive Fourier-energy identity is

    I_beta(mu)=c_(d,beta) int_R^d
                          |xi|^(beta-d)|muhat(xi)|^2 dxi,
    0<beta<d,                                           (FHE3)

with equality also when either side is infinite. One can justify it
without assuming a density: represent |x-y|^(-beta) as a positive
integral of exp(-s|x-y|^2), use the ordinary Gaussian Fourier formula
at each s, and then apply Tonelli to the resulting nonnegative Fourier
integrand. Thus no prior absolute continuity is hidden in FHE3.

Integrating FHE3 in time and applying FHE1, the unit frequency ball
costs at most C M^2 h/beta. A dyadic shell |xi| comparable to N costs

    C_h M^2 N^(beta-alpha)(1+log N)^p.

The strict inequality beta<alpha makes the shell sum finite. This is
an ENERGY sum with the Riesz weight |xi|^(beta-d); it is not the
unweighted spatial column sum missing in the main investigation.

On T^d the identical statement holds with torus distance in the kernel,
up to a bounded term. For precision, use first the positive Bessel
kernel whose Fourier coefficients are

    (1+|n|^2)^[-(d-beta)/2].

Its positive heat-kernel integral shows it is comparable to
dist(x,0)^(-beta) near zero and bounded away from that singularity.
The lattice shell has O(N^d) points, so exactly the same weighted
calculation proves the torus analogue of FHE2.

## 3. Almost-every-time Hausdorff conclusion

For almost every t in [h,2h], I_beta(mu_t)<infinity. Such a measure
charges no Borel set of Hausdorff dimension less than beta. Here is the
standard implication with its exact null-set scope.

Its potential U_beta(x)=int |x-y|^(-beta)mu_t(dy) is finite at mu_t-
almost every point. On E_m={U_beta<=m}, a ball centered at x in E_m
satisfies mu_t(B(x,r))<=m r^beta. The restricted measure mu_t|E_m
therefore has an upper beta-Frostman bound for arbitrary ball centers
as well, by moving the center to a point in the intersection and
doubling the radius. Covers by balls show that this restriction charges
no set with zero beta-dimensional Hausdorff measure. The union of the
E_m has full mu_t mass.

Take a countable sequence beta increasing to alpha and intersect the
corresponding full-measure time sets. At every time in that ONE resulting
full-measure set, mu_t charges no Borel set of Hausdorff dimension below
alpha. In the convention

    lower_dim_H(mu)=inf{dim_H(E): E Borel, mu(E)>0},

the conclusion is

    lower_dim_H(mu_t)>=alpha for almost every positive t. (FHE4)

Cover positive time by a countable collection of strips. This proves
the displayed all-positive-time a.e. formulation without an uncountable
exceptional-set exchange. Endpoint energy I_alpha is not asserted.

This is a Hausdorff conclusion for the stated Fourier-measure proper
class. It differs from LMS/FCD's unrestricted-row conditional packing
dimension conclusion: neither the coefficient scopes nor the dimension
notions are interchangeable. FHE4 does not give a density, a uniform
beta-Frostman constant for each individual time, or common-color overlap.

If the L1-in-time mode bound is also available with exponent alpha,
the spatially time-averaged measure h^(-1)int_h^(2h)mu_t dt has Fourier
decay |xi|^(-alpha) times the same harmless logarithm. Its Riesz energy
is consequently finite for beta<min(2alpha,d). This stronger exponent
concerns that TIME MIXTURE only; it does not improve FHE4 for its
individual time slices.

## 4. Countably many outgoing bands: the original row and FMP

Let B_j, j>=1, be countably many disjoint even Borel mark sets. They
need not have finite total intensity, and each individual set may
reach the infinite-activity origin. Let n_j,zeta_j be finite vectors,
with n_j integer in the periodic version. Define the ONE original row

    q(r,x,v,w)=a0+epsilon sum_(j>=1) 1_(B_j)(w)
                         cos(n_j.x+(zeta_j-r n_j).v),
    |epsilon|<a0.                                      (FHE5)

At a fixed w at most one summand is nonzero. Therefore this is Borel,
increment-even, and lies in [a0-|epsilon|,a0+|epsilon|]. For fixed r,w
it is continuous in the phase state, with no uniform modulus required.

It is exactly an FMP1 row: on B_j take the subprobability kernel

    Gamma_(r,w)=delta_(n_j,zeta_j-r n_j),

and take Gamma=0 off the union. The bounded complex multiplier is the
constant sign of epsilon, with amplitude |epsilon|. The countable
assignment is Borel. Its kernel mass is at most one, and its physical
mark dependence is even. No frequency moment is needed.

FMP-A therefore supplies, for every initial probability and deterministic
starting time, a UNIQUE conservative cadlag martingale law for this
full original generator, with continuous X and X'=V, together with its
Borel strong Markov family. This is precisely where uniqueness and an
all-laws assertion are paid. They do not follow merely from tightness
or from the numerical bounds of the finite-band approximants.

## 5. Finite-band approximation uses weighted mark mass

For an explicit connection to finite physical activity put

    E_m=(union_(j<=m)B_j) intersect {1/m<|w|<m},
    q_m=a0+1_(E_m)(q-a0).

The E_m are increasing, even, and have finite stable intensity. Each
q_m is a finite-band FHR row with the same structural reserve. The
omitted quantity that tends to zero is

    e_m=|epsilon| int_((union B_j)\E_m)
                                    min(|w|^2,1)nu_sigma(dw) ->0. (FHE6)

This follows from the integrability of min(|w|^2,1) against the full
stable measure and monotone exhaustion. The unweighted omitted jump
intensity may remain infinite for every m and is not used.

For every compactly supported smooth phase test phi,

    sup_(r,z) |A_r^(m)phi(z)-A_r phi(z)| <= C_phi e_m.   (FHE7)

The proof is the ordinary second-difference bound and |q-a0|<=|epsilon|.
No derivative, Fourier moment or modulus of q enters. The global
transport terms agree exactly.

To identify actual laws, use the uniform stable upper-compensator
maximal estimate FMP6 for the q_m processes. It gives tightness and
compact containment exactly as in FMP Sections 3--4. For fixed r,
A_r phi is continuous in state by the same weighted dominated
convergence. In a Skorokhod representation, states converge at almost
every time; FHE7 followed by that state continuity passes the integrated
generator at the SAME physical time. The bounded compact-test martingale
identities pass, and the limit retains X'=V. Thus every limit solves
the original FHE5 martingale problem.

The inherited FMP-A uniqueness just invoked identifies every subsequence
with its unique full law, so the whole q_m sequence converges in law on
each finite path horizon for each fixed initial probability. This is a
qualitative convergence statement at one fixed row/start. No uniform
convergence rate over varying coefficient families is asserted.

The spatial paths of the limit are continuous. Hence every fixed-time
spatial characteristic function converges, and Fatou passes FHR2--3
with their unchanged structural constants. For signed finite initial
measures, apply the same argument to the positive and negative parts,
or use the Borel family and bounded convergence. The Riesz-energy
conclusions apply to positive data as in Sections 2--3.

Alternatively FMP-B supplies the exact full-activity positive word
expansion directly. The FHR clock/history argument then routes the
full physical mark into its countable label, with identical output-only
routing in its seminorm step; Tonelli handles the countable choices.
This gives the same extension without treating a formal expansion as
an independently constructed law.

## 6. Exact scope of the extension and provenance

The full-activity countable outgoing class and the corresponding
single-mode bounds were already contained in the broader FMP-A/B and
FMP14. The explicit FHE6--7 approximation verifies how the newly
reconstructed history mechanism lands on that SAME original law; it
does not claim a new existence theorem or a larger coefficient class.

FMP14 additionally handles arbitrary timewise Fourier-measure routing,
whereas the FHR history proof as presently written uses fixed outgoing
labels. FHE2--4 apply to the broader inherited FMP14 conclusion with
its structural exponent, regardless of which proof of mode decay is used.

The static FST26 companion, blob
`edb9153fd0014ce5ad07adbdbce46a678c7a5c36`, is a separate candidate
timewise single-mode statement. If that statement is independently
accepted, the same weighted-mark exhaustion applies to static countable
rows, and its squared mode bound yields pointwise Riesz energy for
beta<2alpha/(1+sigma). That conditional addition is not needed for
the proved FHR/FMP mixed-time implication here.

The missing unweighted spatial column, native source/trace and
common-coefficient overlap estimates remain missing. Neither a positive
Hausdorff dimension nor the unique full-law construction resolves the
unrestricted classical Holder target.
