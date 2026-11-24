# A small gray cluster defeats a static two-slot enhanced reserve

Date: 24 November 2026 UTC. Author: `/root/reserve_challenge`.
Identifier: **GSO38**.
Status: written proof of a STATIC algebraic obstruction, awaiting independent
review. This is neither an actual-history counterexample nor a counterexample
to the original kinetic PDE target.

## 1. Precise claim and scope

Let `0<sigma<2`, `beta=sigma/2`, `0<p<=1/4`, `m=2/p`,
`k>=1`, and `c=(k+1)/k`. On a finite phase prior `mu`, use exactly
QSE37's two-slot quadratic envelope, canonical off-prior representatives,
Euler source `Psi_i`, native material price `pi_eff,i`, and completed
physical coefficient

    P_Q(z,h)=sum_i [Psi_i(z+hL)-Psi_i(z)
                            -pi_eff,i(z)(v_i(z+hL)-v_i(z))].

The row is any measurable increment-even `lambda<=q(z,h)<=Lambda`;
the full one-dimensional stable measure is `|h|^(-1-sigma) dh`.
The physical direction is `L=e_1` in phase dimension two. Pair `h,-h`
before stable integration. The native energy is the full actual-row energy

    E_v=sum_i int mu(dz) int q(z,h)|v_i(z+hL)-v_i(z)|^2 nu_sigma(dh).

There is NO uniform static inequality of the form QPW37 W7

    P_Q(full stable)+C_0 k E_v
      >=a_0(pk)^beta kappa^(sigma-2)V_Q-C_1 p kappa^sigma mu(1)       (1)

on all such finite priors and smooth disjoint two-slot fields, even if:

- each old color has native mass at least `1/4`;
- `mu(1)=1`, `0<=v_i<=1`, and `v_0 v_1=0` everywhere;
- the gray mass `G=int(1-v_0-v_1)dmu` tends to zero as `O(1/H)`;
- the parameters obey QPW's stated closing range
  `k=p^(-a)`, `H=p^(-b)`, `a<b<1-beta+a beta`;
- the fields are smooth and compactly supported and every physical tail
  remains in the current and energy.

The construction leaves a gray cluster; it does NOT refute a future theorem
requiring an exact finite simplex `sum_i v_i=1` at all source points. It also
does not show that the constructed static prior/fields occur on QSL's native
zero-birth optimized history. Any theorem confined to that history needs
an additional dynamical reason excluding or paying this configuration.

Exact inherited sources:

- QSE37: `research/2026-11-23-selected-repair/notes/potential_quadratic_source_envelope_relative_gap_and_current.md`,
  blob `ffc8eb9089f566b50757e9585d72eb0c371b3139`.
- QPW37: `research/2026-11-23-selected-repair/notes/potential_quadratic_envelope_normalization_and_parameter_window.md`,
  blob `c337495c490be8db08d030dac395896bb9bb237f`.
- MRS37: `research/2026-11-23-selected-repair/notes/potential_moreau_rare_sheet_and_complementary_credit.md`,
  blob `63f163affbac696f8a199e5fdafab0bc5359dc3a`.

The one-slot calculation from MRS is reconstructed below. The new step is
full-stable decoupling with two fixed positive colored cohorts and a gray
defect as small as the proposed native parameter budget.

## 2. Four atoms and genuine smooth receiving fields

Fix `a=(a_1,a_2)` with `a_1!=0`, `a_2!=0`; for example `(1,1)`.
Fix `0<delta<1/2`, let `epsilon=1/k`, and use covariance `Gamma=p I`.
For a transverse separation `T>4|a|`, put

    z_r=0, z_g=a, z_0=(0,T), z_1=(0,2T),
    mu_T=delta epsilon delta_(z_r)
           +delta(1-epsilon)delta_(z_g)
           +(1-delta)/2 delta_(z_0)+(1-delta)/2 delta_(z_1).          (2)

Color zero is one at `z_r,z_0` and zero at the other two atoms.
Color one is one at `z_1` and zero at all other atoms. Thus both original
colored masses are at least `1/4`, while

    G=delta(1-epsilon).                                              (3)

Take disjoint smooth transverse tubes around levels `0,T,2T`, avoiding
the gray level `a_2`. In each active tube the appropriate feature is
`eta_R(x_1)`, with `eta_R=1` on `[-R,R]`, `eta_R=0` outside `[-2R,2R]`,
`0<=eta_R<=1`, and `R>=2+|a_1|`. The other feature is zero there.
The sum is smooth, compact, disjoint, and bounded by one. The gray
physical sheet has both features zero for every physical mark.

Physical jumps preserve transverse sheet. Hence all native feature
increments vanish for `|h|<=R` at every atom and

    E_v<=C_(sigma,Lambda) R^(-sigma),
    k E_v<=C k R^(-sigma),                                           (4)

uniformly in `T,p,delta`. These are complete tail bounds, not truncations.

## 3. Uniform separation of the source optimization

