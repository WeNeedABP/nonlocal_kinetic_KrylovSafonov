# A kinetic Bellman barrier gives an actual subquadratic pair trace

Date: 2026-11-02. Author: `/root/carrier_packing`, with the all-order
extension and regularization suggested independently by `/root`.
Status: complete candidate; independent audits requested. This is an
actual-law auxiliary improvement, not a resolution of the target.

## BPT1. Statement and scope

Let D'=Y in one dimension, with D continuous and Y cadlag. Suppose the
actual predictable jump row of Y is increment-even, has no continuous
martingale part or symmetric-truncation drift, and satisfies

    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma),
    0<sigma<2.                                         (BPT1)

Full history dependence is allowed. The result also holds if the lower
bound is imposed only for |w|<=r_*, with the same global upper bound;
then the potential estimate includes a constant times elapsed time.
In particular this includes the bounded-jump auxiliary laws used in
MAP/CPT, with their retained small-mark lower floor.

There exists a structural number

    0<q<min(1,sigma),
    p_0=1+q<min(2,1+sigma),                            (BPT2)

for which the following conditional crossing potential is finite. At
a stopping time tau with D_tau=0 and |Y_tau|<=B, on any fixed finite
remaining horizon,

    E[ sum_(tau<=t<T: D_t=0, Y_t>0) Y_t^q | F_tau]
                         <=C_B,T.                      (BPT3)

The sum is over right-moving visits. A visit at the initial stopping
time is included. Negative visits have the analogous estimate. The
bound is obtained from a uniform spatial tube estimate; no future
crossing event is inserted into a compensator.

For two independent actual kinetic paths, take D=X-X'-z and Y=V-V'.
Their pair row again satisfies BPT1 with changed structural constants.
On any buffered strip, the inherited spatial PTC estimate and the
first-hit argument in CPT then give, uniformly in z and tube width,

    E integral_I delta^(-1) 1_(z<X-X'<z+delta)
          |V-V'|^p 1_(|V|,|V'|<=B) dt
                  <=C_B,p |I|^beta,     p>=p_0,         (BPT4)

where beta>0 is the same spatial PTC exponent used in CPT. A normalized
smooth one-sided tube may be used equivalently. This strictly improves
the previous universal exponent p=2, and also improves the previous
sigma<1 range p>1+sigma.

The construction does not reach p=sigma. Its quantitative exponent
depends on the ellipticity contrast. It does not prove source
domination of the crossing trace or exclude arbitrary graph carriers.

## BPT2. Uniform positive curvature of an even homogeneous profile

Put k=1+sigma. For a,c>=0 define

    S(y)=[(y^2+a^2)^(k/2)+c^k]^(1/k),
    E_q(y)=S(y)^q.

At points where S>0, there is a choice q as in BPT2 and a constant c_0>0
such that EVERY row K satisfying the global bounds in BPT1 obeys

    L_K E_q(y)>=c_0 S(y)^(q-sigma).                    (BPT5)

Here L_K f=(1/2) integral [f(y+w)+f(y-w)-2f(y)] K(w)dw.
We prove this rather than assuming a fractional-power harmonic formula.

By scaling it suffices to normalize S(y)=1. The parameters then range
over the compact set

    (y^2+a^2)^(k/2)+c^k=1.

For sigma>1, first take q=1. The function
[(z^2+a^2)^(k/2)+c^k]^(1/k) is convex in z: it is the l^k norm of
(sqrt(z^2+a^2),c), and that norm is convex and nondecreasing in its
nonnegative first coordinate. Its symmetric increment is nonnegative.
On the normalized compact parameter set its increment for, say,
2<=|w|<=3 has a uniform strictly positive lower bound. This remains true
at a=c=0, |y|=1, where the profile is |z| and those increments cross
the corner.

The weighted integral of the second difference is uniformly continuous
as q tends to 1 from below. For |w|<=1/4, the normalized profiles have
uniform local C2 bounds: either |y| is bounded away from zero or one
regularizing parameter is. The condition k>2 handles the possible
a=0 corner when c is positive. Thus the small-increment bound is Cw^2.
For large w the bound is C(1+|w|), integrable against |w|^(-1-sigma)
because sigma>1. Uniform continuity on the intervening compact set
finishes the dominated argument. The positive integral persists and
the negative part tends uniformly to zero. Therefore the lower Pucci
integral, lambda times the positive part minus Lambda times the
negative part, is positive for q<1 sufficiently close to 1. We may
also choose q>sigma-1. This proves BPT5 in this regime.

For 0<sigma<=1, choose q<sigma sufficiently close to sigma. On the same
normalized parameter set, and uniformly for q in [sigma/2,sigma), the
negative part of the weighted second difference is bounded. At small
w use C|w|^k when k<2 and Cw^2 when k=2. Both are integrable, since
k=1+sigma>sigma. These bounds follow by composing the uniformly
C^(1,k-1) function |z|^k with the smooth positive outer power on a
normalized neighborhood; if a or c vanishes, the other normalized
coordinate or |y| stays bounded away from zero. The middle range is
compact. For |w|>=R, with a fixed sufficiently large R, the second
difference is positive and at least c|w|^q, uniformly in the normalized
parameters and q in this interval. Its lower-row integral is at least

    c lambda R^(q-sigma)/(sigma-q),

