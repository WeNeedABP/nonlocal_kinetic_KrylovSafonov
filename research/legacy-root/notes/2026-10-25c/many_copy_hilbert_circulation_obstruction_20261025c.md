# A two-scale centered circulation reverses every higher-copy Hilbert sign

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: complete auxiliary candidate, author checked; separate audit requested.
This is an instantaneous functional obstruction, not a counterexample to
projected occupation, a time-integrated estimate, or the target PDE theorem.

## MCO1. Statement and the exact polynomial functional

Fix any integer k>=2, N=2k, and 1<sigma<2. Set gamma=(sigma-2)/2.
On the mass-label circle T=R/(2pi Z), let H have multiplier -i sign(n).
There are smooth strictly positive centered posterior velocity densities
pi_a, with spatial mass identically one and conditional mean identically
zero, for which the exact physical free-transport derivative of the
regularized MHP N-copy primitive is strictly positive. There are also
such data with strictly negative derivative. These derivatives can be made
arbitrarily large in either direction while all fixed velocity moments and
all fixed smooth zeroth-order posterior functionals stay uniformly bounded.
The regularizer can be fixed to epsilon=1.

The proof first uses finitely many velocities and then smooths their atoms.
Let velocities v_i be fixed and p_i(a)>0 satisfy sum_i p_i=1 and
sum_i v_i p_i=0. At the instant under consideration the exact mass-coordinate
free-transport tangent is

    (p_i)_tau=-v_i (p_i)_a.                         (MCO1.1)

Indeed pi_tau=-partial_a[m(v-b)pi], and m=1,b=0 at this instant. The
subsequent evolution need not preserve either spatial constancy condition.

For an ordered group I=(i_1,...,i_k), put

    q_I(a)=product_(j=1)^k p_(i_j)(a),
    s_I=sum_j v_(i_j),  r_I=sum_j v_(i_j)^2,
    R_(I,J)^2=r_I+r_J-(s_I+s_J)^2/N,
    G_(I,J)=(s_I-s_J)/N * (1+R_(I,J)^2)^gamma.

The matrix G is real and antisymmetric. Gaussian-center and feature-scale
integration in MHP show that its epsilon=1 primitive is a strictly positive
constant times

    P(p)=sum_(I,J) G_(I,J)<q_I,H q_J>.             (MCO1.2)

The constant is sqrt(pi/N) Gamma(1-sigma/2), up to MHP's harmless positive
normalization convention. Thus signs can be checked with P. Its exact
transport derivative is

    P_tau=2<q_tau,G Hq>,
    (q_I)_tau=-sum_j v_(i_j) (p_(i_j))_a
                                      product_(ell!=j)p_(i_ell). (MCO1.3)

Skew-adjointness of H and antisymmetry of G give the factor two. In
particular q_tau is not advection by a single group speed.

## MCO2. A nonzero centered loop circulation for every k>=2

Use five dimensionless velocities u=(-2,-1,0,1,2), scaled to v=eta u.
Let

    p=(1,1,1,1,1)/5,
    q=(1,1,6,1,1)/10,
    mu=(0,1,-2,1,0),
    nu=(1,0,-2,0,1).

All four signed/probability vectors are even; mu and nu have zero mass
and first moment. The two probabilities are strictly positive and centered.
Their dimensionless variances satisfy S_q-S_p=1-2=-1, and

    mu_2=2, mu_4=2, nu_2=8, nu_4=32,
    mu_4 nu_2-mu_2 nu_4=-48.                      (MCO2.1)

Consider a loop p+z[mu cos(theta)+nu sin(theta)], with z small enough
for positivity. Let F_I(z,theta) be the fast group transport for unit
angular speed, namely minus the sum in MCO1.3 with p_a replaced by
z[-mu sin(theta)+nu cos(theta)]. Denote angular averaging by an overbar.
Then

    Fbar_I(z)=z^2 c_I+O(z^3),

where, for k=2,

    c_(i,j)=(1/2)(v_i-v_j)(mu_i nu_j-nu_i mu_j),

and for general k this is summed over the binom(k,2) choices of two group
slots, with p in every other slot. The error is a finite polynomial and
uniform for z in a fixed small interval. In fact odd powers have zero
angular average, but that improvement is unnecessary.

Write Delta=q^tensor k-p^tensor k and C_k(eta)=c^T G Delta. We show
C_k(eta)!=0 for all sufficiently small positive eta. Each slot pair makes
an equal contribution. For one fixed pair, freeze k-2 left samples from p
and k right samples from either q or p. With the two distinguished velocities
called v,w, set S_L,S_R for the remaining left and full right sums, and
S=S_L+S_R, D=S_L-S_R. The kernel in that contribution is

    (v-w)(v+w+D)/N * (1+R_N^2)^gamma.

