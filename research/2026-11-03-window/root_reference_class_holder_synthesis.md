# Sharp reference-class Holder theorems and the budget scaling corollary

Date: 3 November 2026. Author: /root.
Status: synthesis of independently audited proofs, plus the endpoint
extension of the audited scaling lemma. The unrestricted target is unresolved.

This note gives one concise theorem interface for the strongest
coefficient-class conclusions of this research window. Complete proofs,
exit conventions and audits remain in the linked files named below.

## RHT1. Exact hypotheses

Put sigma=2s and alpha_*=sigma/(1+sigma). Retain the target's domain,
bounded exterior norm M, bounded forcing norm H, original measurable
increment-even stable-comparable kernel, and the QHT/KQH classical
stopped-test convention (in particular their local C1(t,x), C2(v)
sufficient convention). No classical derivative norm enters an estimate.

The EXTRA premise is one deterministic measurable even additive
reference a(t,w), independent of x,v, with the same structural bounds.
Let k be the original normalized row and

    b(t,x,v)=integral |k(t,x,v,w)-a(t,w)|^2 |w|^(-d-sigma) dw.

Set the discrepancy to zero outside the equation region using the
same extension as QHT/KQH. Retain their essential-data repair and
their EXACT backward additive reference, X'=-V. Suppose, for every
permitted reference start and restart,

    E_R integral_0^h b(t-u,Z_u) du <= B h^theta,
    0<h<=u_0,   0<theta<=1,                            (RHT1)

where u_0 is fixed and positive. Constants below may depend on u_0.
A uniform pointwise b<=B supplies RHT1 with theta=1.

## RHT2. Conclusions

If 0<theta<1, then for EVERY alpha in (0,alpha_*),

    ||f||_(C^alpha((1/2,1)xB_(1/2)xB_(1/2)))
      <= C_(theta,alpha) [
           (1+B^[alpha(1+sigma)/(sigma theta)]) M + H ].
                                                        (RHT2)

If theta=1, the endpoint itself holds:

    ||f||_(C^alpha_*((1/2,1)xB_(1/2)xB_(1/2)))
                       <= C [ (1+B) M + H ].          (RHT3)

The constants additionally depend only on d,sigma,lambda,Lambda
and the fixed interior margins. These are full Euclidean Holder
estimates. At sigma=1 an intermediate velocity estimate is Zygmund,
but alpha_*=1/2 is an ordinary Holder exponent.

For 0<theta<1 the pure endpoint generally fails; the sharp near-endpoint
modulus is recorded in RHT6 below. No action or reference premise is
inferred from the unrestricted kernel bounds.

## RHT3. Proof dependencies and the endpoint scaling step

The exact full original row is first constructed by QHT/KQH's
quadratic likelihood, with the required occupation absolute continuity.
QHD supplies local dyadic smoothing without a global equation.

VBA/KVB use the actual original payoff variance to cross velocity
regularity sigma/2. KIB then splits the mark integral, combining
quadratic discrepancy on small marks with bounded contrast on larger
marks. Once velocity regularity beta=delta sigma exceeds sigma/2,

    |(L_k-L_a)f| <= C A b^(1-delta).

Reference concavity gives approximation exponent
delta_next=delta+theta(1-delta). Finitely many steps yield every
strict subendpoint, with finitely many fixed interior buffers.
That proves a unit-budget version of RHT2.

For theta=1 the same reference potential gives an O(h) local
approximation. EHT proves direct weak-sigma tails for EVERY normalized
additive kernel derivative, using a Schwartz small-jump factor and
a compound-Poisson large-jump factor. These tails pay the local
off-diagonal error at order h exactly. Dyadic position smoothing
and a subcritical velocity-moment time comparison prove the unit-
budget endpoint RHT3.

SBC's kinetic scaling normalizes a general budget. Choose a fixed
small r_0 with r_0^sigma<=u_0 and then

    r=r_0 min(1,B^[-1/(sigma theta)])

(with r=r_0 at B=0). The Galilean kinetic map transforms the action
density to b'=r^sigma b and the Kato budget to B r^(sigma theta).
Every transformed reference restart corresponds to an original
restart, and zero extension outside the smaller box only decreases
the nonnegative discrepancy. Thus the unit-budget theorem applies
even when the original premise was stated only up to u_0.