which diverges as q increases to sigma. It dominates the uniformly
bounded negative part weighted by Lambda. This again proves BPT5.

All constants below are fixed after choosing ONE such q. No estimate
uniform in q approaching its endpoint is asserted.

## BPT3. The odd crossing profile and transport correction

Use regularization a>0 and a small constant b>0, and now put

    S_a(D,Y)=[(Y^2+a^2)^(k/2)+b|D|]^(1/k),
    E_a=S_a^q,
    O_a=sgn(D) Y S_a^(q-1).

For D!=0, the normalized odd profile has the uniform generator bound

    |L_K O_a|<=C_0 S_a^(q-sigma).                      (BPT6)

To check it, divide by S_a and normalize exactly as in BPT2. The odd
function z[(z^2+a^2)^(k/2)+c^k]^((q-1)/k) has bounded local second
derivatives at normalized points. In the only potentially nonsmooth
limit a=0, z=0, c>0, its correction to a linear function is of order
z|z|^k, which is C2 because k>1. The large-increment growth is |w|^q,
integrable since q<sigma. This proves the uniform absolute integral
bound and hence BPT6 for arbitrary even admissible rows.

Direct differentiation away from D=0 gives

    |Y partial_D E_a|<=C_1 b S_a^(q-sigma),
    Y partial_D O_a
       =-(1-q)b/k Y^2 S_a^(q-1-k)
       >=-C_2 b S_a^(q-sigma).                         (BPT7)

Choose b so small that C_1 b<=c_0/2. Thus

    (Y partial_D+L_K)E_a>=(c_0/2) S_a^(q-sigma).

Choose a fixed M sufficiently large, depending on C_0,C_2,b,c_0, and
put U_a=O_a+M E_a. Away from D=0,

    (Y partial_D+L_K)U_a>=0.                          (BPT8)

The even profile is continuous across D=0. The odd profile has the
jump 2Y(Y^2+a^2)^((q-1)/2). Therefore its distributional transport
derivative supplies the positive measure

    (Y partial_D+L_K)U_a
       >=2 delta_0(D) Y^2(Y^2+a^2)^((q-1)/2).          (BPT9)

No fractional operator is being applied in D. Its absolute value and
the jump in O_a are handled by this first distributional derivative.

For a lower floor only on |w|<=r_*, BPT9 holds with an additional
negative constant on the right. Indeed E_a and O_a are uniformly
q-Holder in Y, independently of a,D. For E_a this follows from the
1-Lipschitz property of S_a in Y and the concave q power. For the odd
profile its derivative lies between q S_a^(q-1) and S_a^(q-1), and
integration gives the same Holder estimate. Deleting the missing
large-mark lower contribution therefore costs at most
C integral_(|w|>r_*) |w|^q |w|^(-1-sigma)dw<infinity.

## BPT4. Legal regularization for the actual row

Let eta_delta be a nonnegative smooth probability density supported in
(0,delta), and convolve the WHOLE U_a in D only:

    U_(a,delta)(D,Y)=integral eta_delta(z)U_a(D-z,Y)dz.

This is smooth in D and C2 in Y for a>0, with finite jump generator.
Transport commutes with this convolution. Although the actual row may
depend on D,Y and the entire history, BPT9 was proved for EVERY row
in the ellipticity class. At the present state, hold that row fixed
inside the convolution. Consequently

    (Y partial_D+L_(K_t))U_(a,delta)(D,Y)
      >=2 eta_delta(D)Y^2(Y^2+a^2)^((q-1)/2)-C_* .     (BPT10)

Here C_*=0 for a global lower floor. This argument does not translate
the coefficient along with the test and does not freeze the future
control. No convolution in Y, which would mix rows, is used.

The profiles have the uniform growth bound, for a,delta<=1,

    |U_(a,delta)(D,Y)|
          <=C[1+|Y|^q+|D|^(q/(1+sigma))].             (BPT11)

Upper stable maximal estimates give conditional moments of any order
q'<sigma for the future increment of Y on a finite horizon. Choose
q<q'<sigma. Since D evolves by integrating Y, these estimates also
give uniform integrability of BPT11 after localization. Ito's formula
for U_(a,delta), stopping first on bounded phase sets and then removing
the stopping by this uniform integrability and Fatou, gives

    E[ integral_tau^T eta_delta(D_t)
             Y_t^2(Y_t^2+a^2)^((q-1)/2)dt | F_tau]
      <=C E[1+|Y_tau|^q+|Y_T|^q
          +|D_tau|^(q/k)+|D_T|^(q/k) | F_tau]+C_*T.   (BPT12)

The same bound holds from a deterministic source, with its actual
moment terms. All martingale arguments use predictable tests of the
current process. There is no compensation of a future visit count.

