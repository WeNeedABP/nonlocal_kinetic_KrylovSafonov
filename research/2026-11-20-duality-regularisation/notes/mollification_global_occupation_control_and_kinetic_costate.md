# A global occupation-control program and its matched kinetic costate

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **GOC34**.
Status: exact finite-classical, finite-upper-bound construction and
duality. It supplies genuine dynamic optimality for a new declared
objective. It is not a relabelling of GST's frozen-current selector,
and no singular-control or target closure is claimed.

Complete inputs read: DCC34
**813ea29d621ab081a8ae44ffb27cabaed1ffaf48**, independently audited
here at **0f04011e0d16e2b81cfe08b01e4637bfd9488631**; GST34
**fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**; OHC34
**e38bb658a7c8500fd45cbc5ada16245785c23a00**; FHC34
**4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82**; and DMC34
**cfc4389ba53194cf308f75f9b524cd23f92099f4**. The program below
uses the same finite-rate baseline construction and full source
fields, but changes the optimization problem and rederives its law.

## 1. Fix a complete finite experiment

Fix a classical native stage, a bounded genuine source box D,
an end time T_*, a symmetric finite annulus A, and

    ell=lambda/2,  U>=Lambda+ell,  chi(t)=T_*-t.

The original reference row is k in [lambda,Lambda]. Its literal
height fields are F_i=H_i+P>=0, with

    A_i=(partial_t+v.grad_x+L_k)F_i,
    |A_i|<=A_hat+epsilon_stage on the live box.       (G1)

The classical full receiving integrals are used. The fixed P is
the subcritical coercive flight-frame addition of FHC/OHC. Every
law stops only at its actual first box exit. No own-height killing
is imposed here. The two cohorts may have DIFFERENT rows, as
declared in DCC. Their initial masses sum to one.

Let mu_i be the live marginal and let m_i be the accepted proposal
rate measure above the constant-ell baseline. With nu restricted
to A, require

    0<=m_i(dt,dz,dw)<=(U-ell)dt mu_i(t,dz)nu(dw),
    m_i(t,z,dw)=m_i(t,z,-dw).                         (G2)

The pair (mu_i,m_i) satisfies the linear killed forward mild
equation for the constant-ell baseline plus the finite accepted
gain and full outgoing accepted loss. A receiving point outside
D is a true exit, not an incoming gain. Denote this set of pairs
by K_U. It is convex: the forward equation and G2 are linear
constraints on measures. This convexity would generally FAIL
if one imposed a common phase row on both cohorts.

The full source functional is the linear quantity

    C(mu,m)=sum_i int chi (L_ell-L_k)F_i dmu_i dt
         +(1/2)sum_i int chi delta_w^2F_i dm_i.       (G3)

For its actual row q_i it equals
sum_i int chi mu_i(L_(q_i)-L_k)F_i. The outside-annulus term in
the first integral remains. Choose the annulus in the ordinary
finite-classical order so that the actual original-row reference
k_bar=k on A, ell outside A has C_ref<=d/2, for a fixed d>0.
This is a strict feasible point for C<=d, uniformly for U large
enough to contain k_bar. Source feasibility is not inherited from
an unrelated optimized law.

## 2. Declare a concave observation objective

Let omega(t)>=0 be bounded, and let K_t be a fixed common positive
probability observation kernel with its resolution bounded away
from zero at this finite stage. It can include a deterministic
kinetic shear. Define

    a_i(t)=K_t mu_i(t),  a=a_0+a_1,
    M(a_0,a_1)=int a_0 a_1/(a_0+a_1),
    J(mu)=int_0^T_* omega(t)M(a_0(t),a_1(t))dt.      (G4)

This functional is concave and continuous in space-time total
variation, since M is 1-Lipschitz in the two populations. Also

    0<=J<=J_max=(1/4)int omega(t)dt.                 (G5)

Consider the ACTUAL global program

    maximize J(mu) over (mu,m) in K_U, C(mu,m)<=d.   (G6)

This objective is the observed overlap itself, not its physical
generator evaluated at a candidate flow. A solution of G6 is
therefore entitled to global admissible-flow comparisons.

## 3. Existence and actual realization at fixed U