For a sufficiently close pair, use one common tilted interior box
ending at the later time. The normalized pair distance is at most
C times its Euclidean distance divided by r^(1+sigma). The transformed
forcing is r^sigma H. Consequently the Holder seminorm is bounded by

    C [ M r^[-alpha(1+sigma)]
                         + H r^[sigma-alpha(1+sigma)] ].

For alpha<alpha_* the forcing exponent is positive. At alpha=alpha_*
it is ZERO. Hence the abstract SBC argument also applies at that
endpoint as soon as EHT supplies the unit-budget input; no endpoint
limit of subendpoint constants is taken. This proves RHT2--3.
Farther pairs use boundedness alone, without a covering-number factor.

## RHT4. The endpoint is the maximal possible exponent for this norm

For one fixed constant stable row, ASX constructs the smooth stationary
family

    f_r(t,x,v)=r^sigma chi(v/r) cos(x_1/r^(1+sigma)),
    h_r=v dot grad_x f_r-L_v f_r,

where chi is fixed smooth compactly supported with chi(0)=1.
Stable scaling gives uniformly bounded h_r and bounded exterior f_r.
At v=0, two interior x points separated by pi r^(1+sigma) differ
by 2r^sigma. Their alpha-Holder quotient therefore diverges for
every alpha>alpha_*.

Thus RHT3 reaches the largest exponent permitted by the exact
bounded-forcing estimate, already within the additive class.
This benchmark does not refute the target's request for some
positive exponent, and does not establish RHT1 for arbitrary rows.

## RHT5. The sublinear-Kato endpoint genuinely fails

The independently audited radial counterfamily RKE now proves the
missing endpoint distinction in EVERY dimension. For any fixed
0<theta<1 and strict contrast lambda<Lambda, it supplies one fixed
Kato budget B and reference, uniformly bounded classical solutions
and actual forcings, while their C^alpha_* seminorms diverge.
Thus the strict exponent in RHT2 cannot generally be replaced by
its endpoint. This is a counterexample only to that stronger
endpoint assertion, not to the original positive-exponent target.

The mechanism is explicit: a regularized radial background
rho^sigma log(e/rho) sin(log(1/rho)) has signed stable residual
O(log(e/rho)). An even annular sign has response of order the
SQUARE of that logarithm. A bounded coefficient correction cancels
the exact residual of this background plus a spatial oscillation
r^sigma log(e/r) cos(x_1/r^(1+sigma)) localized to |v|<r.
Its action is bounded by C|v|^(-p), p<min(d,sigma), giving a fixed
positive power-Kato budget. The spatial endpoint quotient grows
like log(e/r). Every receiving value and the actual bounded forcing
are specified in the proof.

Exact RKE source: communication_radial_power_kato_endpoint_counterfamily.md,
23bd930499faa6e70a13e0231162982dad93a31d; independent audit
alternative_audit_radial_endpoint_counterfamily.md,
2b7490434d7d1919da48599c2d249961e59d4deb. The earlier angular proof
communication_power_kato_endpoint_counterfamily.md,
fc477139c1088c15d8108c4c39cfd9f0a9dccafc, remains as a separately
audited d>=2 construction with exact zero response to its spatial bump.

## RHT6. Sharp squared-logarithmic endpoint modulus in every dimension

The later quantitative QKM/SLM proof retains the exact defect recurrence
q_(j+1)=(1-theta)q_j and uses summable polynomial interior buffers.
For rho equal to the Euclidean distance of a sufficiently close interior
pair and T_rho=loglog(e^e/rho), set

    c_theta=1/[2|log(1-theta)|].

