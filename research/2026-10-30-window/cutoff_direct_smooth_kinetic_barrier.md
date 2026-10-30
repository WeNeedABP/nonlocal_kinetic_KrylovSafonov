# A direct smooth kinetic barrier for every dimension and every nonlocal order

Date: 2026-10-30.
Joint profile construction and regularization: /root/fixed_cutoff.
Tail-dominance extension to sigma<=1 and position-uniform endpoint
observation: /root.
Status: complete auxiliary candidate; independent audit requested.

This is a direct construction of a globally smooth test family. It
avoids the homogeneous-measure separation argument for barrier existence
and works for every d>=1 and 0<sigma<2. Its occupation exponent is of
the inherited VS/SVB type: no improvement over that baseline or new
arbitrary-set integrability is claimed. The additional explicit feature
is a joint kinetic profile with a pointwise inequality for every row,
including a regularization valid at the origin for every order.

## DKB1. Statement

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. Put p=1+sigma. There exist

    0<a<min(1,sigma),       0<M<=1,       c,C>0,

depending only on these structural parameters, such that, for every
epsilon>0, the function

    R_epsilon(x,v)
        =[epsilon^(2p)+|v|^(2p)+M^2|x|^2]^(1/(2p)),
    Phi_epsilon(x,v)=R_epsilon(x,v)^a                (DKB1.1)

is C^1 in x and C^2 in v on the whole phase space and satisfies

    v dot grad_x Phi_epsilon+L_k Phi_epsilon
                       >=c R_epsilon^(a-sigma)      (DKB1.2)

for every increment-even row lambda<=k(w)<=Lambda, where

    L_k Phi=1/2 integral D_w Phi(x,v) k(w)|w|^(-d-sigma)dw.

The row may be selected separately at every departure point and time.
No base or mark regularity is assumed. The full mark integral is finite.
For sigma>1 one can take a arbitrarily close to one from below after
fixing a structural threshold; in particular a>sigma-1 is available.

Every actual conservative kinetic law with these predictable even
stable bounds, zero symmetric-truncation drift, X'=V and no continuous
velocity martingale satisfies, conditionally on its initial phase,

    E integral_0^T
       [|V_s|^(2p)+M^2|X_s-y|^2]^((a-sigma)/(2p))ds
       <=C[T^(a/p)|V_0|^(a/p)+T^(a/sigma)].          (DKB1.3)

There is no initial position restriction or moment. On T<=R^sigma,
|V_0|<=M_0 R, this implies for every 0<r<=R,

    E integral_0^T
       1_{|X_s-y|<=r^p, |V_s|<=r}ds
                         <=C_(M_0) R^a r^(sigma-a). (DKB1.4)

The same statement holds in any fixed Galilean frame and for occupation
restricted to an additional stop. Added resets and continuous velocity
drifts are not included in this stated actual-law conclusion.

## DKB2. Compact normalized velocity profiles

At a fixed departure put R=R_epsilon(x,v), u=v/R, and

    b=[epsilon^(2p)+M^2|x|^2]/R^(2p).

Then b>=0 and b+|u|^(2p)=1. The scaled velocity profile is

    g_(b,a)(z)=(b+|z|^(2p))^(a/(2p)).                (DKB2.1)

The parameter set b>=0, b+|u|^(2p)=1 is compact. For |w| sufficiently
small, all points between u-w and u+w stay in a region where
b+|z|^(2p) has a fixed positive lower bound. Thus second derivatives
of g_(b,a) there are uniformly bounded when a stays in any fixed compact
subinterval of (0,infinity). In particular its paired small-mark
increment is bounded by C|w|^2, uniformly in the normalized parameters.

On a fixed bounded mark annulus the profiles are continuous in b,u,a,
including any crossing of b=0,z=0, provided a is bounded below by a
positive constant. On the mark tail they grow at most C(1+|w|^a).
These elementary bounds justify the uniform integral continuity and
tail estimates in the two order cases below.

## DKB3. Orders above one: perturb a convex full-mark profile

