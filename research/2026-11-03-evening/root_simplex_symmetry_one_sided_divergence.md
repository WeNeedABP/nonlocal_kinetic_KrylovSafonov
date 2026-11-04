# Moving simplex symmetry: only an upper divergence bound is needed

Date: 4 November 2026. Author: /root.
Status: complete proper-class candidate; independent reconstruction requested.
Abbreviation: DVS. The unrestricted authoritative target remains unresolved.

This note proves an all-dimensional moving-frame result and improves the
center hypothesis from a full spatial derivative bound to a ONE-SIDED
divergence bound. The point is an exact cancellation followed by a scalar
clock change, not an estimate on a large unbounded matrix coefficient.

## DVS1. A general finite-group statement

Retain every assumption, domain, classical-solution convention, bounded
exterior value, source convention and requested target norm from
../../launch_message.txt. Put sigma=2s and q=1+sigma. Let a finite group
G of orthogonal d by d matrices have these three properties:

    average_(R in G) R=0;                              (DVS1)

    average_(R in G) R^T Q(Rw)=0
      for every homogeneous quadratic vector map Q
      satisfying w dot Q(w)=0 identically;             (DVS2)

    average_(R in G) R^T H R=(tr H/d)Id
      for every symmetric real matrix H.              (DVS3)

All averages are uniform finite averages. The quadratic maps in DVS2
are precisely the TANGENTIAL maps needed in this argument. Requiring
the identity for every quadratic vector map would be unnecessarily
strong.

Let b(t,x) and O(t,x) be C1 on the original equation base region, with
O orthogonal, and suppose

    |b(t,x)|<=1/8,               div_x b(t,x)<=d L,
    L>=0.                                               (DVS4)

The divergence has NO lower bound. No bound is imposed on b_t, on the
other components of D_x b, or on any derivative of O. Assume the exact
local solution identities

    G_f(t,x,w):=f(t,x,b(t,x)+O(t,x)w),
    G_f(t,x,Rw)=G_f(t,x,w),
       R in G, |w|<7/8.                                (DVS5)

Then some beta in (0,min(1,sigma)) and C, depending only on the target's
d,s,lambda,Lambda, satisfy

    ||f||_(C^(beta/q)(target))
       <= C(1+L)^(beta/sigma)
                       (||f||_(L-infinity(D))+||h||_(L-infinity(Q))).
                                                            (DVS6)

The constants are independent of G and its size, provided DVS1--3
hold exactly, and of all unbounded derivatives just listed. This is a
proper SOLUTION class; no such symmetry is inferred from the kernel.

The full symmetry group of a regular d-simplex satisfies DVS1--3 for
EVERY d>=1. Its elementary verification is in DVS7. For d>=2 this
group contains no central inversion.

## DVS2. The actual moving-frame calculation

Write g=G_f and D=D_x b. At a fixed base define

    a=O^T(b_t+D b),
    Omega=O^T(O_t+sum_i b_i partial_(x_i)O),
    Omega_i=O^T partial_(x_i)O,
    A=O^T D O+Omega,
    Q(w)=sum_i (O w)_i Omega_i w.                       (DVS7)

Each Omega_i and Omega is skew-symmetric, by differentiating O^T O=Id.
In particular Q is a homogeneous quadratic map and

    w dot Q(w)=sum_i (O w)_i (w dot Omega_i w)=0.         (DVS8)

Holding the physical velocity fixed when applying T=partial_t+v.D_x,
the complete chain rule is

    Tf(t,x,b+O w)
      =g_t+(b+Ow).D_x g-[a+A w+Q(w)].D_w g.             (DVS9)

Every frame and center derivative is present in this formula. At the
actual symmetry source b+ORw, exact invariance gives unchanged t and x
derivatives of g and D_w g(Rw)=R D_w g(w). Averaging DVS9 therefore
gives

    average_R Tf(t,x,b+ORw)
       =(partial_t+b.D_x)g-(Abar w).D_w g,
    Abar=average_R R^T A R.                             (DVS10)

DVS1 kills both free spatial transport and a; DVS2 and DVS8 kill the
quadratic term. DVS3 now gives

    sym Abar=(div b/d)Id.

Thus write

    Abar=c Id+K,        c=div b/d<=L,       K^T=-K.       (DVS11)

The skew matrix K need not vanish or be bounded structurally. Its
time and space variation will cause only a rotation. The scalar c may
be arbitrarily negative. Neither of those features is a hidden error
term in the estimate.

## DVS3. Localizing before using essential source bounds

Use the fixed radial cutoff chi from RCG, equal to one on B_(13/16)
and supported in B_(7/8), and put ghat=chi g, extended by zero. It is
invariant under G. For |w|<3/4 every actual source b+ORw has norm
less than 7/8. Orthogonal mark changes preserve the original stable
bounds and increment evenness at each source separately.

