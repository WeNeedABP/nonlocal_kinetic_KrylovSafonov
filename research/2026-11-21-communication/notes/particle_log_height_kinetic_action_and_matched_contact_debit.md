# LKA36 — Log-height kinetic action and a matched true-contact debit

21 November 2026 UTC. Author: `/root/height_particles`, jointly developed
with `/root` after the TCM36 increasing-curvature calculation.
**Auxiliary classical-contact theorem for 1<sigma<2; independent audit
requested. No complete communication argument is asserted.**

A kinetic deterministic control action replaces the isotropic curvature
schedule. Applying it to log(1+epsilon F), then returning to the original
height scale, makes its shrinking-age debit match WTA36's positive
original-row affine cost at a genuine product maximum. The matching
holds for every original even row. It does not turn that contact
identity into an ordinary averaged source inequality.

## 1. The action is directed from a relative state to zero

Fix 1<sigma<2 and let beta=sigma/(sigma-1)>2. For gamma>0 define

    L_gamma(u)=gamma^(-1/(sigma-1)) |u|^beta/beta.

For h>0 and d=(x,v), let C_h(d) be the minimum of
`integral_0^h L_gamma(u(s)) ds` over controls with

    X'=V,       V'=u,
    (X(0),V(0))=(x,v),       (X(h),V(h))=(0,0).       (K1)

This is the action TO zero, rather than the action from zero to d.
That distinction determines the transport sign below. The endpoint
constraints are equivalently

    integral_0^h u(s)ds=-v,
    integral_0^h s u(s)ds=x.

Strict convexity and coercivity on this finite-codimension affine
subspace of L^beta give a unique minimizing control. Finite-dimensional
convex duality gives the exact formula

    C_h(x,v)=sup_(xi,eta) {
       xi.x+eta.v-(gamma/sigma) integral_0^h
                                  |eta-s xi|^sigma ds }. (K2)

The dual integral is strictly convex and coercive on phase covectors.
Its Hessian is positive definite away from the zero covector. The
possible singularity at eta-s xi=0 is integrable in s because
sigma-2>-1. On each normalized covector sphere this Hessian is bounded
above and below by positive constants: near a zero, |xi| is bounded
away from zero, while away from zeros the integrand is smooth; the
lower bound also follows from the positive quadratic form
`integral |delta eta-s delta xi|^2 ds`. Thus C_h is C2 away from zero.
Its homogeneity beta>2 makes it C2 at zero as well, with zero Hessian.
In particular all first derivatives used below are classical.

At the optimizer in K2 write xi=grad_x C_h and eta=grad_v C_h.
Differentiating in h and using the eta derivative of the dual integral
gives

    partial_h C_h=-(gamma/sigma)|eta-h xi|^sigma,
    v.xi=(gamma/sigma)(|eta|^sigma-|eta-h xi|^sigma).

Consequently the exact Hamilton--Jacobi identity is

    partial_h C_h-v.grad_x C_h
                       +(gamma/sigma)|grad_v C_h|^sigma=0. (K3)

If h=T-t and a,z both move by free kinetic flow, their difference has
derivative d_x'=d_v, d_v'=0. Therefore

    (d/dt) C_(T-t)(a-z)
                =(gamma/sigma)|grad_(d_v) C_(T-t)(a-z)|^sigma. (K4)

The shrinking-age debit is positive and contains exactly the vertical
gradient. There is no additional spatial displacement debit.

## 2. Exact contact geometry and its natural kinetic scale

Holder's inequality applied to the two endpoint constraints gives

    |v| <= C_beta gamma^(1/sigma) h^(1/sigma) C_h(d)^(1/beta),
    |x| <= C_beta gamma^(1/sigma) h^(1+1/sigma) C_h(d)^(1/beta).
                                                               (K5)

Conversely an affine-in-time control meeting the two constraints gives
the corresponding upper action bound, with structural constants.
Equivalently the action has exact kinetic scaling

    C_h(h^(1+1/sigma)X,h^(1/sigma)V)
                         =gamma^(-1/(sigma-1)) C_1^1(X,V). (K6)

Here C_1^1 denotes gamma=1 and h=1. No original jump generator is
applied separately to this superquadratic action. Its exponent
beta>sigma is therefore not a forbidden tail assumption in the
synchronous receiving comparison used next.

## 3. Genuine infimum on the logarithmic height scale

