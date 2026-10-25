# Actual kinetic laws do not pay the diagonal radial-label information cost

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete auxiliary candidate, author checked; separate review requested.
This is an obstruction to one entropy closure, not to the target Holder estimate.

The earlier DO1 and LSI3 constructions used a frozen Haar prior not asserted
to solve the forward equation. The construction below removes that limitation:
one fixed smooth compactly supported probability seed generates actual kinetic
laws, with uniformly bounded densities, for which the physical-time integrated
diagonal posterior coefficient energy grows linearly in the number of shells.
The kernels also preserve Lebesgue measure. Thus the large error is not itself
a sign of forward concentration; it records cancellation lost by the squared
coefficient estimate.

## ARI1. Statement and precise scope

Fix d=1, 0<sigma<2 and 0<lambda<Lambda. Let S_h be the triangular kinetic
smoother from `scalar_entropy.md`, SE4:

    Phi_h(xi,eta)=c c_sigma integral_0^h (1-r/h)|eta-r xi|^sigma dr,
    Fourier(S_h)=exp(-Phi_h),     c=lambda/2.

There exist one smooth compactly supported probability density rho_0 on R^2,
constants c_*>0, and, for every positive integer N, an autonomous measurable
increment-even kernel

    K_N(v,v+w)=b_N(v,w)|w|^(-1-sigma),
    lambda<=b_N<=Lambda,

with an existing actual kinetic law mu_t^N starting at rho_0, such that the
following holds. For the actual posterior fields

    p_(t,h)=S_h mu_t^N,
    q_(t,h,w)=S_h[b_N(.,w)mu_t^N],
    a_(t,h,w)=q_(t,h,w)/p_(t,h),

set

    E_N(t,h)=integral_R |w|^(-1-sigma) integral_R^2
      min(p_(t,h)(x,v),p_(t,h)(x,v+w))
      |a_(t,h,w)(x,v+w)-a_(t,h,w)(x,v)|^2 dx dv dw.

Then, for every 0<T<=1,

    integral_0^T integral_0^1 E_N(t,h) dh dt >= c_* T N.     (ARI1.1)

The seed and c_* may depend on the fixed structural parameters and the
smoother normalization, but neither depends on N. In addition,

    sup_(N,t>=0) ||mu_t^N||_infinity <= ||rho_0||_infinity.  (ARI1.2)

In (ARI1.2) a measure is identified with its actual density. The coefficients
are smooth in v for each N; no coefficient-derivative bound is claimed uniform
in N. The conclusion also holds after replacing b_N by b_N-c, since a constant
shift cancels from all posterior differences.

## ARI2. A shell correction that preserves Lebesgue measure exactly

Put a0=(lambda+Lambda)/2 and epsilon=(Lambda-lambda)/2. Define

    A=integral_1^(3/2) (1-cos r)r^(-1-sigma)dr >0,
    B=integral_(3/2)^2 (1-cos r)r^(-1-sigma)dr >0.

Let q be even, supported on 1<=|r|<2, equal to B/(A+B) on
1<=|r|<3/2 and to -A/(A+B) on 3/2<=|r|<2. Thus |q|<=1 and

    integral_R q(r)(cos r-1)|r|^(-1-sigma)dr=0,             (ARI2.1)
    D_q=integral_R q(r)^2(1-cos r)|r|^(-1-sigma)dr>0.       (ARI2.2)

For the finite index range j=1,...,N, take n_j=2^j,
I_j={1/n_j<=|w|<2/n_j}, and set

    b_N(v,w)=a0+epsilon cos(n_j v)q(n_j w) for w in I_j,
             a0                                  otherwise.

The shells are disjoint up to null endpoints, and the stated evenness and
ellipticity are immediate. For the velocity generator

    L_N phi(v)=PV integral (phi(v+w)-phi(v))b_N(v,w)|w|^(-1-sigma)dw,

the variable part has finite jump activity for each N. Its adjoint on the
constant function is the ordinary finite integral

    L_N^*1(v)=epsilon sum_j integral_(I_j)
       [cos(n_j(v-w))-cos(n_jv)]q(n_jw)|w|^(-1-sigma)dw=0. (ARI2.3)

Indeed the sine term is odd in w, and the remaining cosine term is zero
by scaling (ARI2.1). The translation-invariant a0 term also annihilates 1.
Adding kinetic transport v partial_x preserves this identity for full
Lebesgue measure dx dv, since its divergence is zero.

For completeness, the law is an actual process, not only a formal adjoint
solution. Let U_N be the union of the shells and split its kernel into the
translation-invariant Levy density

    [a0-epsilon 1_(U_N)(w)]|w|^(-1-sigma)