The essential-norm issue is handled exactly as in the audited RCG
proof: FIRST discard the true physical receiving tail |increment|>=1/16
at cost C Lambda M, where M=||f||_(L-infinity(D)). On the remaining
compact classical patch, the equation's continuous transport and
extremal expressions promote the essential-source inequalities to all
sources. Restore the bounded cutoff tail afterward. No continuity or
pointwise essential-norm bound is imposed on the true far exterior.

The isotropic extremals commute with every R on the invariant ghat.
Averaging the upper and lower inequalities separately in DVS10 gives

    M^-ghat-H_* <= (partial_t+b.D_x)g-(c w+K w).D_w g
                                         <= M^+ghat+H_*,
    H_*=||h||_(L-infinity(Q))+C Lambda M,               (DVS12)

on the same compact patch |w|<3/4. Here chi is locally one, so g and
ghat have the same displayed derivatives. The average does not assert
that the original kernel rows at different symmetry sources coincide.

## DVS4. A conformal matrix flow with no inverse bound

Fix a terminal comparison point (t,x). Follow x_s'=b(s,x_s) backward
from x_t=x on an interval of length

    H0=min(1/16, log(E)/(1+L)),       E=51/50.           (DVS13)

The bounded size of b keeps this path in the same enlarged interior
spatial patch as RCG. C1 gives local existence and uniqueness. No
bound on the spatial derivative of b enters this containment argument.

Along the path solve backward from t

    p_s'=-c(s,x_s)p_s,                p_t=1,
    R_s'=-K(s,x_s)R_s,                R_t=Id.           (DVS14)

The coefficients are continuous and bounded on each particular
compact path; their bounds need not be structural. Skew symmetry gives
R_s^T R_s=Id exactly, and

    p_s=exp(integral_s^t c(r,x_r)dr),
    0<p_s<=exp(L H0)<=E.                               (DVS15)

There is NO claimed structural positive lower bound for p_s. In a
strongly compressive center p_s can be extremely small. This is why
the two-sided matrix argument in MVF would be insufficient to prove
the present one-sided statement.

Set P_s=p_s R_s. It solves P_s'=-(c Id+K)P_s=-Abar P_s.
Consequently

    U(s,y)=ghat(s,x_s,p_s R_s y)

has s derivative exactly the middle expression of DVS12. The physical
velocity source remains admissible whenever |y|<47/64, because

    |p_s R_s y|<=E(47/64)<3/4.                         (DVS16)

The conformal mark substitution has an EXACT scalar scaling:

    M^+_w ghat(s,x_s,p_s R_s y)=p_s^(-sigma) M^+_y U(s,y),
    M^-_w ghat(s,x_s,p_s R_s y)=p_s^(-sigma) M^-_y U(s,y).
                                                            (DVS17)

Unlike a general anisotropic matrix change, it does not change the
ratio of the two ellipticity constants or introduce a condition number.

## DVS5. Change only the scalar clock

For s in [t-H0,t] define

    theta(s)=integral_(t-H0)^s p_r^(-sigma)dr.

For each candidate this is finite, C1, strictly increasing and has a
C1 inverse: p is positive and continuous on a compact interval. The
final clock length Theta=theta(t) satisfies

    Theta>=H0 E^(-sigma).                              (DVS18)

There is no need for an upper bound on Theta. If V(theta,y)=U(s(theta),y),
DVS12 and DVS17 become the ordinary nonlocal parabolic sandwich

    M^-V-p_s^sigma H_* <= partial_theta V
                                      <= M^+V+p_s^sigma H_*.
                                                            (DVS19)

Its source is bounded by E^sigma H_*, its sup norm by M, and its
ellipticity constants are exactly lambda,Lambda. Extract the final
clock subinterval of length H0 E^(-sigma)/2. Its physical inverse lies
within the original strip, so every source-domain margin remains valid.

Apply the ordinary parabolic estimate already proved and audited in
VRH/RCG, on a fixed velocity ball and at radius

    r=min(1/512, [H0 E^(-sigma)/2]^(1/sigma)).           (DVS20)

Its standard rescaling gives a terminal velocity beta-seminorm bounded
by C[r^(-beta)M+r^(sigma-beta)H_*]. Since beta<sigma and H0 is bounded
below by a structural multiple of (1+L)^(-1), this is at most

    C[(1+L)^(beta/sigma)M+||h||_(L-infinity(Q))].        (DVS21)

At the terminal time p_t=1 and R_t=Id. Returning to physical velocities
uses the orthogonal O(t,x), hence preserves their distances. Physical
|v|<=9/16 implies |O^T(v-b)|<=11/16<23/32; these are exactly the
unchanged RCG output margins. The velocity estimate is uniform on the
enlarged physical interior patch.

Finally apply the INHERITED velocity-to-joint implication VM25/VSI to
the ORIGINAL kinetic equation for f. It supplies exponent beta/q and
gives DVS6. Comparing the transformed profiles at different moving-frame
times is unnecessary and would introduce irrelevant frame derivatives.

## DVS6. Precisely why only one side of the divergence enters

