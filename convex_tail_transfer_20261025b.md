# Convexity transfers the high-power coupled barrier to the original collision law

Date: 2026-10-25. Author: `/root/rank_spread`.
Status: complete auxiliary candidate, author checked; independent review requested.
Scalar velocity d=1. This is a collision-side inequality for product-averaged
posterior entropies. It does not assert the corresponding pointwise bound
for the independent-coordinate joint generator, and does not pay physical
transport in the kinetic equation.

Dependencies: TTC1, TTC3--4 in `tail_transport_coupling_20261025b.md`;
the positive Gaussian perspective identity in BCS/CIE. The argument below
also states that identity directly. No actual shared-clock process is needed
for this algebraic transfer.

## CTT1. Convex inverse-spread perspective and its derivative

For a finite positive velocity measure f of mass m>0, pi=f/m, beta>0,
epsilon>0, and N>=2, set

    R_epsilon(V)^2=epsilon^2+sum_i |V_i-Vbar|^2,
    Phi_(beta,epsilon)(f)=m E_(pi^N) R_epsilon^(-beta).

Set Phi(0)=0. This functional is convex and degree-one homogeneous for
every beta>0. Indeed

    exp(-t sum_i|V_i-Vbar|^2)
       =sqrt(Nt/pi) integral_b product_i exp(-t|V_i-b|^2)db,

and the Laplace representation of a negative power writes Phi as a positive
mixture of m^(1-N)Q^N, where Q=int exp(-t|v-b|^2)df(v). These are convex
perspectives of Q^N. The regularization also gives 0<=Phi<=m epsilon^(-beta).

For a signed mass-zero perturbation g, its derivative is

    D Phi(f)[g]=N integral psi_f(v) dg(v),
    psi_f(v)=E_(pi^(N-1))
                  R_epsilon(v,V_2,...,V_N)^(-beta). (CTT1.1)

The function psi_f is globally bounded C2 with derivative bounds depending
only on epsilon,beta,N. This follows by differentiating the regularized
radial kernel before averaging. For a general perturbation the usual
normalization derivative is added, but every Markov update below preserves
mass, so CTT1.1 is the exact derivative used here.

## CTT2. A finite Markov update dominates its tangent

Freeze any measurable scalar even kernel K(v,w) satisfying the original
stable bounds lambda,Lambda. It may also depend on frozen time, position,
or any external parameter. Let T_v be its odd bi-Lipschitz tail map from
TTC1. For q>0 define the mass-preserving Markov operator P_q on measures by

    integral phi(u)d(P_q f)(u)
       =integral E phi(v+T_v(sqrt(q)G))df(v).

At this fixed kernel rule, P_q is linear in f; arbitrary dependence of T_v
on v causes no problem. Convexity gives the exact tangent inequality

    D Phi(f)[P_q f-f] <= Phi(P_q f)-Phi(f).         (CTT2.1)

The right side is the N-sample simultaneous update:

    Phi(P_q f)-Phi(f)
       =m E_(pi^N) E_G
          [R_epsilon(V_1+J_1,...,V_N+J_N)^(-beta)
                                -R_epsilon(V)^(-beta)],
    J_i=T_(V_i)(sqrt(q)G_i),                       (CTT2.2)

with independent Gaussian marks conditional on q and the sampled velocities.
Thus TTC's pointwise heat-martingale argument applies to this expression,
even though the target derivative on the left will be an independent-
coordinate infinitesimal collision derivative.

## CTT3. Exact collision-side high-power inequality

Keep l,L from TTC1 and choose N so that

    l^2(N-1)>=2(beta+2)L^2.

Let L be the original scalar nonlocal generator with kernel K(v,w).
Integrate CTT2.1 against c_sigma q^(-1-sigma/2)dq. The left side equals

    N integral L psi_f(v)df(v)
       =m E_(pi^N) sum_i L_i R_epsilon(V)^(-beta),  (CTT3.1)

where L_i changes only coordinate i using its own kernel K(V_i,w).
This is exactly the entropy derivative D Phi(f)[L^*f], with no replacement
of the original infinitesimal law by the simultaneous coupling.

All integrals are legitimate at fixed epsilon. Near q=0, the centered
second-difference bounds for the smooth radial kernel and psi_f give
O(qm) absolute averaged increments. At large q the tests are bounded and
the clock intensity is finite. Hence Fubini and TTC1.3 identify the full
original stable generator, including the symmetric small-jump compensation.

By TTC4, the integrated right side of CTT2.1 is at most

    -c_beta N^(sigma/2)
                 m E_(pi^N)R_epsilon^(-beta-sigma).

Therefore

    D Phi_(beta,epsilon)(f)[L^*f]
       <=-c_beta N^(sigma/2)
                 Phi_(beta+sigma,epsilon)(f).     (CTT3.2)

The notation Phi_(beta+sigma,epsilon) on the right uses the SAME sample
number N. No larger-exponent pointwise generator theorem is required for
that right-hand functional. The constant c_beta>0 depends on
beta,sigma,lambda,Lambda but not on f,epsilon or coefficient regularity.

If a spatially convolved kinetic law supplies a source-conditioned kernel
depending on f itself, freeze that kernel at the current law while applying
CTT2. The actual instantaneous collision derivative is evaluated with that
frozen operator. No derivative of the source-conditioned coefficient with
respect to f is part of the evolution, so none is inserted in CTT3.2.

## CTT4. Why this does not contradict the axis-collapse obstruction

For beta>=1 in scalar velocity, the independent-coordinate generator can
have an arbitrarily large positive inverse-radius contribution at a
configuration where one outlier carries the whole spread. CTT3.2 is NOT a
pointwise configuration inequality. It averages that generator against an
iid product pi^N and uses convexity of the resulting measure functional.
Negative contributions from other sampled configurations are part of the
same product average. They cannot be discarded before applying CTT2.1.

The original pointwise MFS restriction and CTT3.2 can therefore both hold.
Similarly, CTT3.2 cannot automatically be applied to a spatially rank-selected
joint population whose velocity law is not an iid posterior product.

## CTT5. Consequences and retained gap

For any actual scalar velocity law satisfying the weak equation
partial_t f=L_t^*f with fixed total mass one and the required bounded-test
Dynkin formulas, the fixed-epsilon entropy obeys

    d/dt Phi_(beta,epsilon)(f_t)
       <=-c_beta N^(sigma/2)
                      Phi_(beta,epsilon)(f_t)^(1+sigma/beta).

Jensen is applied to the N-fold probability law. Hence for every t>0,

    E_(f_t^N)[sum_i |V_i-Vbar|^2]^(-beta/2)
       <=C_(beta,N) t^(-beta/sigma),               (CTT5.1)

after monotone convergence epsilon->0. This is an arbitrary-power
product-correlation estimate with N increasing with beta, not an arbitrary
power moment for a fixed number of copies. For a kinetic process's marginal
velocity law one may use its source-conditioned scalar kernel; it retains
the even stable bounds. Existence of the law is a hypothesis, not a new
raw measurable martingale-problem assertion.

Integrating CTT3.2 in epsilon with the positive bounded-mixture weights from
BCS gives BCS's collision-side estimate for ANY beta>0, after choosing N as
above, directly for the original actual posterior law. BCS's bounded
large-jump killing repair and pressure interpolation then apply unchanged.
The mixture density exponent remains

    1+(sigma-kappa)/(sigma-kappa+2),

and does not improve just by increasing beta. The signed physical transport
of the posterior entropy remains unbounded in the current proof. Thus this
transfer strengthens and simplifies the collision interface without claiming
the projected occupation estimate or the original Holder conclusion.