For arbitrary budget MBS proves

    |f(z)-f(z')| <= C[(1+B^(1/theta))M+H] rho^alpha_*
       exp(c_theta T_rho^2+C T_rho log(e+T_rho)).

Thus every strictly larger coefficient than c_theta in front of
T_rho^2 supplies a uniform modulus. MBS uses SBC to normalize the budget and gives the displayed
separate data/forcing dependence without changing the leading
coefficient. Its exact source is communication_sharp_modulus_budget_scaling.md,
afc10840e6353471841f55b8d84a7b72f5b1aa3d, audited in the final root receipt. No endpoint limit of exploding Holder
constants is taken: each scale uses finitely many checked iterations.

KRL uses the smooth kinetic radius
rho_r=(|x|^2+(|v|^2+r^2)^(1+sigma))^(1/[2(1+sigma)])
and a fully specified annular correction to construct a uniformly
bounded classical family at a FIXED power-Kato budget. Its spatial
endpoint quotient grows like exp(c[loglog(e/r)]^2) for EVERY
c<c_theta and EVERY d>=1, 0<sigma<2, at any fixed strict contrast.
The joint additive phase density pays the kinetic action singularity,
removing the earlier velocity-only dimension restriction in SLM.
Choosing c between a proposed smaller coefficient and c_theta proves
failure for every leading coefficient below c_theta. CKL additionally gives the explicit lower factor
exp(c_theta T^2-beta T log T-C_beta T) for every
beta>1/|log(1-theta)|, with all complete-PDE and budget properties
retained. BCL sharpens that constructive lower bound to beta=1/|log(1-theta)|
with a finite negative linear remainder. Its final source is
alternative_critical_second_order_boundary_lower.md,
e9da7534758895ceb81801f6cb2f98a58fd83df1, independently audited in
656f2f46c7a61862cd187a3068fb36cbc43b44bf. The exact second-order
upper modulus and optimal lower-order factor remain unresolved.

Exact sources: QKM communication_quantitative_kato_endpoint_modulus.md,
591ebd35b6b8b61cfb16a30721a64ccbddfa0bab; SLM
communication_sharp_leading_kato_modulus.md,
a5f7a40c9a48854db4cb92f3ca12b0ea196fcfb5; KRL
communication_kinetic_radius_sharp_modulus_lower.md,
8b43eac7a29746953277599d9d362edb363e58a1. Independent audit receipts
and the root reconstruction are indexed in SOURCE_INDEX.md.

The critical-leading lower refinement is
communication_critical_leading_kato_lower_modulus.md,
f396e154f9bfa550a06532c3067e3e5df8b1e95c.

## RHT7. Linear Kato is exactly the bounded-action class

LKB proves that the ALL-start, ALL-small-time bound
E_R integral_0^h b<=Bh is equivalent to b<=B almost everywhere,
with the SAME B. Its adjoint approximate-identity argument uses
Lebesgue-preserving additive kinetic translations and nonnegative
truncations of b; it requires no regularity of the time-dependent
reference coefficients. Conversely the positive-time additive
phase density pays essential-null sets. A power greater than one
forces b=0 almost everywhere. Thus the linear-Kato endpoint does
not silently enlarge the bounded-discrepancy class.

Exact source: communication_linear_kato_equals_bounded_action.md,
1065865cfd114e23a1a984cd6caf46db8de1d2f4; independent audit
alternative_audit_linear_kato_scope.md,
5bd06f7f4bd7ead8fc949d3c6f876b8431f0339e.

## Exact proof and audit versions

- QHT: root_quadratic_reference_classical_holder.md,
  a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5.
- KQH: communication_reference_kato_quadratic_holder.md,
  e73a5d4ce6ca4801ca17d75a5edf3389830396ff.
- QHD: root_local_dyadic_additive_holder_upgrade.md,
  d9d72ba92d94f6f17b1a8e6c1a011084a4dd6b5c.
- VBA: communication_variance_bootstrap_quadratic_holder.md,
  936cac40116b754cb58a40648755773ddd6a4080.
- KVB: communication_kato_variance_bootstrap_holder.md,
  71004e62d0250ecbdf085528bdcd3e519d48b8aa.
- KIB: communication_kato_contrast_interpolation_bootstrap.md,
  5c5841ffb8d09a35df417b691290083c14a2ed7b.
- EHT: communication_weak_tail_endpoint_holder.md,
  4308912ef90a1fefba7e82ff06bc8e6c334bd52b.
- SBC: root_kinetic_scaling_of_reference_budgets.md,
  7d56cb7dd5b56a0d5c4edcc6b714bc1c08577c72.
- ASX: root_additive_spatial_exponent_sharpness.md,
  f3167edc3368add0b492277575cdf33febbdbea9.
- Independent KIB/SBC audit:
  alternative_audit_kato_interpolation_and_budget_scaling.md,
  919fc3e7f969b3b0561bad230da1a38f2dc3dc49.
- Independent EHT audit: alternative_audit_weak_tail_endpoint_holder.md,
  c9ed8aaf889e09b9a427db8071c3544183abe29e.
- Independent ASX audit: communication_audit_additive_exponent_ceiling.md,
  c05b1bcd27bca853e765e019178f945df92d39c8.
- Root KIB/EHT audit: root_audit_kato_iteration_and_additive_endpoint.md,
  590ea44d42feaab7dc409c28f6e9ca8ade23d594.

These are mathematical reviews of the stated arguments, not formal
verification. The original target text remains verbatim in checkpoint.md.

