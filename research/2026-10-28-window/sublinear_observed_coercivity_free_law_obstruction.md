# Sublinear observed coercivity does not by itself force color communication

Date: 2026-10-28. Construction proposed by `/root`; detailed reconstruction
and proof by `/root/mixed_current`.
Status: complete auxiliary candidate; independent audit requested.
This is an actual FREE kinetic law, with K=0. It disproves an abstract
communication implication from bounded current sources, tagged full support,
and arbitrarily strong sublinear observed coercivity. It does not disprove
any stable-elliptic theorem or the repository target.

## SOC1. The implication being tested

The natural-scale estimate NVC supplies, for an actual truncated stable law,
positive convolved matrix currents satisfying

    M_i^r >= c r^a/[1+log(1/r)]^2 rho_i^r I,
    0<a<1,

along with bounded first-order relative sources. A tempting abstract step
would infer that two such colored currents cannot have mutually singular
unconvolved spatial occupations if each color has full topological support.

The construction below satisfies all those purely current/support properties,
with the stronger bound `M_i^r>=c r^a rho_i^r I` for an arbitrarily small
prescribed positive exponent a. It still has a nontrivial exact spatial
color. Thus a closing argument must retain more of the original stable
dynamics, such as NVC's conditional parent-to-child estimate.

## SOC2. Two singular measures with full support and two-sided power bounds

Choose theta in (1/2,1), as close to 1/2 as desired. Let eta_0 be the law on
[0,1] of

    Y=sum_(k>=1) B_k 2^(-k),

where the B_k are independent Bernoulli(theta), and let eta_1 be the analogous
law with Bernoulli(1-theta). Define

    alpha_min=-log_2(theta)<1,
    alpha_max=-log_2(1-theta)>1,
    a=alpha_max-alpha_min=log_2[theta/(1-theta)]>0.            (SOC2.1)

Each dyadic cylinder of length 2^(-n) has mass between
`(1-theta)^n=2^(-n alpha_max)` and
`theta^n=2^(-n alpha_min)`, under either measure. Covering an interval by
at most a fixed number of dyadic cylinders of comparable length, and finding
one such cylinder inside a smaller interval, gives the corresponding upper
and lower local ball estimates.

For completeness, the two measures are carried by disjoint Lebesgue-null
Borel sets A_0,A_1 inside (0,1): take the sets where the limiting frequency
of binary digit 1 is theta and 1-theta, respectively. The Bernoulli strong
law gives eta_i(A_i)=1. Lebesgue-almost every point has frequency 1/2, so
both A_i have Lebesgue measure zero. Binary-expansion ambiguity affects only
the countable set of dyadic points, which has zero mass for each measure.

Extend to full support on R using positive integer weights

    pi_n=Z_0^(-1) exp(-n^2),       n in Z,
    nu_i=sum_(n in Z) pi_n (n+.)_# eta_i,
    A_i^R=union_(n in Z)(n+A_i).                             (SOC2.2)

Then nu_i(A_i^R)=1, the two carriers are disjoint and Lebesgue-null, and
both measures have full topological support and all exponential moments.
For every compact interval K, there are c_K>0 and a global C<infinity such
that, for 0<r<=1,

    c_K r^(alpha_max)<=nu_i(B_r(x))<=C r^(alpha_min),
    x in K,                                               (SOC2.3)

while the upper bound holds for every x in R. The lower bound uses the
minimum of finitely many positive pi_n meeting K+[-2,2]. The upper bound
uses at most three unit cells and pi_n<=1. Constants can be chosen common
to i=0,1.

## SOC3. The actual conservative free kinetic law

Let (v_j)_(j>=1) be distinct real numbers forming a countable dense subset
of R. Choose positive probabilities

    q_j=Z_1^(-1) 2^(-j) exp(-v_j^2).

Take I uniform on {0,1}; conditional on I=i, let X_0 have law nu_i and let
V be independent of X_0 with P(V=v_j)=q_j. Define

    V_t=V,                  X_t=X_0+tV.                    (SOC3.1)

This is an actual conservative kinetic semimartingale with X'=V, no drift
or continuous martingale in velocity, and jump kernel K=0. Initial and
finite-horizon phase laws have all exponential moments. Initial phase is
not compactly supported; no assertion is made that it is.

For every fixed t, every initial color, and every nonempty open phase product
U_x x U_v, choose v_j in U_v. Then

    P(I=i, X_t in U_x, V_t in U_v)
       >=(q_j/2) nu_i(U_x-tv_j)>0.                          (SOC3.2)

Thus each color has full fixed-time phase support, not merely spatial
occupation support.

## SOC4. Nevertheless the colors remain visible from current time and position

For a fixed finite T, define the Borel spacetime carriers

    E_i=union_j {(t,x): 0<t<T, x-tv_j in A_i^R}.             (SOC4.1)

The i-colored occupation mu_i is carried by E_i. It gives zero mass to the
other carrier. Indeed, for j=k, nu_i(A_(1-i)^R)=0. For j!=k, Fubini gives

    int_0^T int nu_i(dz)
                    1_(A_(1-i)^R)(z+t(v_j-v_k)) dt=0,      (SOC4.2)