Because q<1, the integrand increases as a decreases to zero. Monotone
convergence yields a uniform bound for

    E[ integral_tau^T eta_delta(D_t)|Y_t|^(q+1)dt
                                                     | F_tau].

At D_tau=0, |Y_tau|<=B, the endpoint moments in BPT12 are bounded by a
structural constant depending on B and the remaining horizon. This
gives the uniform conditional crossing potential promised in BPT1.

## BPT5. Right visits, the time bound, and the exact improvement

At every right-moving visit D_t=0, Y_t>0, right continuity gives a
short strictly increasing outgoing segment of D. Changing variables
from time to D on that segment shows

    integral eta_delta(D_s)|Y_s|^(q+1)ds ->Y_t^q.

The one-sided support of eta_delta captures the FULL outgoing weight,
including when the visit is the initial stopping time. For any finite
collection of visits the outgoing intervals can be made disjoint.
Fatou, then exhaustion of the countable set of right visits, proves
BPT3. This argument makes no assertion at tangent visits with Y=0.

For BPT4 repeat the already audited CPT first-hit proof with Y^q in
place of Y. On I=[a,a+h], stop at the first visit to

    D=0, Y>=c, |V|<=B, |V'|<=B.

The conditional bound BPT3 pays all subsequent positive visits by a
uniform constant times the probability of this first hit. If a path
starts outside the 2B velocity patch but reaches the B patch, a velocity
increment of at least B is necessary. Otherwise, outside an event of
probability O(h), both velocities stay within 3B. A level hit then
requires |D_a|<=6Bh. Independence and buffered spatial PTC give

    P(first hit in I)<=C(h^beta+h)<=C h^beta.

Let c decrease to zero, and handle negative visits by reversing D.
Ordinary coarea crossings are a subset of these right visits. The
one-dimensional area formula, followed by integration over the tube
level, proves BPT4 for p=p_0. On the bounded velocity patch, higher
p are dominated by a constant times the p_0 weight. Endpoint conventions
can be handled with half-open intervals or an arbitrarily small buffer;
the same conditional argument pays a visit at the initial endpoint.

Thus the Bellman correction makes a real, contrast-dependent advance
beyond the scalar monotone test: p_0<2 at every stable order, and
p_0<1+sigma when sigma<=1. It retains the actual row, stopping times,
and physical source. It still leaves a gap to the stable exponent
sigma, and the trace's absolute continuity with respect to source
occupation remains unproved.

## BPT6. A new vanishing trace on each compact graph piece

Let S be a compact subset of phase spacetime, lying in a bounded
velocity patch and over a buffered time strip. Suppose its projection
to (t,x) is injective in velocity: S is the graph of a single velocity
over its compact base E. Compactness then makes that velocity function
b continuous on E. Let omega be its uniform modulus of continuity.

For two actual particles restricted to S at the SAME time, a tube
|X-X'|<=delta implies |V-V'|<=omega(delta). Hence BPT4 gives

    E integral_I delta^(-1) 1_(0<X-X'<delta)
       |V-V'|^2 1_((t,X,V) in S)1_((t,X',V') in S)dt
             <=C omega(delta)^(2-p_0)|I|^beta ->0.     (BPT13)

The same holds for the symmetric tube. No regularity of the boundary
of E is required. For a Holder graph modulus of exponent alpha, the
right side is O(delta^(alpha(2-p_0))). This is the benefit of the strict
subquadratic gain; the earlier p=2 bound alone gave no such decay.

This is a statement about restricting BOTH incoming particles BEFORE
taking the tube limit. It is not a claim that restriction to S commutes
with a weak trace limit. In particular mixed S/complement tubes are
not controlled by BPT13. Exhausting an arbitrary occupation graph by
compact pieces does not remove them: MAP5's free smooth/Cantor mixture
already shows how a small complementary ordinary occupation can carry
a nonvanishing mixed quadratic trace. The stable lower floor is present
in BPT, but this estimate supplies no new comparison for that mixed
term. A whole uniformly continuous graph has vanishing local quadratic
trace, but its exclusion is already covered by the stronger SCG proper
class result; no duplicate general graph theorem is inferred here.

## BPT7. The unused strict slack also controls a joint negative power

The choice of M in BPT3 can leave a strictly positive multiple of
S_a^(q-sigma) on the right of BPT9. Retain that term through the same
D-only convolution and actual Ito argument. Fatou after removing the
regularizations gives, for the same admissible source moments,

    E[ integral_tau^T
       (|Y_t|^(1+sigma)+b|D_t|)^((q-sigma)/(1+sigma))dt
                                                 |F_tau]<=C. (BPT14)

At the joint origin the integrand is understood as infinity, so the
bound also rules out positive time spent there. The lower-cutoff
version again has only a constant horizon cost. This follows from
the already proved barrier with strict slack and does not require a
new estimate. It is a joint pair occupation potential, not a density
or a domination statement for the crossing source. Its small
contrast-dependent exponent by itself does not close the graph gate.