Let F>=0 be a globally finite classical height, bounded for convenience,
with all required original full-tail integrals finite. At every declared
legal contact suppose

    (D+L_k)F<=A,       D=partial_t+v.grad_x,
    lambda<=k(t,a,w)=k(t,a,-w)<=Lambda.                  (K7)

As in TCM36, a bounded smooth minorant equal to the original height on
the eventual contact compact may be used; the original exterior
receiving comparison is favorable. The equality region must be fixed
before using K7 there.

Fix epsilon>0 and h=T-t>0. Define

    R(t,z)=inf_a {log(1+epsilon F(t,a))+C_h(a-z)},
    H(t,z)=(exp(R(t,z))-1)/epsilon,
    U(t,z)=1+epsilon H(t,z)=exp(R(t,z)).               (K8)

The infimum is attained by coercivity of C_h. At any genuine minimizer a
put q=C_h(a-z) and U_F=1+epsilon F(t,a). Then

    R=log U_F+q,       U=exp(q)U_F,
    F(t,a)<=H(t,z),       0<=q<=log U,
    exp(q)<=U.                                         (K9)

In particular H<=M places the contact in the explicit compact described
by K5 with C_h<=log(1+epsilon M). Contact legality is a concrete compact
condition; it is not automatic from a global auxiliary extension.

For every physical velocity increment w, use a+(0,w) as competitor
at z+(0,w). Their relative state is unchanged, so

    U(t,z+(0,w))<=exp(q)(1+epsilon F(t,a+(0,w))),
    H(t,z+(0,w))-H(t,z)
             <=exp(q)[F(t,a+(0,w))-F(t,a)].             (K10)

Every original receiving mark, including its far tail, is present.
No generator of q itself is integrated in K10.

Along a free center characteristic, the corresponding free contact
competitor and K4 give, at a differentiability time of the attained
infimum,

    D H=exp(q)D F(t,a)
                      +(U/epsilon)(gamma/sigma)|grad_v R|^sigma. (K11)

The center gradient is grad_v R=-grad_(d_v)C_h at every differentiable
active contact. Combining K10--K11 at the SAME selected original row
gives the genuine source inequality

    (D+L_(k(t,a)))H
       <=exp(q) A+(U/epsilon)(gamma/sigma)|grad_v R|^sigma
       <=A U+(U/epsilon)(gamma/sigma)|grad_v R|^sigma.   (K12)

One may first use finite physical annuli and then the paired limit.
At a smooth lower test of H, the active branch in K8 is a smooth upper
test; their common tangent and quadratic local bounds justify the
paired integral. This includes the product-maximizing contacts below.
K12 is not obtained by dropping the concavity birth of log(1+epsilon F).
It is the direct exponential comparison K10 with the original F.

## 4. Matching the debit to WTA at a genuine product maximum

Use the WTA36 weight with its structural p=1/q_W>1. To avoid confusing
q_W with the action q, write

    g(H)=T_p(U)/T_p(1),
    b_H=-g'(H)/g(H)=epsilon kappa(U),
    b_R=(U/epsilon)b_H=U kappa(U).

The exact hazard bounds in WTA36 imply

    p U^p<=b_R<=p 2^(1-1/p) U^p.                      (K13)

Let B(t,z)>0 be a smooth test with full receiving logarithmic remainder

    log[B(t,z+(0,w))/B(t,z)]
                   >=zeta.w-c_B|w|^r,
    zeta=grad_v log B,
    max(1,sigma)<r<=2.                                 (K14)

Suppose z is a genuine phase maximizer of g(H)B, and all contacts are
legal. At a differentiable contact its first-order relation is

    zeta=b_H grad_v H=b_R grad_v R.                    (K15)

The same relation holds at a smooth spacetime maximizing test: the
product bound supplies a smooth lower test for H, and an active branch
of K8 supplies the touching upper test, so their first derivatives
agree. This avoids any assumption that the whole infimum is C2.

The exact original product identity, K12, and WTA/WNC give

    (D+L_k)(g(H)B)/(g(H)B)
      >=D B/B-epsilon A b_R
        -(gamma/sigma)b_R |grad_v R|^sigma
        +c_0 |zeta|^sigma U^(p(1-sigma))
        -C c_B^(sigma/r)U^(p(1-sigma/r)).               (K16)