The source domain requires only the upper bound p_s<=E. A smaller p_s
enhances the transformed diffusion by p_s^(-sigma). The scalar clock
absorbs that enhancement while decreasing the transformed source.
The clock interval available for the terminal estimate remains at
least H0 E^(-sigma). These three facts explain why no lower divergence
bound is used. For a genuinely anisotropic matrix deformation, a small
singular value can instead destroy the transformed ellipticity ratio;
that different situation is not covered by this argument.

For example, b_N(x)=-(1/16)tanh(N x_1)e_1 has bounded size and nonpositive
divergence, with arbitrarily large compression. In dimensions at least
two, b_N(x)=(1/16)sin(N x_2)e_1 has zero divergence and arbitrarily large
shear. Both are allowed centers with L=0, conditional on DVS5's exact
solution symmetry. These examples concern the geometric assumptions;
they do not assert an arbitrary prescribed f solves the equation.

## DVS7. Elementary verification for every regular simplex

Let N=d+1 and realize R^d isometrically as

    V={w in R^N: sum_i w_i=0}.

The symmetric group S_N permutes the N coordinates and acts
orthogonally on V. Choose any fixed isometry J:R^d -> V and use the
matrices J^T P_pi J in DVS1--3.

First, the average of the permutation action is projection onto its
fixed vectors. A fixed vector has all coordinates equal; its sum is
zero only if it is zero. This proves DVS1.

Second, let Q:V->V be a homogeneous quadratic equivariant map. For
N>=3, the stabilizer of index i permutes all remaining coordinates.
Its invariant quadratic polynomials are combinations of

    w_i^2, w_i sum_(j!=i)w_j,
    sum_(j!=i)w_j^2, sum_(j<k; j,k!=i)w_j w_k.

One way to justify this list without an extension assumption is to
extend Q_i from V by orthogonal projection onto V, then average its
quadratic coefficients over the stabilizer. On V, sum_(j!=i)w_j=-w_i,
so the list reduces to w_i^2 and |w|^2. Full equivariance makes the two
coefficients the same for all i. Since Q takes values in V, summing
its components therefore gives

    Q_i(w)=a [w_i^2-|w|^2/N]                           (DVS22)

for one scalar a. If Q is tangential, then

    0=w dot Q(w)=a sum_i w_i^3.

The vector (1,1,-2,0,...,0) lies in V and its cubed-coordinate sum is
-6. Thus a=0. For N=2 the action on V contains -Id and an equivariant
quadratic map must equal its own negative, so is also zero.

For an arbitrary tangential quadratic Q, its Reynolds average

    Qbar(w)=average_R R^T Q(Rw)

is equivariant, quadratic and tangential: orthogonality preserves the
identity w dot Q(w)=0 term by term. The preceding classification
therefore proves Qbar=0, which is DVS2. Notice that the nonzero map
in DVS22 is an equivariant quadratic map before tangency is imposed;
the stronger all-quadratic cancellation would FAIL for this group.

Third, average the conjugates of a symmetric operator H:V->V. The
average commutes with every permutation. Extend it to R^N by zero on
the constant-vector line. A matrix commuting with all permutations
has a common diagonal entry and a common off-diagonal entry, since
permutations act transitively on those two types of ordered pairs.
Its restriction to V is scalar. Trace is unchanged by orthogonal
conjugation, so that scalar is tr(H)/d. This proves DVS3. The same
argument in fact applies to every real operator, so for this particular
group K in DVS11 is zero. DVS4--5 allowed K to make the general result
available also for groups with a nontrivial skew commutant.

Finally, for d>=2 no permutation acts as -Id on V. Its trace on V
is its number of fixed coordinates minus one, and is therefore at
least -1. The trace of -Id_V is -d<-1. Thus this all-dimensional
example does not quietly impose central inversion.

## DVS8. Dependencies, provenance and limitations

The exact chain rule and source localization extend the frozen MVF
candidate root_moving_velocity_frame_symmetry_holder.md, blob
f8d40d09da8b99a9385b266c15641b782f132afc. Its independent reconstruction
is counter_audit_moving_velocity_frame.md, blob
b5812e1b0cadb6ad2eec5879c7c03f4e38a556e0. The tangential observation
was independently identified by /root/counterexample during that audit;
its forthcoming TFD companion treats threefold and tetrahedral groups.
Credit for that observation is not claimed exclusively here.

The fixed ordinary parabolic estimate, true-tail essential-norm repair,
domain margins and enlarged physical velocity patch are the audited RCG
argument root_reflection_center_graph_holder.md, blob
b8c41cd05eab40f9d0088b3f62fd8ec48707d37d, and its dependencies. The
velocity-to-joint implication is inherited VM25, not a new theorem.

The new content here is the ALL-dimensional simplex verification and
the conformal-flow/scalar-clock proof that needs only an UPPER bound
on the divergence. Every exact symmetry and geometric assumption is
additional to the authoritative target. No resolution of the general
measurable-kernel problem follows from this proper-class theorem.
