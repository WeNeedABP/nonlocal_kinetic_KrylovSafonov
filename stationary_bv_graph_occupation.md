# Occupation near stationary bounded-variation velocity graphs

Version BVO1, written by root on 2026-10-24. **Complete auxiliary candidate; separate review requested.** The proof uses the actual full kernel, exact transport, a weighted spatial occupation identity, and a one-sided velocity hinge. It proves a receiving-graph theorem in d=1 for sigma>=1. It does not establish the unrestricted projected occupation or Holder estimate.

## BVO1 — Exact scope and conclusions

Let d=1 and 1<=sigma<2. Use the actual globally extended cutoff process of CB7/SK2: full additive lambda-stable velocity noise plus finite state-dependent residual proposals above a positive microscopic cutoff, with arbitrary Borel increment-even coefficient between lambda and Lambda. Its transport is dX=V dt. Fix a bounded comparison rectangle D in (x,v), write R>=1 for a bound on |v| in D, and let tau be its first exit capped by a deterministic T<=1. All constants below are uniform in the microscopic cutoff, starting point in D, and measurable kernel dependence.

Let g:R->R be a finite-valued Borel representative of a function of bounded variation, with total variation M=|Dg|(R)<infinity. No continuity, one-sided Lipschitz bound, or Holder modulus is required. The graph is independent of physical time. Let alpha in(0,1) be the structural terminal velocity-barrier exponent, and put kappa=sigma alpha.

If 1<sigma<2, there is a structural exponent

    zeta=kappa(sigma-1)/(kappa+1)>0

such that, for 0<r<=1,

    E integral_0^tau 1_(|V_t-g(X_t)|<r) dt
        <= min{T, C(1+M) r^zeta}.                    (BVO1.1)

At sigma=1, for 0<r<=1/2,

    E integral_0^tau 1_(|V_t-g(X_t)|<r) dt
        <= min{T, C(1+M)[1+log(1/r)]^(-kappa/(kappa+1))}.
                                                        (BVO1.2)

Constants depend only on sigma,lambda,Lambda and the fixed comparison geometry. In particular they do not depend on the size of g. The estimates imply zero occupation on every such fixed graph, uniformly through the displayed moduli. They concern actual finite-cutoff laws, not an asserted construction of every possible rough limiting martingale problem.

## BVO2 — Weighted spatial occupation has a uniform bounded density

The following simpler fact holds for every 0<sigma<2, independently of the graph. The positive spatial measure

    Q(A)=E integral_0^tau V_t^2 1_A(X_t) dt

satisfies

    Q(A)<=C_R |A|                                      (BVO2.1)

for every Borel A. The constant also depends on Lambda,sigma and the time cap, but not on the initial point or cutoff.

Choose a smooth bounded velocity function psi(v) equal to v on [-R,R], with compact support in (-R-2,R+2). For a nonnegative smooth compactly supported spatial test b, put

    Phi(x)=integral_(-infinity)^x b(y)dy,
    H(x,v)=Phi(x)psi(v).

Both Phi and H are bounded, with ||Phi||infinity<=||b||1. Before exit,

    (v partial_x)H=v^2 b(x),
    L H=Phi(x)L psi(v).

The stable upper bound and the bounded value/Hessian of psi give |L psi|<=C_R uniformly in the base point and cutoff. The stopped Dynkin identity, including the actual endpoint test at velocity overshoots, yields

    E integral_0^tau V_t^2 b(X_t)dt
       =E H(X_tau,V_tau)-H(X_0,V_0)
                         -E integral_0^tau Phi(X_t)Lpsi(V_t)dt
       <=C_R ||b||1.

Every endpoint is controlled by the bounded psi, so no velocity first moment or fictitious zero overshoot is used. Smooth outer spatial cutoffs, followed by bounded convergence, justify the global bounded primitive if needed; before exit the spatial region is fixed. The same formula holds at the deterministic cap. The resulting inequality for nonnegative smooth b says Q has a density bounded by C_R; alternatively smooth approximation of open sets and outer regularity prove (BVO2.1) directly. Thus

    E integral_0^tau a(X_t)V_t^2 dt<=C_R integral a(x)dx (BVO2.2)