Symmetrization of the two loop directions leaves precisely this expression
paired against mu(v)nu(w); there is no residual factor 1/2. Let B=1/N and
A=1-B. In dimensionless variables,

    R_N^2=A(v^2+w^2)-2Bvw-2BS(v+w)+C,
    C=sum_(other slots) u_i^2-BS^2.                (MCO2.2)

Here MCO2.2 is the unscaled quadratic polynomial; actual spreads multiply
it by eta^2. Expand (1+eta^2 R_N^2)^gamma through cubic order.

Orders zero and one vanish after pairing mu,nu (zero mass/first moments).
At quadratic order, every surviving coefficient is independent of the
remaining samples and cancels between the q and p right laws. At cubic
order the coefficient of v^4 w^2 minus v^2 w^4 that depends on those laws is

    3(A^2+4B^2) C
      +12B^2(A-4B) S^2
      -6B(A^2+4B^2) D S.                          (MCO2.3)

To verify MCO2.3 directly, write the quadratic polynomial as E+L+C,
where E=A(v^2+w^2)-2Bvw and L=-2BS(v+w). The required terms are
(v^2-w^2)[3E^2 C+3E L^2]+D(v-w)3E^2 L. All other terms are either
independent of the remaining samples, killed by zero moments, or odd under
simultaneous sign reversal and vanish for the even frozen laws.

For centered independent frozen samples,

    E S^2=(k-2)S_p+k S_receiver,
    E C=A E S^2,
    E D S=(k-2)S_p-k S_receiver.

Subtracting receivers q and p in MCO2.3 therefore gives

    3k(S_q-S_p)[1-B+7B^2-15B^3].                 (MCO2.4)

Consequently the full group circulation has the expansion

    C_k(eta)=binom(k,2) L_k eta^8+O_(k,sigma)(eta^10),
    L_k=(3/2) binom(gamma,3)(S_q-S_p)
          [1-B+7B^2-15B^3](mu_4 nu_2-mu_2 nu_4). (MCO2.5)

Here binom(gamma,3)=gamma(gamma-1)(gamma-2)/6<0. The polynomial in B
is positive for 0<B<=1/4: it is at least 1-B-15B^3>=33/64>0.
By MCO2.1, L_k is strictly negative. Replacing nu by -nu reverses it.

This is a rigorous finite Taylor expansion, not a numerical asymptotic.
All velocities lie in [-2eta,2eta], so 0<=R_N^2<=4N eta^2.
For 4N eta^2<=1/2 the fourth-order Taylor remainder is bounded by a
constant depending only on gamma times (4N eta^2)^4. The prefactor is
O(eta^2), and all signed measures have fixed finite total variation.
Thus the O(eta^10) remainder in MCO2.5 is uniform and cannot cancel its
nonzero eta^8 leading term when eta is sufficiently small. Fix such an
eta, and orient nu so that C_k(eta)>0 from now on.

## MCO3. The logarithmic background and a rapidly repeated loop

Choose a smooth periodic centered background pbar_delta(a) which equals q
on a fixed left interval ending at -delta/4 and equals p on a right interval
containing (delta,2delta). Its transition near zero has width O(delta);
all other transitions stay a fixed positive distance from zero. It is a
convex combination of p and q and hence uniformly strictly positive.
Put q0(a)=pbar_delta(a)^tensor k.

For 1<=y<=2, the circle Hilbert kernel cot((a-c)/2)/(2pi) gives

    H q0(delta y)=(Delta/pi) log(1/delta)+O(1),     (MCO3.1)

uniformly as delta decreases. To prove this, integrate the constant left
background difference Delta over -c0<c<-C delta: the singular part of the
kernel is 1/[pi(a-c)] and yields log(1/delta)/pi+O(1). The nearby transition
has length O(delta) and distance comparable to delta, so contributes O(1).
The rest is uniformly bounded. The constant p^tensor k has zero periodic
Hilbert transform. All constants in this paragraph depend only on the
fixed background construction, not on delta.

Fix a nonzero smooth cutoff chi supported in (1,2), with 0<=chi<=1.
For an integer carrier frequency L tending to infinity define

    p_(delta,L)(a)=pbar_delta(a)
       +z chi(a/delta)[mu cos(La)+nu sin(La)].     (MCO3.2)