The live marginal family in K_U is relatively compact in
L1(dt dz). Here is the finite-stage argument, which does not
assume regularity of a rough killed transition kernel.

Accepted proposal rates have uniformly bounded total variation
and a uniformly bounded time-slice mass, since nu(A)<infinity
and every live mass is at most its initial mass. Their incoming
positions and velocities lie in a fixed bounded enlargement of
D. Write their killed-baseline evolution as free constant-ell
evolution of the initial mass and accepted signed source, minus
the free evolution of the literal baseline exit measure. The
exit measure has uniformly bounded mass. Its velocity overshoots
are uniformly tight by the constant-baseline stable tail; its
position exits lie on the bounded spatial boundary. This is the
same explicit representation used in GST's compact-map proof.

Free kinetic stable evolution of uniformly tight finite
space-time measures is compact in space-time L1 after excluding
elapsed ages below epsilon. On compact source parameters its
positive-age density is an L1-continuous compact kernel family.
The omitted recent-age convolution has L1 norm at most epsilon
times the total source variation. Thus the full live marginals
are relatively L1 compact. All constants here may depend on U.

Along a convergent marginal subsequence, G2 makes m_i uniformly
integrable on the finite source-time-mark measure space. A weak
L1 subsequence exists. Its limit still satisfies G2, because the
dominating product measure converges strongly in L1. The linear
forward equation passes to this limit against bounded mild
tests. The coefficient in the first term of G3 is bounded at
the fixed classical stage, so that term is strongly continuous;
the finite-annulus second coefficient is bounded, so its term is
weakly continuous. Thus C<=d is closed and J is continuous.
The maximum in G6 is attained.

Disintegrate the limiting accepted rates as

    m_i=(q_i-ell)dt mu_i nu|A.

The resulting Borel even q_i belongs to [ell,U]. Finite-rate
interlacing with the killed constant baseline gives an actual
Markov law for each cohort. Uniqueness of its linear killed mild
equation identifies its live marginals with the optimizer.
Its literal exit measure is the one determined by that equation
and stopped Dynkin. No limiting-U path construction is used.

## 4. A true scalar Lagrange multiplier and linear dynamic optimality

Concavity and the strict feasible reference imply that there is
tau>=0 with

    tau(C_opt-d)=0,
    J(mu)-tau C(mu,m)<=J_opt-tau C_opt
                        for ALL (mu,m) in K_U.     (G7)

This follows directly by a supporting line to the finite
two-dimensional hypograph of achievable (C,J). Its J-normal
cannot vanish because C_ref<d. In particular

    tau(d-C_ref)<=J_opt-J_ref<=J_opt<=J_max.        (G8)

When tau=0 the same bound is automatic. This is a uniform-U
upper bound on the multiplier with no use of a current balance.

At the optimizing pair define the actual bounded first variations

    T_0=(a_1/a)^2,  T_1=(a_0/a)^2,
    phi_i=K_t^*T_i,  f_i=omega(t)phi_i.             (G9)