and the nonnegative finite-activity state-dependent density

    epsilon 1_(I_j)(w)[1+cos(n_jv)q(n_jw)]|w|^(-1-sigma).

The first is bounded below by lambda times the stable density. The second
has a finite uniform proposal rate for each fixed N, so thinning a Poisson
proposal process constructs it on top of the first Levy process. Between
jumps, position follows the time integral of velocity. This gives a
nonexplosive kinetic process; the finite proposal rate may grow with N.

The finite-jump adjoint is a bounded operator on L1; both its incoming
and outgoing rates are bounded. Its incoming minus outgoing rate on 1
vanishes by ARI2.1. Uniformize at a finite rate larger than all outgoing
rates. The resulting positive Markov step preserves Lebesgue measure, and
so does its finite-jump semigroup. The additive kinetic Levy semigroup
preserves Lebesgue measure because its initial-point map is an affine
shear of determinant one for every noise path. The L1 bounded-perturbation
construction (equivalently, alternating these two semigroups and passing
to the kernel limit) preserves this invariance for the full process.
No strong-continuity assertion on all of L-infinity is needed. Applying
the transition kernel to rho_0 dz<=||rho_0||_infinity dz proves (ARI1.2),
and positivity plus probability conservation gives L1 contraction. Global
Lebesgue measure is used only as an invariant sigma-finite reference,
never as a probability law.

## ARI3. The posterior edge functional is stable in prior L1 distance

Let S be any probability convolution operator and let a(z) be any label
with |a|<=M. Given finite positive densities mu,mu', write

    p=S mu, q=S(a mu),       p'=S mu', q'=S(a mu').

For an increment ell define

    J_ell(mu,a)=integral min(p(z),p(z+ell))
                    |q(z+ell)/p(z+ell)-q(z)/p(z)|^2 dz.