Take z>0 small and fixed so all probabilities remain strictly positive.
Every posterior remains centered. Let Z=q-q0 be the perturbation of the
group law. It is supported in (delta,2delta). The transport of q splits as

    q_tau=(q0)_tau+L F(z chi(a/delta),La)+E_(delta,L),

where the L2 norm of E_(delta,L) is bounded independently of L at each
fixed delta. This error contains cutoff derivatives and other slow terms.
All q and Z are uniformly bounded. Moreover

    ||F||_2<=C sqrt(delta),  ||Z||_2<=C sqrt(delta), (MCO3.3)

with constants independent of delta,L. Therefore H's L2 contraction gives

    |2L<F,G HZ>|<=C L delta.                      (MCO3.4)

This pays every fast self-interaction, including the nonlinear grouped
terms, without assigning them a favorable sign. Every term involving
(q0)_tau or E_(delta,L), divided by L delta, tends to zero as L tends to
infinity at fixed delta. The constants need not be uniform in delta:
the choices below keep this limiting order explicit.

For the remaining fast/background term, ordinary smooth periodic
oscillatory averaging at fixed delta gives

    lim_(L->infinity) (2/delta)<F(z chi(a/delta),La),G Hq0>
      =2 integral_1^2 Fbar(z chi(y))^T G Hq0(delta y) dy.

By MCO3.1 and the loop expansion,

    integral_1^2 Fbar(z chi(y))^T G Delta dy
      =z^2 C_k(eta) integral_1^2 chi^2 dy+O(z^3)>0 (MCO3.5)

when z is sufficiently small. Fix that z first. Combining MCO3.1--5 yields

    liminf_(L->infinity) P_tau/(L delta)
       >=c log(1/delta)-C,    c>0.                (MCO3.6)

The constants c,C are independent of delta. Choose delta sufficiently
small, then L sufficiently large. This proves strict positive transport,
and increasing L proves unboundedness at these fixed delta,z,eta. Reversing
the loop orientation changes the sign of the logarithmically leading
term, while MCO3.4 is unchanged as an absolute bound; the same construction
then yields strict negative transport and unbounded negative magnitude.

The order is: fix k,sigma; choose eta; choose loop orientation and z;
choose delta; finally increase L. No interchange of a nonuniform delta
and L limit is used.

## MCO4. Smooth velocity laws and the precise instantaneous obstruction

Replace each atom at v_i by the same centered narrow Gaussian translated
to v_i. This preserves every mean-zero identity and strict positivity of
the posterior densities. At any fixed delta,L,epsilon=1, the primitive and
its transport derivative converge to their finite-velocity values as the
Gaussian width tends to zero. This follows by dominated convergence in
the finite Gaussian-mixture formulas: G is smooth with polynomial growth,
and the transport introduces at most one additional velocity factor.
Uniform Gaussian moments dominate. Thus each strict sign above persists
for smooth strictly positive posterior densities.

For a sequence with growing L, one can first fix a sufficiently small
Gaussian width preserving the nonzero loop coefficient and the sign of
MCO3.5, then apply the same two-scale proof directly to the mixture laws.
Hence all fixed velocity moments, and all smooth zeroth-order posterior
functionals on this compact mixture family, stay bounded independently
of L. Many-copy inverse moments, when finite for the chosen sample number,
are likewise uniformly bounded on this strictly positive Gaussian-mixture
family. This is not a statement about inverse moments of atomic laws.

Any fixed smooth local entropy has a transport derivative at these data
bounded by C L delta plus a delta-dependent L-independent term: its
first differential is bounded on the compact mixture family, and the
only fast derivative is supported in an interval of length delta.
Therefore adding such a local entropy cannot offset a fixed nonzero
multiple of P for every profile: choose the loop orientation to agree
with that multiple, then make the logarithm in MCO3.6 dominate its local
constant. A correction depending only on mass and mean also has zero
first derivative at these data whenever its first differential vanishes
at constant mass/mean (as does the current mass-momentum Hilbert primitive).

These conclusions concern coefficient-independent instantaneous closure.
The data are not asserted to be reached at positive time by the actual
stable-like laws, and no physical-time integral has been made large.
Nonlocal corrections depending on centered shape, actual-law temporal
cancellation, and solution-specific arguments remain open.

## What this changes

SNT's negative quadratic form around a spatially homogeneous posterior is
valid. It cannot be extrapolated to a nonlinear sign for k>=2: a second,
widely separated spatial scale turns the grouped posterior circulation
into a logarithmically amplified term. The earlier one-scale numerical
searches did not include this mechanism. This note rules out the proposed
universal nonlinear MHP monotonicity even before variable mass or mean
is introduced; it does not refute the full mathematical target.
