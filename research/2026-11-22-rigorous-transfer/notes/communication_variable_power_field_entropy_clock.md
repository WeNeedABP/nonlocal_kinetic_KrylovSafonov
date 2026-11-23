# Variable powers for the actual disjoint field entropy

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **VPC35**.
Status: proved source/interpolation/variation identities and a conditional
clock corollary; independent audit requested. The required constrained
jump-current inequality is NOT proved here.

## 1. Exact ancestry and scope

Use FPC35, `communication_disjoint_power_field_colors_and_complete_current.md`,
exact `344dcc32223b4817dd9fc03417fe81426c4461f4`. Its actual conservative
DCC law, global caps, complete receiving product, and scalar source are
retained. In particular, with H>0 and one common base slice mu,

    0<=u_i=1-f_i/H<=1,       u_0 u_1=0,
    A u_i>=-C/H+(delta/H)J_(f_i),                    (V1)

and every source/receiver is the literal field value. The total base
mass M is constant. The caps have disjoint compact positive-support
closures at a fixed classical stage, uniformly in calendar time.

Fix 0<p<=1/4 and a real k>=1/p; integrality of k is unnecessary.
Since k>=4, the power u^k is at least twice continuously differentiable
when u is a nonnegative classical field. All chain/product identities
are first used on compact time intervals with finite k.
For a common Gaussian observation K write

    P=K mu,   a_i=K(u_i^k mu),
    R=P^(1-2p)a_0^p a_1^p,   E=int R.              (V2)

The root's proposed headroom mechanism and the challenge agent's exact
upper-receiver scalar completion are separate inputs under investigation.
No estimate for their remaining current is inferred below.

## 2. The scalar source has a stronger interpolation bound

Set d=1/(kp), so 0<d<=1. Conditional Jensen, exactly as in FPC, gives

    K(u_i^(k-1)mu)<=P^(1/k)a_i^(1-1/k).

Put theta_i=a_i/P in [0,1]. The unfavorable source contribution for
color i is at most

    (kp C/H) int P theta_i^(p-1/k)theta_(1-i)^p
      <=(kp C/H) int P(theta_0 theta_1)^(p-1/k)
      <=(kp C/H) M^d E^(1-d).                       (V3)

The first comparison uses theta_(1-i)<=1; the second is Holder, with
the exponent 1-d in [0,1]. Thus the complete scalar source debit is

                    S<=2kp C M^d E^(1-d)/H.        (V4)

At d=1 the right side is interpreted as 2C M/H. This includes zero
colors by approximation. V4 does not estimate any unretained receiving
or coefficient commutator: the actual full FPC current is still present.

For example, if an independently proved current inequality supplied

    E' >= -g(t)E-S,

then F=E^d would obey on positive E

    F' >= -d g(t)F-2C M^d/H.                       (V5)

The same conclusion follows by positive regularization if E vanishes.
The source exponent, and not only its total size, is therefore useful.

## 3. Simultaneously decreasing p and increasing k has a favorable sign

Fix a constant c>=1 and set k=c/p. For each output y let

    pi_y(dz)=K(y-z)mu(dz)/P(y),
    m_i(q)=int u_i^q dpi_y,       q=c/p,
    pi_(i,q)(dz)=u_i^q pi_y(dz)/m_i(q).

When m_i(q)>0, direct differentiation at FIXED mu, K, and u_i gives

    partial_p log R
       =sum_i[log m_i(q)-q m_i'(q)/m_i(q)]
       =-sum_i KL(pi_(i,q)||pi_y)<=0.              (V6)

The integrals are finite for the fixed-stage fields: u^q|log u| is
bounded on [0,1], with its value at zero defined by continuity. The
displayed identity also follows by monotone positive regularization
when a colored moment is zero.

Equivalently,

    R=P ||u_0||_(L^(c/p)(pi_y))^c
          ||u_1||_(L^(c/p)(pi_y))^c,               (V7)

and conditional L^q norms increase with q. Hence if p(t) is decreasing,
the EXTRA term due to varying the pair (p,k=c/p) is exactly

    -p'(t) int R sum_i KL(pi_(i,c/p)||pi_y)>=0.     (V8)

This is a variation of the full functional, not a claim that the
individual field derivative k' u^k log u is favorable. That individual
term is adverse and is included in the exact cancellation V6--8.
All physical, native material, receiving, and covariance derivatives
are kept in their original fixed-(p,k) current before V8 is added.

For k=c/p, the exponent d in V3--5 is the FIXED value 1/c. Thus the
source in the transformed functional E^(1/c) remains 2C M^(1/c)/H,
uniformly as p decreases and k increases.

## 4. Uniform fixed-stage fine face for a slowly vanishing power

Let d_*>0 be the fixed-stage distance between the two compact colored
support closures, uniformly in time. If lambda_max(Gamma) is small,
the nearest-support Gaussian decision rule and Holder yield

    E <= C_0^(2p) M
            exp[-c_0 p d_*^2/lambda_max(Gamma)].    (V9)

The constants C_0,c_0 depend only on the finite phase dimension; they
do not depend on p or k. Indeed the colored priors are dominated by
mu, their support separation is unchanged by positive powers, and
the Hellinger/Holder argument raises the same Gaussian classification
tail to the power 2p. Fixed polynomial tail factors can be absorbed
into c_0 after the covariance is sufficiently small.

Suppose lambda_max(Gamma(t,T))<=C_1(T-t)^b for some b>0, and choose

    p(t)=p_0/[1+log(T/(T-t))]^r,
    0<p_0<=1/4,       r>1,       k(t)=c/p(t).       (V10)

Then V9 tends to zero faster than every power of T-t at this fixed
classical stage. No modulus uniform in the native alpha limit is used.
Every differentiation is first on [0,T-epsilon], where p is bounded
away from zero and k is finite; V9 justifies the eventual endpoint.

## 5. Precise conditional clock payoff

Here is a sufficient statement, NOT a conclusion of FPC or this note.
Assume that the complete actual constrained FPC current plus Gaussian
copy, for all p<=p_0 and k=c/p, has the lower bound

    (E')_(fixed p,k) >= -Gamma p(t)E/(T-t)
                         -2c C M^(1/c) E^(1-1/c)/H,             (V11)

where Gamma is independent of p,k and the fixed classical stage.
The full source in V11 is already proved by V4. Its current/copy
portion is the unresolved premise.

By V8, the actual varying-power functional satisfies V11 as well.
With F=E^(1/c),

    F' >= -(Gamma/c) p(t)F/(T-t)-2C M^(1/c)/H.     (V12)

The relative clock is integrable because

    int_0^T p(t)/(T-t)dt=p_0/(r-1).               (V13)

Multiplying V12 by its positive integrating factor and using the
superpolynomial fine face gives the actual finite bound

    E(0)^(1/c)
      <=(2CT M^(1/c)/H)
                        exp[Gamma p_0/(c(r-1))].   (V14)

Thus no threshold of the form Gamma p<1 remains in THIS conditional
clock argument. A structural positive coarse overlap for the two
native anchors would contradict V14 as H tends to infinity.

The uniformity in V11 is essential. If its coefficient is
p Gamma_(c/p), this argument only integrates that actual coefficient.
For example Gamma_k growing like k^m permits V13 with a sufficiently
large r only when m<1. A fixed positive limiting clock, an unpaid
Fisher term, or an additive epsilon/(T-t) error is not made harmless
by V6. In particular, the unconstrained FPC scalar completion has
no required opposing-color Fisher reserve and does not prove V11.

VPC isolates an exact favorable time variation and a source payment;
the cap-constrained complete current remains the load-bearing
mathematical obligation.
