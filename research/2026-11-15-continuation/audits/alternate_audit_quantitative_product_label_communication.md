# Independent audit: quantitative product-label communication

Date: 2026-11-15 UTC. Auditor: /root/independent_route.
Abbreviation: **QPA**, version 1.
Verdict: **CHECKED auxiliary theorem**, with no gap found in QPF7--12
under QPF1--5 and the exact RVP representation. This does not certify
an application to the native failure family or the original target.

## Exact version and dependencies reviewed

Read QPF in full:
`../notes/spatial_quantitative_old_product_label_communication.md`,
blob `57772fc8fdc82a2c0552b1bc82f57c2c2b0c28d0`.

The following exact sources were also read in full during this window:

- BFP, `../notes/alternate_finite_box_branch_poincare_for_product_fibers.md`,
  blob `88e053e4f98cef9033cc2f64a1740464663c9db9`.
- OPF, `../notes/spatial_old_product_fibers_force_moment_ellipticity_and_label_rigidity.md`,
  blob `c4d9f88a7c9c197923d7311e15b0b13fe8a15364`.
- RVP, `../../2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md`,
  blob `84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`.
- RLO, `../../2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
  blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`.

This auditor authored BFP; its separate independent audit is
`spatial_audit_finite_box_branch_poincare.md`, blob
`9fb5614a97506f6d83f866dc54c7f34162484d5d`.
The present audit concerns the new cross-path, ground, conditional
randomness and tail steps in QPF, rather than treating self-review of
BFP as an independent verification of that dependency.

## 1. Conditional experiment and the path-tail event

The hypotheses correctly retain conditional independence of V_* from
xi=(S,Y), with the same density r in every fiber. The actual functions
X_t(v), V_t(v), and the endpoint ground are deterministic after fixing
(xi,v). Thus all uses of conditional expectation are on the original
experiment; there is no changed process after restricting to E_L.

The maximal estimate is used only to bound P(E_L^c). On E_L the exact
deterministic integration-by-parts formula gives |A_t|<=2L/h_min.
The B_t bound and the positive lower age delta give a uniform linear
bound on every inverse branch index over J x (-1,1). Hence the
initial-velocity radius R_x(L)=C_x(1+L) in QPF14 is legitimate.

There are at least two branches throughout the old-source strip. Each
branch has Jacobian 1/h and initial velocity in that finite box, so

    p_xi(t,x)>=2 inf_{|v|<=R_x(L)}r(v)/h_max=m_L.

If a receiving cutoff retains that entire box, its spatial pushforward
is exactly the same density on the common rectangle. This is an
identity of the original branch map, not a claim that generic product
births retain any prescribed positive-age density.

## 2. Hidden randomness and removal of the endpoint ground

For every t, the conditional variance identity QPF16 is exact because
I is one fixed random variable and Theta(t,X_t(v)) is measurable given
(xi,v). The variance s_xi^2(v) therefore appears without an omitted
time-dependent error or a change of label.

BFP is applied at R_0=max(R,R_x(L)). Its larger receiving box R_1
contains all velocities needed both for its branch comparisons and
for the subsequent common-rectangle comparison. On E_L, all endpoint
velocities associated with that box satisfy

    |V_t|<=R_1+2L/h_min.

The compact ground minimum gamma_(L,R) is therefore a valid lower
bound on precisely the actual risk terms that are used. The first
bound in QPF19 drops the nonnegative conditional-variance piece. The
second integrates the time-independent conditional variance over J
and uses the same lower bound on the smaller box |v|<=R. Both factors
gamma^(-1) and |J|^(-1) are paid correctly. No global unweighted risk,
moment assumption or regularity of g is required.

## 3. Common-rectangle comparison

QPF20 first integrates |Theta-c_xi|^2 against p_xi on the rectangle.
The retained inverse-branch identity allows its replacement by the
corresponding initial-velocity integral. Dropping the restriction
X_t(v) in (-1,1) only enlarges that nonnegative integral. The squared
triangle inequality and the BFP bound then yield exactly

    H_(L,R)=(2/m_L)(1+|J| C_0).

The number c is the deterministic average of ONE common decoder over
ONE common rectangle. Jensen therefore gives QPF21 for every good
conditional path, without comparing different representatives of a
path-dependent decoder. QPF22 follows with its factor two on both
the within-path variance and the squared mean difference. The
receiver mass on the retained compact is at most one, as used there.

Adding the conditional-variance term and integrating over E_L gives
exactly the coefficient A(L,R) displayed in QPF18. On the complement,
|I-c|^2<=1. The union bound pays the path tail and the ORIGINAL receiver
tail. In fact the union bound does not need independence of those two
events; the receiver marginal r, already assumed, is enough. No hidden
extra factor or renormalized good-event probability is required.

Finally Var(I)<=E|I-c|^2 is valid for this deterministic c. This proves
QPF7 and its fixed-balance positive-risk consequence QPF9. The
constant is uniform over exactly the family with the common stated
strip, receiver, ground and maximal-estimate constants.

## 4. Polynomial exponents

The three growth estimates are correct:

    m_L^(-1) <= C(1+L)^(m+1),
    C_0 <= C(1+R+L)^(m+4),
    gamma_(L,R)^(-1) <= C(1+R+L)^nu.

Inserting them in A pays the product of these factors, with the lower
order terms absorbed. For L=R=B this gives exponent

    a=(m+1)+(m+4)+nu=2m+5+nu.

The two excluded tails are bounded by C B^(-b), b=min(m,sigma).
Balancing B^a risk against B^(-b) gives kappa=b/(a+b). For m=sigma
and nu=1+sigma the denominator is 6+4sigma, as QPF12 states. The
risk-zero and risk-at-least-one cases were separately handled and
need no unstated optimization limit.

## Scope verdict

The quantitative theorem is stronger than merely excluding an exact
immutable spatial bit: it excludes asymptotically exact common spatial
decoding of labels with a fixed nonzero variance under any fixed
admissible endpoint ground. It preserves the outgoing singularity
and the lack of conditional velocity density in the inherited example.

The exact branch representation, independent initial-velocity coordinate,
and continuum of common-output comparisons remain essential. QPF does
not prove those premises for native source descendants. No generic
same-law coupling or FST/OBV derivative trace has been certified here.