for every nonnegative Borel a.

This is a time-integrated spatial statement weighted by V^2. It is not an unweighted spacetime density bound.

## BVO3 — A positive graph bounded away from zero

First assume g is smooth, g>=c>0, and integral|g'|<=M. We may take 0<c<=1. Choose a nonnegative even smooth mollifier rho_epsilon, supported in [-epsilon,epsilon], epsilon<c/2, and set

    phi_epsilon(y)=rho_epsilon*(y_+).

It is smooth and convex, 0<=phi_epsilon'<=1, and phi_epsilon'=0 for y<=-epsilon. Also phi_epsilon(y)<=y_++epsilon. Let chi be smooth, 0<=chi<=1, equal to one on [-R-1,R+1], and supported in (-R-2,R+2). Define the bounded nonnegative test

    F_epsilon(x,v)=chi(v)phi_epsilon(v-g(x)).

Since g>=c, F_epsilon<=C_R+epsilon everywhere, independently of the size of g. At bases |v|<=R its transport derivative is

    v partial_x F_epsilon=-v g'(x)phi_epsilon'(v-g(x)).

On the support of this derivative, v>=g-epsilon>=c/2, so

    |v partial_x F_epsilon|
           <=(2/c)|g'(x)|v^2.                         (BVO3.1)

The cutoff equals one at all endpoints v+/-w when |w|<1. Convexity makes these centered differences nonnegative. The tail |w|>=1 can contribute at worst -C_R, by nonnegativity and boundedness of F_epsilon and the stable tail bound. Thus, using the lower ellipticity on the small increments,

    L F_epsilon(x,v)
       >=lambda (J_sigma*rho_epsilon)(v-g(x))-C_R,    (BVO3.2)

where

    J_sigma(y)=integral_(|y|)^1 (w-|y|)w^(-1-sigma)dw
                     if |y|<1, and 0 otherwise.

The normalization follows from

    delta_w^2(y_+)=(|w|-|y|)_+,

and the factor one half in the even-kernel centered-difference formula. In particular, for sigma>1,

    J_sigma(y)
      =[|y|^(1-sigma)/(sigma(sigma-1))
                         -1/(sigma-1)+|y|/sigma] 1_(|y|<1),

so J_sigma(y)>=c_sigma |y|^(1-sigma)-C_sigma globally. At sigma=1,

    J_1(y)=[log(1/|y|)-1+|y|]1_(0<|y|<1),

with its infinite value at zero, and J_1>=log_+(1/|y|)-1. These singularities are locally integrable in y, so their convolutions are ordinary finite smooth functions.

Apply the stopped bounded-test Dynkin formula. Its rearrangement and F_epsilon>=0 give

    E integral_0^tau L F_epsilon dt
       =E F_epsilon(X_tau,V_tau)-F_epsilon(X_0,V_0)
                           -E integral_0^tau v partial_x F_epsilon dt
       <=C_R+(2/c) E integral_0^tau |g'(X_t)|V_t^2 dt
       <=C_R(1+M/c).                                  (BVO3.3)

Combining (BVO3.2)--(BVO3.3), and then using Fatou as epsilon decreases to zero, proves

    E integral_0^tau |V_t-g(X_t)|^(1-sigma)dt
                       <=C_R(1+M/c),     sigma>1,     (BVO3.4)

and

    E integral_0^tau log_+(1/|V_t-g(X_t)|)dt
                       <=C_R(1+M/c),     sigma=1.     (BVO3.5)

For Fatou, the nonnegative truncated potential convolution converges to J_sigma at every nonzero argument and tends to infinity at zero; its lower semicontinuity also suffices. These statements do not presume zero graph occupation in advance. Negative receiving graphs g<=-c have the same bounds, using chi(v)phi_epsilon(g(x)-v). On its derivative support v<=-c/2, and the same absolute bound by (2/c)|g'|v^2 applies.