Group the rare/gray pair as block `A`, and the two pure singletons as
blocks `B,C`. Write `P=sum_b P_b`, `A_i=sum_b A_(i,b)` with the original
Gaussian and source weights. For every source vector `0<=s_i<=v_i<=1`,
joint concavity and homogeneity of `x^(1-p)y^p` give

    sum_b int P_b^(1-p) A_(i,b)^p <= N_i(s_i).

Separate subadditivity of the two powers gives the upper error bound

    0<=N_i(s_i)-sum_b int P_b^(1-p) A_(i,b)^p
      <=sum_(b!=c) int P_b^(1-p)P_c^p.                               (5)

Each right-hand integral is bounded by the finite sum of exact Gaussian
affinities

    w_j^(1-p) w_l^p
             exp[-(1-p)|z_j-z_l|^2/2].                              (6)

It tends to zero exponentially in `T^2`, uniformly over the entire
compact source decision set. The quadratic source penalty is unchanged
and strictly convex. Therefore the unique full source optimizer converges
to the unique independent block optimizers. One may also bound its squared
weighted displacement by a constant times the uniform error in (5)/k.

On each pure singleton the limiting source is `s=k/(k+1)=1/c` for its
own color and zero for the other. In block A color one is zero; color zero
is the one-slot rare/gray optimizer from Section 5. The factor delta
multiplies the block objective and does not change that optimizer.

## 4. Decoupling the COMPLETE stable current, not just bounded marks

All active source atoms for either color have first coordinate zero.
Only the gray atom has first coordinate `a_1`. Consequently, for each
nonzero color and every output point,

    partial_1 log R_i=-a_1 theta_g/p,
    0<=theta_g=w_g K_g/P<=1.                                         (7)

Thus the first physical logarithmic derivative of `R_i` is bounded by
`|a_1|/p` and the second by `a_1^2/p^2`, independently of `T` and of the
optimized amplitudes. The corresponding derivatives of `R_i^p` are
bounded by `C` and `C/p`, since `R_i^p<=1`.

For `B_i=K*(R_i^(p-1))`, Gaussian averaging of logarithmic derivatives
and the conditional variance formula give

    |partial_1 log B_i|<=C/p,
    |partial_1^2 log B_i|<=C/p^2.                                    (8)

Near each source atom the native feature is identically zero or one.
At an active atom the canonical representative solves

    s_h+(B_i(z+hL)/k)s_h^(m-1)=1.

Writing `u=log s_h`, `r=1-s_h`, `ell=log B_i`, differentiation gives

    u'=- r/[s_h+(m-1)r] ell'.                                       (9)

The fraction is at most `1/(m-1)`. Its derivative in `s_h` is
`-1/[s_h+(m-1)r]^2`. Since

    s_h r/[s_h+(m-1)r]^3<=C/m,

(8)-(9) imply `|s_h'|<=C`, `|s_h''|<=C/p`. At an inactive atom the
canonical source remains identically zero. The matched Euler source

    Psi_i=c[(1-p)J_i+p k s_i(v_i-s_i)+k(v_i-s_i)^2]

therefore has source-neighborhood second physical derivative bounded
by `Ck/p`, uniformly in `T`. Its global bound is `C(1+k)`, and
`pi_eff,i<=2(k+1)` everywhere.

For each fixed `p,k,delta,R`, the paired completed coefficient is thus
dominated, uniformly in T, by an integrable stable majorant

    C_(p,k,R) min(h^2,1).                                            (10)

Local convergence of J follows from bounded Gaussian integrands.
Local convergence of B at every active receiving sheet follows from a
local active source lower bound for A_i: remote Gaussian contributions
are bounded by affinities (6) multiplied by
`exp[(1-p)(z_l-z_j)_1 h/p]`; their first-coordinate differences are
bounded independently of T. This proves convergence on each bounded
physical-mark interval. At inactive receiving sheets B is immaterial.
The canonical scalar equation is continuous, so its source and Euler
representatives also converge there.

Dominated convergence with (10) now yields convergence over ALL stable
marks, including the singular origin and infinity. In fact the integral
of the absolute difference of paired coefficients converges to zero.
Hence the convergence is uniform with respect to every bounded even row
q, even if q varies with T or is selected from the current.

The Fisher also decouples. Equation (7) bounds its score independently
of T; split integration against the four Gaussian prior components and
use dominated convergence after translating each component. The limiting
pure-singleton Fisher is zero. Thus

    V_Q(mu_T) -> delta V_Q(rare/gray pair).                            (11)

The pure blocks have constant current on `|h|<=R`; their entire remaining
current has absolute value at most `C k R^(-sigma)`. This retains the true
collar receivers and their material subtraction.

## 5. Reconstructed rare/gray calculation

Use the normalized two-atom block
`mu_A=epsilon delta_0+(1-epsilon)delta_a`, color zero one on the rare
sheet and zero on the gray sheet. Let

    A_p=int [epsilon K_0+(1-epsilon)K_a]^(1-p)(epsilon K_0)^p,
    D=exp(-|a|^2/2)>0.