because for each fixed z the nonconstant affine map of t has a Lebesgue-null
preimage of A_(1-i)^R. Sum over the countably many j,k. Therefore

    mu_0 perpendicular mu_1,
    I=chi(t,X_t) for dt tensor P-almost every (t,path),      (SOC4.3)

where one may take chi=1 on E_1\E_0 and chi=0 elsewhere. Both labels are
nontrivial and conserved initial labels.

The same Fubini argument applies to two DISTINCT velocities within a single
color. Their spacetime carriers are mutually singular. Thus the conditional
velocity given (t,x) is a single v_j at almost every occupation point. The
unconvolved projected occupation is singular and its conditional moment
matrix has rank one, despite the full support in (SOC3.2).

No assertion of mutual singularity at EVERY fixed t is needed: (SOC4.2)
proves exactly the physical-time-retaining occupation statement used by LSP.

## SOC5. Exact bounded-source positive matrix currents

Let W(v)>0 be either exp(-v^2) or (1+v^2)^(-m), m>=1. Put a(v)=(1,v) and
define the actual colored weighted current on the time interior by

    M_i(dt,dx)
       =(1/2) sum_j q_j W(v_j) a(v_j) tensor a(v_j)
                                      dt nu_i(dx-tv_j).      (SOC5.1)

Every term has zero row divergence because its velocity is constant and
its position follows that same velocity. Consequently

    Div M_i=0.                                             (SOC5.2)

There are no interior endpoint sources. The matrices are finite and positive
semidefinite; the chosen W makes W(v)(1+v^2) bounded.

Relative to the ORIGINAL unweighted occupation mu=mu_0+mu_1, they have a
common bounded Borel coefficient A, because the exact color is determined
by (t,x): `M_i=A mu_i`, with the same bounded source G=0. Equally, relative
to weighted mass `nu_i^W=M_(i,00)`, they have normalized (0,0) coefficient
one and the same bounded relative source zero. Both normalizations therefore
fit the natural abstract current formulations under discussion.

## SOC6. Arbitrarily strong power coercivity after spatial observation

Fix any integrable polynomial spatial mollifier

    phi_r(z)=c_b r^(-1)[1+(z/r)^2]^(-b/2),       b>1.

Let M_i^r be the spatial convolution of (SOC5.1). Let rho_i^r denote either
the unweighted colored spatial mass convolution or the weighted one; both
satisfy the uniform upper bound

    rho_i^r(t,x)<=C r^(alpha_min-1).                         (SOC6.1)

To verify it, split the convolution into annuli of radii 2^k r. The local
mass bound in (SOC2.3) gives terms bounded by
`C r^(alpha_min-1)2^(k(alpha_min-b))`, which sum because b>1>alpha_min.
The far tail is bounded by C r^(b-1), smaller than the displayed bound.
Translations by t v_j preserve the global upper estimate, and summing the
q_j weights changes only the constant.

Now fix a compact spacetime observation region. Choose two distinct fixed
velocities v_1,v_2. For j=1,2, the shifted centers x-tv_j stay in a fixed
compact interval. The lower mass estimate in (SOC2.3) and
`phi_r>=c/r` on B_r give

    (nu_i*phi_r)(x-tv_j)>=c r^(alpha_max-1).                 (SOC6.2)

Their two positive current contributions imply

    M_i^r(t,x)
       >=c r^(alpha_max-1)
                 [a(v_1) tensor a(v_1)+a(v_2) tensor a(v_2)]
       >=c' r^(alpha_max-1) I.                             (SOC6.3)

The final fixed matrix is positive definite because v_1!=v_2. Dividing by
(SOC6.1) yields

    M_i^r(t,x)>=c r^a rho_i^r(t,x) I,
    a=alpha_max-alpha_min>0.                               (SOC6.4)

The same bound holds for the sum of the two colors. Choosing theta sufficiently
close to 1/2 makes a as small as desired, in particular smaller than the
natural kinetic exponent 2/(1+sigma) for any fixed sigma in (1,2). Thus this
free model satisfies a STRONGER observed power bound than NVC6.3.

All exponential moments are available, so the polynomial-observation argument
in NVC5 also gives the corresponding logarithmic upper bound for observed
velocity second moments on compact regions. Lack of that upper bound is not
the reason the abstract communication implication fails.

## SOC7. The stable-law information which must not be discarded

This example has zero jump kernel and therefore violates the positive stable
lower bound. In particular it fails NVC4.5 at its decisive conditional step:
given F_s the future velocity equals V_s exactly; taking b=V_s makes the
conditional quadratic at the endpoint zero, whereas NVC4.5 would have the
strictly positive epsilon^2 parent term.

Its observed covariance comes entirely from mixing different singular
ballistic populations in the observation kernel. It is not created by fresh
velocity randomness along the same actual history. Hence an argument using
only the averaged covariance corollary, bounded current sources and topological
support loses exactly the mechanism distinguishing this model from the actual
stable law.

The next closing attempt must retain the conditional parent-to-child quadratic
production, the true jump/variance source, or another temporal renewal identity.
The abstract sublinear-coercivity bridge is false; NVC's actual-law estimate
and the unrestricted mathematical target are not contradicted.
