# The geometric receiver prior has an all-couplings spacetime log budget

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary implication, reconstructed from the frozen
inputs below; independent audit requested. It strengthens the exact
receiver-prior interface, not the original communication theorem.

The geometric weighting was proposed by `/root` and proved as GRS by
`/root/scalar_defect`. The underlying logarithmic record argument is
inherited STE/LNM; hierarchical log-to-Dini matching was already proved
in LDB/LDN. No priority is claimed for those mechanisms.

## GJL1. Inputs and one common joint field

Fix a finite physical horizon [0,T] and a bounded receiving velocity ball
B. Use the actual common-row NCF/SSN laws and GRS's marked count N,
weight W=2^(-N), positive continuous velocity weight h(v), and priors

    nu_(alpha,i)(dt,dx)
       =E[W_t h(V_t) 1_(I=i) delta_(X_t)(dx)]dt,
    b_alpha(t,x)=int_B r_B(v) clip_[0,1]G_alpha(t,x,v)dv.

GRS2.4 gives, with one fixed C_D,

    sum_i int |b_alpha-i| dnu_(alpha,i)<=C_D alpha.       (GJL1.1)

Their total mass is at most T, and each tagged mass has a uniform
positive lower bound. These facts concern this exact weighted prior.

Write sigma=2s and p=1+sigma. STE's exact spacetime gauge is

    rho(z,z')=(|dt|^(8/sigma)+|dv|^8
        +|dx-dt(v+v')/2|^(8/p))^(1/8).

At the SAME receiving velocity v in B, for
ell=|t-s|+|x-y|<=1,

    rho((t,x,v),(s,y,v))<=C_B ell^(1/p).              (GJL1.2)

Indeed |dt|^(1/sigma)<=ell^(1/p), and
|dx-dt v|<=C_B ell. NCF's range map has Lipschitz constant
1/(1-2alpha)<=1+4alpha for alpha<=1/4. Compose it with STE's
1+C alpha modulus and use C_B^alpha<=1+C'_B alpha on the fixed
admitted alpha interval. Averaging at the SAME v gives

    |b_alpha(t,x)-b_alpha(s,y)|
                <=(1+C_M alpha) ell^(alpha/p).      (GJL1.3)

This is a joint spacetime statement. No weak passage of conditional
same-time couplings is being assumed. One may equivalently use the
Euclidean norm on R^(d+1); norm equivalence raised to alpha merely
changes C_M. In the remainder ell denotes the displayed sum norm.

## GJL2. Every prelimit partial coupling has a truncated log bound

Let pi_alpha be ANY nonnegative partial coupling with marginals bounded
by nu_(alpha,0), nu_(alpha,1). Its mass is at most T/2. Put
d_0(z)=b_alpha(z), d_1(z')=1-b_alpha(z'). For ell<=1,

    1-ell^(alpha/p)
       <=d_0(z)+d_1(z')+C_M alpha ell^(alpha/p).

This follows from 1-d_0-d_1=b_alpha(z')-b_alpha(z), even when that
difference is negative. Consequently

    int [1-exp(-(alpha/p)log^+(1/ell))]/alpha dpi_alpha
                         <=C_D+C_M T/2=:C_*.        (GJL2.1)

The integrand equals 1/alpha on the diagonal. It is continuous there
with this value, so no diagonal convention is left implicit.

For every fixed L>0 define

    c_(alpha,L)=[1-exp(-alpha L/p)]/(alpha L).

The function (1-exp(-u))/u is decreasing on u>0. Hence the integrand
in GJL2.1 is at least

    c_(alpha,L) min(log^+(1/ell),L),

including ell=0. This proves a bound for EVERY partial coupling,
uniform for each fixed truncated depth, with
c_(alpha,L)->1/p as alpha decreases to zero. It also bounds depths
L<=p/alpha by a structural constant times C_*.

## GJL3. Couplings pass to the actual weighted limiting prior

Retain the marked count and relaxed control in actual path compactness
as in GRS7, and take a subsequence on which

    nu_(alpha,i) -> nu_i

narrowly as finite measures on [0,T] x R^d. Finite count, bounded
continuous h, fixed-time absence of selected jumps, and path tightness
are the precise inputs for this passage. In particular the total
masses converge and the positive tagged lower bounds survive.

For clarity, the elementary lifting fact needed here is the following:
if finite measures mu_(n,i) converge narrowly to mu_i, every partial
coupling pi of mu_0,mu_1 is a narrow limit of partial couplings pi_n
of mu_(n,0),mu_(n,1). To prove it, adjoin one isolated cemetery point
and augment each marginal to one common mass M exceeding all its
total masses. Narrow convergence of these equal-mass measures admits
couplings between the approximating and limiting marginal with bounded
transport distance tending to zero. Disintegrate each such coupling
over the limiting marginal, apply the resulting two kernels to pi,
and discard pairs with a cemetery coordinate. The remaining marginals
are bounded by mu_(n,i). Cemetery loss tends to zero because pi has
none and the cemetery is isolated. The resulting plans converge to pi.
This argument uses only narrow convergence on a Polish space; no
density, optimal plan, or conditional time regularity is required.

Apply this lifting to pi and use GJL2.1 with its lifted pi_alpha. The
truncated cost min(log^+(1/ell),L) is bounded and continuous, including
the diagonal. Narrow convergence therefore gives

    int min(log^+(1/ell),L) dpi<=p C_*.

Monotone convergence as L increases proves the joint all-couplings bound

    sup_(pi<=nu_0,nu_1) int log^+(1/ell) dpi<=p C_*. (GJL3.1)

In particular the two weighted priors have no common part. This
conclusion uses the full all-coupling quantifier, not an independent
product pairing and not merely one record at each chosen scale.

## GJL4. Dini posterior risk and the exact scope of domination

Apply LPD in dimension d+1, using norm equivalence if desired. For any
fixed noise density with one finite positive moment, joint spacetime
posterior binary variance has a finite de/e integral. The same holds
for merely a finite logarithmic noise moment by LDB/LDN's identical
finite-dimensional argument.

In particular choose independent Gaussian time noise and stable spatial
noise. Observing physical time exactly, or retaining the full scalar
kinetic phase copy and extra marked information, only reduces posterior
variance. After the exact substitution e=h^((1+sigma)/sigma),

    int_0^1 R_nu(I | t,Z+G_h,extra observations) dh/h<infinity,
                                                               (GJL4.1)

provided the observed spatial coordinate is centered at X, as in LPD5.
This is the SAME finite prior nu and its actual hidden variables.

If another tagged spacetime occupation is dominated by A nu for one
fixed finite A, its partial couplings inherit the bound multiplied by
A, and the same conclusions follow. Fixed stops confining |V| and N
are examples. Strict positivity of W h gives equality of occupation
null sets with the full original law, hence transfers readability;
it does NOT supply a uniform quantitative domination of the full law.

For one fixed limiting prior the microscopic integral in GJL4.1 tends
to zero. A uniform bound on GJL3.1 does not imply uniform smallness of
microscopic tails over the prelimit family. The explicit compact
countertest in `cutoff_log_risk_microconcentration_countertest.md`
shows why that order of limits must be retained.

## GJL5. The remaining current obligation is unchanged

GRS supplies a positive zero-initial-data population dominated by the
original population, under the exact same prelimit state row. GJL
pays a joint logarithmic/Dini interface for its receiving spatial prior.
SPR pays the positive part of a SIGNED unnormalized passive current by
C R(h)/h. These assertions do not bound CAR's normalized current:
division by R leaves C/h. Nor do they remove the initial fresh-source
uncertainty edge or identify the common row after phase-conditioning
in the alpha limit. Inherited BSD/BRC already show that finite actual
binary information current is compatible with that remaining edge.

Thus this note makes the receiver, joint-time, coupling and limiting
quantifiers explicit. It supplies no scalar forward identification,
no uniform microscopic-current convergence, and no full-target claim.

## Exact source versions

- GRS: `scalar_geometric_receiver_positive_source.md`,
  `a875de766c2b54cf2ec9c53c52ba01395f8d87fc`.
- NCF: `current_common_state_narrow_cap_field.md`,
  `4590b4f1ea7698d90135d2d112aff62c77958577`.
- SSN: `current_saturated_selector_narrow_caps.md`,
  `bf8d3eeedd4af68b9520c275a3cb1a452ccefc33`.
- STE: `../../sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
  `a1de247bcedcfc1a67087f94cacc7252ab3a76b2`.
- LPD: `cutoff_log_coupling_posterior_dini.md`,
  `484dc034eefecd0376ab0d30580301b148cf161e`.
- LDB: `../2026-10-28-continuation/rank_log_transport_dini_label_blur.md`,
  `77bbb229a15e1a8fba87e97ccff2d449c7209c28`.
- LDN: `../2026-10-28-continuation/rank_log_transport_dini_noise_extension.md`,
  `4edb8c5cea96a4e51bebc82d3a9669dc273392f8`.