Suppose 1<sigma<2. At a=1 the function

    g_(b,1)(z)=(b+|z|^(2p))^(1/(2p))

is convex in z: it is a norm of the pair (z,b^(1/(2p))) in the direct
sum of the Euclidean norm and the scalar 2p norm. Equivalently its
radial first derivative is nonnegative and its radial second derivative
is nonnegative. Hence every paired second increment is nonnegative.

There is also a uniform strict contribution on a fixed mark annulus.
Since |u|<=1 and g_(b,1)(u)=1, for |w|>=4,

    D_w g_(b,1)(u)
       >=2(|w|-1)-2 >= |w|.                        (DKB3.1)

Integrating over 4<=|w|<=8 therefore supplies a fixed positive lower
bound for every normalized parameter and every row with lower bound
lambda.

As a tends to one from below, D_w g_(b,a)(u) tends to its a=1 value
in L^1(|w|^(-d-sigma)dw), uniformly over the compact normalized
parameters. For small marks use the uniform quadratic bound; on a
bounded annulus use uniform continuity; on the tail use C(1+|w|),
which is integrable because sigma>1. Thus, for all a in a sufficiently
small fixed left neighborhood of one,

    1/2 integral D_w g_(b,a)(u)k(w)|w|^(-d-sigma)dw
                   >=c_0>0                       (DKB3.2)

uniformly for every admissible row. Explicitly, compare with the
nonnegative a=1 increment using the lower bound lambda, and pay the
absolute L^1 difference by Lambda. The integral also has a uniform
finite absolute upper bound after one such a<1 has been fixed.

This is the same convex-exponent perturbation principle already used
in SVB for a one-variable regularized power. The different profile here
is chosen to be a smooth joint kinetic test.

## DKB4. Orders at or below one: use the far positive tail

Suppose 0<sigma<=1 and restrict a to [sigma/2,sigma). On small marks
the quadratic bound is uniform, and on any fixed intervening annulus
the absolute integral is uniformly finite, including at a=sigma.
Consequently the negative contribution on |w|<=R_1 has a structural
finite upper bound, for any fixed R_1.

Choose R_1 sufficiently large in terms of sigma. For |w|>=R_1 and
all a>=sigma/2,

    D_w g_(b,a)(u)
       >=2(|w|-1)^a-2 >= |w|^a.                    (DKB4.1)

The final inequality follows by making |w|^(sigma/2)>=4 and using
(1-1/|w|)^a>=1-1/|w|, since a<=1. This tail has no negative part.
Its contribution is bounded below by

    c_d lambda R_1^(a-sigma)/(sigma-a),             (DKB4.2)

which tends to positive infinity as a increases to sigma. Choose one
fixed a<sigma so that it exceeds the bounded negative contribution
with a positive margin. This proves the analogue of (DKB3.2), with
some c_0>0, for all 0<sigma<=1. The full absolute integral is finite
for that fixed a because a<sigma.

This is a tail-dominance argument at a positive exponent; it does not
use a divergent full-mark integral at the limiting exponent itself.

## DKB5. Transport is paid by one fixed spatial rescaling

Return to the physical point. Scaling the mark w=R z gives from
either (DKB3.2) or DKB4

    L_k Phi_epsilon(x,v)>=c_0 R^(a-sigma),           (DKB5.1)

because the scaled row k(Rz) retains the same evenness and bounds.
The transport derivative is explicit:

    v dot grad_x Phi_epsilon
       =(a/p)M^2(v dot x)R^(a-2p).

Both |v|/R and |Mx|/R^p are at most one. Since p-1=sigma,

    |v dot grad_x Phi_epsilon|
                         <=(a/p)M R^(a-sigma).      (DKB5.2)

Choose 0<M<=min(1,c_0 p/(2a)). The collision lower bound then pays
the entire transport term and proves (DKB1.2), with c=c_0/2.

The regularization epsilon was included in the compact parameter b
throughout, so every constant is independent of epsilon. Since 2p>2,
the function |v|^(2p) is C^2 even at v=0. A positive epsilon keeps the
outer power smooth everywhere; there is no low-order integrability
condition from convolving a singular origin afterwards.