The transformed source bound uses `b_H exp(q) A<=epsilon A b_R`.
At the maximizing contact, K13--K15 give

    (gamma/sigma)b_R |grad_v R|^sigma
       =(gamma/sigma)b_R^(1-sigma)|zeta|^sigma
       <=(gamma p^(1-sigma)/sigma)
                                U^(p(1-sigma))|zeta|^sigma. (K17)

Hence choosing one fixed structural gamma>0 so that

    gamma p^(1-sigma)/sigma<=c_0/2                     (K18)

absorbs the ENTIRE action-parameter debit. The resulting lower bound is

    (D+L_k)(g(H)B)/(g(H)B)
      >=D B/B-epsilon A b_R
        +(c_0/2)|zeta|^sigma U^(p(1-sigma))
        -C c_B^(sigma/r)U^(p(1-sigma/r)).               (K19)

At an interior spacetime maximum of exp(-ell(t))g(H)B, global in the
phase receiving variable, the left side is at most ell'(t). Thus K19
is a precise smooth-contact inequality with a paid shrinking-action
parameter. At a differentiable maximum-value envelope one obtains the
corresponding lower derivative inequality, as in MPC36.

The same original even row is used throughout. No artificial drift or
Doob transform is inserted, and the source height remains F at its
genuine contact. In contrast, without the maximizing relation K15 the
gradient debit in K16 remains present and is not controlled by this
argument.

## 5. The moving native finite-level gap

Suppose the two original native heights have the saved same-time pair
gap: contacts with F_0,F_1<=M have kinetic separation at least
`c_1 exp[-C_1(M+1)]`. Apply K8 to each height with the same h,gamma,
epsilon. By K9, a center with H_i<=M has a contact with F_i<=M.
For the standard same-time kinetic metric, K5 gives the error bound

    d_0(a_i,z_i) <= C h^(1/sigma) [
       gamma^(1/sigma) (log(1+epsilon M))^(1/beta)
       +gamma^(1/[sigma(1+sigma)])
                    (log(1+epsilon M))^(1/[beta(1+sigma)]) ]. (K20)

Thus the two center sublevels retain the original exponential gap
minus twice the displayed error. The original native alpha limit is
taken at each fixed h and compact before this conclusion is used.

In particular put tau=log(1/h) and M=kappa tau, with fixed epsilon.
If C_1 kappa<1/sigma, the K20 error is a power h^(1/sigma) times
powers of log tau, while the original gap is a constant times
h^(C_1 kappa). It is eventually smaller than half the gap. Unlike
one fixed quadratic curvature, this action gives a concrete moving
finite-level geometric approximation at all sufficiently small ages.
Its moving-parameter debit is precisely the one paid in K17--K19 at
true product contacts.

## 6. Exact unresolved interfaces

K12 contains a positive gradient source. Consequently this note does
not construct an actual cohort satisfying the old optional inequality
with only source A, nor may one insert H from K8 into an existing HSP
law. K17 pays that term only at the declared maximizing contact.
An arbitrary Bayes first-variation integral does not satisfy K15.

The observer's material derivative D B is also still literal. For the
causal hard-cap test it is the adverse complete copy generator, and
MPC36's far-output clock issue remains after K19. A new maximal or
two-colour contact comparison must supply that missing interface.
The result proves no fixed-terminal density bound, no normalized
current inequality for arbitrary priors, and no target regularity.

The restriction sigma>1 is essential to the finite superlinear control
cost beta=sigma/(sigma-1). No sigma<=1 extension is asserted here.

## Exact antecedents and development

* TCM36 v2, `direct_true_infimum_center_laws_and_one_sided_activity.md`,
  `6053c6df65714f6b8a303012dfe47022b820d2f5`: true infimum contacts and
  their synchronous original-receiver comparison.
* WTA36, `particle_weibull_tail_height_affine_coercivity.md`,
  `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`.
* WNC36, `particle_weibull_nonaffine_original_row_cost.md`,
  `6a6f7d885c48c8fb4185272a5f4b9380f4d5afb9`.
* MPC36, `particle_maximal_product_contact_and_exact_copy_clock.md`,
  `969dcbd8b3f37d7f658d76d65c786cfe64a8c697`: the separate literal
  maximal-product and observer-clock identity.

Root proposed the dual power beta and the kinetic control action after
the isotropic full-gradient/vertical-gradient mismatch was identified.
Root and this author independently derived the logarithmic height
adaptation and its matching b_R power. The exact directed-action sign,
dual formula, full receiving comparison, and moving native gap are
written out here. An independent audit is still required.