## BVO4 — Bounded-variation approximation and arbitrary signs

For g>=c in BV, convolve with a compact nonnegative smooth approximate identity. The mollifications remain >=c, have integral|g_n'|<=M, and converge to g at Lebesgue almost every x. A BV representative can differ on a null set; that distinction is immaterial for each actual cutoff process: its projected (t,X_t) occupation is absolutely continuous.

Here only qualitative absolute continuity is needed. To recall the exact reason, represent the process by a full additive stable baseline and finite independent residual proposals. At any deterministic terminal time t>0, condition on the entire proposal configuration. Its last proposed time is strictly less than t almost surely. The additive kinetic increments after that time are independent of the state then and have an absolutely continuous joint endpoint law, by the integrable characteristic function exp[-lambda c_sigma integral_0^h|eta+r xi|^sigma dr]. Mixing proves endpoint absolute continuity for this fixed cutoff. Tonelli gives occupation absolute continuity, and stopped occupation is dominated by full occupation. This is SK2/TR3; no estimate uniform in the cutoff on that density is asserted or needed.

Consequently g_n(X_t)->g(X_t) for dt times probability almost every surviving point. Fatou passes the nonnegative singular potentials in (BVO3.4)--(BVO3.5) (or first their lower-semicontinuous truncations) to the BV graph. The same holds for g<=-c.

For a general BV graph, form g_+=max(g,c) and g_-=min(g,-c). Each has total variation at most M. On the event |V-g(X)|<r, with r<=c/2, split according to g(X)>2c, g(X)<-2c, or |g(X)|<=2c. On the first two parts the corresponding clamped graph equals g. The third part implies |V|<3c.

The full-class terminal velocity barrier, integrated in time with alpha<1, gives

    E integral_0^tau 1_(|V_t|<3c)dt<=C c^kappa,
    kappa=sigma alpha,                               (BVO4.1)

after enlarging constants for the harmless non-small radii. For sigma>1 the singular-potential estimates give

    E integral_0^tau 1_(|V_t-g(X_t)|<r)dt
      <=C[c^kappa+r^(sigma-1)(1+M/c)].                (BVO4.2)

For sigma=1 and r<1/2, they give

    E integral_0^tau 1_(|V_t-g(X_t)|<r)dt
      <=C[c^kappa+(1+M/c)/log(1/r)].                  (BVO4.3)

Choose c=2r^((sigma-1)/(kappa+1)) in (BVO4.2) for sufficiently small r, and c=[log(1/r)]^(-1/(kappa+1)) in (BVO4.3) for sufficiently small r. These choices satisfy r<=c/2 and c<=1. Larger radii are handled by the trivial bound T and a structural enlargement of C. The resulting powers are exactly (BVO1.1)--(BVO1.2).

## BVO5 — Limitations and local variants

A locally BV graph can be extended from a fixed receiving spatial interval to a globally BV function, at the expense of its local variation and endpoint values; the theorem then applies on that interval. The global statement is convenient because its constants need no graph-size norm.

A common bound on the BV norm is an additional receiving-geometry hypothesis. Approximating a merely measurable conditional center by BV graphs may make M diverge, so (BVO1.1) does not provide that missing uniform estimate. Arbitrary time variation of the graph is also not permitted: the hinge would acquire an unpaid g_t term. A finite temporal-variation extension needs its own explicit norm and proof.

At sigma<1 the truncated hinge potential J_sigma is finite at zero, so this proof gives no vanishing tube bound. It does not assert a counterexample for that regime. The weighted spatial estimate BVO2 remains valid there.

The proof controls stationary BV velocity graphs for the entire allowed kernel class, including increasing singular graphs beyond the one-sided Lipschitz condition. It gives neither arbitrary projected spacetime occupation nor a solution or disproof of the original Holder target.