The derivative of J along every convex population mixture is
sum_i int f_i d(mu_i'-mu_i)dt. Positivity of K_t and boundedness
of the first variations justify this by dominated convergence;
no incoming density lower bound or Pearson-divergence hypothesis
is required. At this fixed experiment each cohort has positive
live mass: the event of no accepted finite proposal and survival
of the constant baseline inside the sufficiently large native box
has positive probability. Thus the positive observer has a>0;
no derivative at the joint zero-population vertex is used.
Differentiating G7 along each such segment shows
that the optimal pair also maximizes the LINEAR reward

    sum_i E int_live [f_i(t,Z_t)
              -tau chi(t)(L_(q_i)-L_k)F_i(t,Z_t)]dt          (G10)

over K_U. Conversely this first-order condition plus concavity
implies G7. Since the two unconstrained control sets are now a
product, each cohort separately maximizes its part of G10.

This is the missing dynamic-optimality statement which cannot be
inferred merely from GST's self-consistent frozen-current selector.
All tests in G9 remain those of this newly optimized actual flow.

## 5. The backward kinetic costate is well defined without smoothness

For each i, define the value from an arbitrary starting source
(t,z) as

    v_i(t,z)=sup_q E_(t,z) int_t^(T_* wedge tau_D)
          [f_i(s,Z_s)-tau chi(s)(L_q-L_k)F_i(s,Z_s)]ds.     (G11)

The admissible q are even in [ell,U], equal to ell outside A,
and may be predictable; finite-stage history Markovization is
available by DCC. At this fixed experiment the running reward
is bounded, so v_i is bounded. Its terminal and killed exterior
value is zero.

The value has the unique bounded backward mild Bellman solution
relative to the killed constant-ell baseline. Indeed the added
annular Hamiltonian is Lipschitz in the supremum norm with
constant at most 2(U-ell)nu(A); the usual short-time contraction
and backward concatenation construct it directly. Its maximizer
is the measurable endpoint choice for the sign of the paired
increment. Dynamic programming and finite interlacing verify
that the mild solution equals G11. Thus no differentiability or
global phase-density theorem is being invoked.

In formal differential notation, whose precise meaning is this
backward mild identity,

    (partial_t+v.grad_x)v_i+L_ell v_i+f_i
       -tau chi(L_ell-L_k)F_i
       +(U-ell)/2 int_A
                [delta_w^2(v_i-tau chi F_i)]_+nu=0.       (G12)

The complete original source and outside-annulus baseline are
visible in this formula. The actual optimal cohort attains this
value for its initial distribution, by G10 and dynamic programming.
This does not require a pointwise optimality assertion at every
null source of its actual flow.

## 6. Gauge away the row-dependent height source exactly

Set

    psi_i=v_i-tau chi F_i.

It has exterior value -tau chi F_i, and terminal value zero
because chi(T_*)=0. Since chi'=-1, direct stopped Dynkin gives
the equivalent value representation

    psi_i(t,z)=sup_q E_(t,z) {
       int_t^(T_* wedge tau_D)
           [f_i+tau chi A_i-tau F_i](s,Z_s)ds
       -tau chi(tau_D)F_i(tau_D,Z_tau_D)1_(tau_D<T_*)}.
                                                               (G13)

Every true exit value remains. Equivalently its mild Bellman
equation is

    (partial_t+v.grad_x)psi_i+L_ell psi_i
       +(U-ell)/2 int_A [delta_w^2 psi_i]_+nu
       +f_i+tau chi A_i-tau F_i=0.               (G14)

The full original source A_i is bounded by G1, while the last
height term is favorable in an upper estimate. For instance

    psi_i(t,z)<=int_t^T_* ||f_i(s)||_infinity ds
                          +tau A_hat (T_*-t)^2/2+o_stage.
                                                               (G15)

Unlike simply taking the velocity convex envelope of F_i, G13--14
retain its actual kinetic source, running height price, and exit
value. The counterexample VCE34 to source inheritance under naive
velocity convexification therefore does not refute this identity.
It equally does not prove any regularity for this costate.

## 7. Native resource and singular-control limits remain separate

The same original full-height constraint rederives OHC's occupation
height and box-exit budgets on this new pair. With a declared fine
phase observer, the native classifier therefore bounds J_opt by
its actual fine-face estimate. Combining with G8 can make tau
small as that observation scale decreases in the allowed native
order. It does not make tau times a height of size 1/alpha small
without an additional quantitative comparison.

For each fixed finite U the program gives genuine global
admissible-flow comparisons, and DCC/FPV-style finite population
operations may be tested against the backward costate v_i.
Their short-time height telescope is exactly G13. The following
steps have NOT been proved:

* compactness of these costates or actual paths as U tends to
  infinity, with annuli and native parameters also changing;
* promotion of the formal positive-increment penalty in G14 to
  full receiving affine contact in such a limit;
* a communication estimate for the two original cohorts under
  their height budget;
* any identification of this new optimizer with the earlier
  FHC/NCB law, or import of their extra curvature resources.

Taking the union of finite upper bounds is a possible variational
next step: an epsilon-optimal finite-U law may be compared with a
faster but still finite tree. Its actual costate and the complete
G13 price must be used. A frozen instantaneous posterior test is
not a substitute. The authoritative Hölder target remains open.