Exact Gaussian affinity and subadditivity imply

    epsilon^p(1-epsilon)^(1-p)exp[-(1-p)|a|^2/2]
      <=A_p<=epsilon+epsilon^p(1-epsilon)^(1-p)exp[-(1-p)|a|^2/2].     (12)

For `k=p^(-a_exp)` with fixed `0<a_exp<1`, `A_p->D`. The scalar
source optimum is exactly

    s_*=k epsilon/(A_p+k epsilon)=1/(1+A_p).                         (13)

The output score is `-a_1 theta_g/p`, and concentration near the gray
Gaussian component gives

    p V_Q -> a_1^2 D/(1+D)^2>0.                                     (14)

For a direct justification, restrict first to `y=a+sqrt(p)xi` with xi
in a fixed Gaussian ball. There `theta_g->1`, and the weighted power
mass tends to `s_*^2 D` times Gaussian mass. The whole weighted power
mass is at most `s_*^2 A_p`; enlarge the ball afterward.

The bounds (8)-(9) and the formulas for Psi give, on the flat rare
sheet, `|Psi'|<=Ck`, `|Psi''|<=Ck/p`; its prior weight epsilon=1/k
cancels k. On the gray sheet only the bounded J term remains. Global
source bounds give, for the paired Euler coefficient,

    int mu_A |Psi(z+hL)+Psi(z-hL)-2Psi(z)|
      <=C min(h^2/p,|h|,1) for |h|<=1,
      <=C for |h|>1.                                                 (15)

The material subtraction is zero for `|h|<=R`; its remaining full
tail costs at most `C R^(-sigma)`. Therefore, for every bounded even row,

    |P_Q(mu_A)| <= C I_sigma(p)+C R^(-sigma),
    I_sigma(p)=1                  if 0<sigma<1,
                 log(e/p)         if sigma=1,
                 p^(1-sigma)      if 1<sigma<2.                      (16)

The integral of (15) is split at p and 1; no small or large physical
marks are removed.

## 6. Choosing the parameters and contradicting the static inequality

Choose fixed exponents

    max(0,2-2/sigma)<a_exp<1,
    a_exp<b_exp<1-beta+a_exp beta.                                  (17)

For sigma<=1 the first lower bound is read as zero. The second interval
is nonempty because its width after a_exp is `(1-beta)(1-a_exp)>0`.
Set

    k=p^(-a_exp), H=p^(-b_exp), delta=p^(b_exp), epsilon=1/k.           (18)

The native gray defect is at most `1/H`, and both colored source masses
stay above `1/4`. The proposed positive right side in (1), before its
error, has size

    delta k^beta = p^(b_exp-a_exp beta),                             (19)

because `kappa^2=1/p` and (14). Its ratios against the actual isolated
current and the allowed error satisfy

    delta I_sigma(p)/(delta k^beta) ->0,
    p^(1-beta)/(delta k^beta)
         =p^(1-beta+a_exp beta-b_exp) ->0.                           (20)

For each p first choose a finite R so large that
`k R^(-sigma)=o(delta k^beta)` along the chosen sequence, and then
choose T so large that the full stable current error and Fisher error
in Section 4 are negligible relative to (19). This is a legal diagonal
selection: p,k,delta,R are fixed before separation is sent to infinity.
It does not exchange a negative-power limit through an uncontrolled tail.

Equations (4), (11), (16), and (20) violate (1), for any proposed fixed
positive a_0 and finite C_0,C_1. The violation is uniform over all bounded
even rows; choosing a raw row that maximizes the static current cannot
repair it.

If bounded phase supports are additionally desired, rescale every phase
coordinate by a common factor rho after choosing R,T. Use covariance
`rho^2 p I`, keep physical direction e_1, and rescale the smooth fields.
The stable current and energy, the Fisher term multiplied by
`kappa^(sigma-2)`, and `kappa^sigma` all acquire exactly the same factor
`rho^(-sigma)`. The violation is unchanged and the support fits in an
arbitrarily prescribed bounded phase ball. The required classical stage
may become fine; uniformity in that stage is precisely part of W7.

## 7. What survives and what to try next

QPW remains a valid CONDITIONAL parameter calculation. The native-history
version of its premise remains open; this note refutes only its blanket
static extension under disjointness, fixed colored cohorts, low gray mass,
and the native-energy allowance. QSE/QSL's constructions and the established
regularity sectors are not affected.

The new obstruction is the ability of an arbitrarily small gray block to
carry an amplified colored Fisher current while being effectively isolated
from both complementary colored cohorts. Small total gray mass cannot be
discarded under that unbounded weight.

A concrete repair worth testing is the third native feature
`v_2=1-v_0-v_1`, giving an exact finite simplex on all source points. The
gray block then has a real complementary active color. Its new value cost
can be bounded by `(k+1)G`, but a source-law/current theorem for the new
three-slot objective and a uniform finite-simplex reserve still require
proof. Soft overlaps of the three features must be tested explicitly.