## DKB6. Exact uniform increment bound and actual Ito passage

For fixed x and epsilon, R_epsilon is 1-Lipschitz as a function of v,
by the norm triangle inequality. For fixed v and epsilon, write
Phi_epsilon as the power a/p of the Euclidean norm

    [epsilon^(2p)+|v|^(2p)+M^2|x|^2]^(1/2),

which is M-Lipschitz in x. The elementary inequality
|A^q-B^q|<=|A-B|^q for A,B>=0 and 0<q<1 therefore gives

    |Phi_epsilon(x+h_x,v+h_v)-Phi_epsilon(x,v)|
        <=|h_v|^a+M^(a/p)|h_x|^(a/p),              (DKB6.1)

uniformly in the base point and epsilon.

For every actual predictable even stable law, the maximal estimate is

    E[sup_(s<=T)|V_s-V_0|^b | F_0]
                          <=C_b T^(b/sigma),
    0<b<sigma.                                     (DKB6.2)

It follows from the original large-mark count and small-mark second
moment, with zero annular drift by evenness. It needs no row regularity
or Markov property. Since
X_T-X_0=T V_0+integral_0^T(V_s-V_0)ds, equations
(DKB6.1)--(DKB6.2) bound the expected absolute endpoint increment by

    C[T^(a/p)|V_0|^(a/p)+T^(a/sigma)].              (DKB6.3)

The integrated-noise position exponent is
(a/p)(1+1/sigma)=a/sigma. The bound is uniform in X_0,y and epsilon,
and also bounds the endpoint at any additional stop before T.

Apply the actual jump Ito formula to Phi_epsilon(X_s-y,V_s), first
at compact phase stops. Its large-jump increment has integrable growth
a<sigma and its small-jump second derivative is bounded on each compact
set. The predictable martingale has zero expected increment there.
Use (DKB1.2), which applies directly to the actual predictable row.

To remove the stops, the endpoint increments are uniformly integrable
by (DKB6.1) and a maximal moment exponent strictly between a and
min(1,sigma). The initial phase may first be fixed by conditioning;
the resulting bound is independent of its position. Conservativeness
and Fatou on the nonnegative generator lower bound prove

    c E integral_0^T R_epsilon(X_s-y,V_s)^(a-sigma)ds
                 <=C[T^(a/p)|V_0|^(a/p)+T^(a/sigma)].

The integrand increases as epsilon decreases to zero. Monotone
convergence gives (DKB1.3), with positive infinity at the phase origin.
On the stated kinetic box R_0<=C r, so the integrand is at least
c r^(a-sigma). This proves (DKB1.4). Subtracting a constant velocity
and its transported position gives the Galilean form.

## DKB7. Priority, significance and exact limitation

The inherited one-variable sources are velocity_slab.md (VS) and
sublinear_velocity_barrier_20261025.md (SVB), the latter read in full
at git blob151c350cd656a8dbadee88bc50f1bc9d625b7c50. SVB's independently
audited convex-exponent perturbation already proves, for sigma>1, a
sublinear inverse-velocity occupation exponent larger than sigma-1.
VS supplies the corresponding positive exponent at lower orders.
Their velocity estimates already imply box estimates by inclusion.
No better numerical exponent than those inherited results is proved
here, and those results are not relabelled as new.

The explicit joint kinetic family (DKB1.1), its pointwise full-row
transport inequality, and its uniform regularization at all orders
are the concrete new construction. It also gives an alternative
barrier existence proof to the d=1, sigma>1 separation argument in
cutoff_nonlocal_bellman_barrier_box_occupation.md. That file's
homogeneous adjoint gap remains a separate structural statement.

A box potential does not provide arbitrary measurable-set minorization,
an occupation density, a same-clock spatial label contradiction, or
the original uniform Holder estimate. In particular it does not pay
the fresh-cohort source trace or the cutoff-uniform decoder passage.
Those are still the exact target obligations.