Zero-density terms are defined by continuous extension. Then

    |J_ell(mu,a)-J_ell(mu',a)| <=16 M^2 ||mu-mu'||_1.       (ARI3.1)

Here is a direct proof, including small denominators. On the cone
|q_i|<=M p_i, p_i>=0, consider

    G(p_0,q_0,p_1,q_1)=min(p_0,p_1)(q_0/p_0-q_1/p_1)^2.

On the region p_0<=p_1, set r_i=q_i/p_i. The derivatives with respect to
q_0,q_1 have absolute value at most 4M. Those with respect to p_0,p_1
are respectively r_1^2-r_0^2 and 2(p_0/p_1)r_1(r_0-r_1), hence have
absolute value at most 4M^2. The opposite region is symmetric. The cone
is convex, and G is continuous at p_i=0, so integrating the derivative
along line segments proves the corresponding global Lipschitz estimate.
Spatial integration and translation invariance give

    |J-J'|<=8M^2||p-p'||_1+8M||q-q'||_1.

Probability convolution contracts L1, and
||a(mu-mu')||_1<=M||mu-mu'||_1. This proves ARI3.1.

## ARI4. One fixed broad seed stays close to a flat box

Every process in ARI2 has the uniform maximal displacement bound

    P_(x,v)(sup_(0<=s<=1)|V_s-v|>B)<=C B^(-sigma), B>=1,  (ARI4.1)

with C independent of N. To reconstruct it, split velocity jumps at B/2.
The rate of larger jumps is at most C Lambda B^(-sigma). The remaining
symmetrically compensated martingale has expected quadratic variation
at most C Lambda B^(2-sigma), and Doob's L2 inequality pays its B-sized
excursion. Increment evenness gives zero compensated drift for every
predictable state. The same proof applies to any bounded stopping horizon.

Let E=[-S,S]x[-R,R], c0=1/(4RS), and rho_box=c0 1_E. Because Lebesgue
measure is invariant, its evolved density rho_t satisfies 0<=rho_t<=c0.
Consequently

    ||rho_t-rho_box||_1=2 P_(rho_box)(Z_t not in E).

If |V_0|<=R-B and the event in ARI4.1 fails, velocity remains in [-R,R].
For every |V_0|<=R on that same event, the position displacement up to
time 1 is at most R+B. Hence, uniformly for t in [0,1],

    ||rho_t-rho_box||_1
       <=2[B/R+(R+B)/S+C B^(-sigma)] =:delta.              (ARI4.2)

Choose B large, R a multiple of 2pi comparable to B^2, and S=R^2.
Then delta can be made as small as needed, independently of N.

Finally choose one C-infinity compactly supported probability mollifier
eta and put rho_0=eta*rho_box. Its distance delta_0 from rho_box tends to
zero as R,S grow (or by shrinking the mollifier). L1 contraction and
ARI4.2 show that the actual law starting from this single smooth rho_0
satisfies

    sup_(N,0<=t<=1)||mu_t^N-rho_box||_1<=delta+delta_0.     (ARI4.3)

The maximum principle also proves ARI1.2 for this seed.

## ARI5. A flat interior retains a positive amount of every shell energy

Write g_h for the triangular convolution density. Its velocity marginal
has Fourier transform exp(-kappa h|eta|^sigma), where kappa=c c_sigma/2.
The phase increment has a uniform tail bound

    sup_(0<h<=1) P_(g_h)(|X|+|V|>L)<=C L^(-sigma), L>=1. (ARI5.1)

This follows directly from its Levy measure: its jumps are (-rw,w) with
0<=r<=h<=1 and measure c(1-r/h)dr |w|^(-1-sigma)dw. Split large and
small phase jumps as in ARI4.1, with |(-rw,w)|<=sqrt(2)|w|. The same
finite stable intensity bound is uniform in h<=1.

Let J=[-S/2,S/2]x[-R/2,R/2]. For z=(x,v) in J and |w|<=1, both z and
z+(0,w) lie a distance at least R/2-1 from the complement of E in the
coordinate directions. With eta_R=C(R/2-1)^(-sigma), ARI5.1 gives

    |S_h rho_box(z)-c0|<=c0 eta_R,
    |S_h(b_N(.,w)rho_box)(z)-c0 b_infinity(h,v,w)|
                                                    <=c0 Lambda eta_R,

at both endpoints, uniformly in 0<h<=1, where for w in I_j

    b_infinity(h,v,w)=a0+epsilon q(n_jw)
                                exp(-kappa h n_j^sigma)cos(n_jv).

Choose R large enough that eta_R<1/2. Division by S_h rho_box changes
b_infinity by at most C Lambda eta_R. Using |u+e|^2>=|u|^2/2-|e|^2,
and lowering constants if necessary, therefore gives

    J_(0,w)(rho_box,b_N(.,w))
       >=(epsilon^2/16)q(n_jw)^2 exp(-2kappa h n_j^sigma)
                                      (1-cos(n_jw))-C Lambda^2 eta_R.
                                                               (ARI5.2)

The constants are uniform in N,j,w,h. To check the normalization,
the interval [-R/2,R/2] contains an integer number of every period
2pi/n_j, since R is a multiple of 2pi. The average of
[cos(n_j(v+w))-cos(n_jv)]^2 on it is exactly 1-cos(n_jw), and
c0|J|=1/4. The loss from the two endpoint approximations is bounded
by C Lambda^2 eta_R after integration, so the displayed 1/16 factor
is obtained as follows: min(p,p_shift)>=c0/2 and the square inequality
give c0/4 times the ideal square; c0|J|=1/4. Thus 1/16 is the stated
coefficient. No sharp constant is needed.

## ARI6. Physical-time integration and the conclusion

Apply ARI3.1 with M=Lambda and ARI4.3. The actual-law edge energy is
at least the right side of ARI5.2 minus
16 Lambda^2(delta+delta_0). Integrate w in I_j and h in

    H_j=[(1/2)n_j^(-sigma), n_j^(-sigma)] subset (0,1).

Scaling and ARI2.2 show that the positive term is exactly

    c_main=(epsilon^2 D_q/16)
                   integral_(1/2)^1 exp(-2kappa u)du >0.        (ARI6.1)

The integrated error is at most C Lambda^2(eta_R+delta+delta_0), because

    |H_j| integral_(I_j)|w|^(-1-sigma)dw
          =(1-2^(-sigma))/sigma,

independent of j. Choose the box and mollifier once so that this error
is at most c_main/2. This choice is independent of N and t. Since the
w-shells are disjoint, their (h,w) rectangles are disjoint even if the
h-intervals overlap. Nonnegativity permits summing the resulting bounds:

    integral_0^1 E_N(t,h)dh >=(c_main/2)N,     0<=t<=1.

Integrating physical time proves ARI1.1 with c_*=c_main/2.

## Consequence and next mathematical obligation

The actual forward PDE, bounded initial entropy, bounded evolving density,
and physical-time integration do not supply a uniform bound for this
nonnegative diagonal coefficient error. The failure persists for one fixed
smooth seed and actual full kinetic laws, so merely imposing those premises
does not repair DO1/LSI3.

This does not refute backward regularity or even forward integrability for
these kernels: their forward densities are uniformly bounded by ARI1.2.
It also does not exclude a *signed* physical-time cancellation. For the invariant flat density, the exact collision entropy production
vanishes locally or per unit volume (no finite global Lebesgue entropy is
assigned), while
the squared coefficient error is large. Any successful full-class entropy
argument must preserve cancellation before replacing coefficient increments
by their positive squares, or use a different quantity. The concrete next
test is the exact incoming-minus-outgoing coefficient balance, rather than
an absolute radial-label Fisher bound.
