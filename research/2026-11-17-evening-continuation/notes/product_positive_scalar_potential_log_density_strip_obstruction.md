# A positive scalar-potential obstruction on a long log-density strip

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **PSO28**, version 1.
Status: exact LOCAL ALL-GRADIENT obstruction to a specified positive
fixed-label auxiliary-potential ansatz. It also excludes an all-pairs
pointwise inequality having this quadratic limit. It is not an
obstruction to a spatially integrated, explicitly observation-dependent,
signed, or native-history argument, and is not a target counterexample.

The useful distinction is that a positive coefficient potential with
zero pure-color faces cannot pay the whole density-score term by one
ordinary common-heat derivative on arbitrarily long density ranges.
This is stronger than observing a missing term in an absolute estimate,
but its all-gradient scope is essential.

## 1. Exact current and the ansatz being tested

Fix constants A0,A1>0 with Delta=A1-A0!=0 and
0<=theta<min(A0,A1). Let P0,P1 be positive smooth scalar densities,
P=P0+P1, u=P1/P, and use one spatial derivative direction. Write

    g=(log P)',     v=u',     U=u(1-u),
    A_tilde=u A0+(1-u)A1,
    c(u)=(A_tilde-theta)/U.

For Shannon binary entropy R=P h(u), h=-u logu-(1-u)log(1-u),
the exact copy-minus-physical quadratic density is

    J/P=-Delta g v-c(u)v^2.                         (PSO1)

Here the physical fluxes are A_i P_i and the copy has rate theta.
This follows directly by two integrations by parts; it is BPF17
with constant color-conditional coefficients.

Suppose a candidate auxiliary potential on this fixed-label fiber is

    Q(P0,P1)=P phi(s,u),       s=log P,

with phi C2 on the open strip, continuous to the pure-color sides, and

    phi(s,u)>=0,    phi(s,0)=phi(s,1)=0.             (PSO2)

The candidate may depend on the strip width and on the fixed
coefficients. It need not be homogeneous.

For unit common heat applied to both colors, the negative auxiliary
derivative has quadratic density

    (-partial_tau Q)/P
       =(phi_s+phi_ss)g^2+2phi_su g v+phi_uu v^2.  (PSO3)

The proposed POINTWISE payment is J<=-partial_tau Q for every g,v
and every allowed (s,u). A positive scalar multiplier on the
potential derivative is absorbed into Q. A further favorable
color-square reserve only strengthens the required inequality.

Equations PSO1--3 make this equivalent to positive semidefiniteness of

    [ a                 phi_su+Delta/2 ]
    [ phi_su+Delta/2     b               ],

    a=phi_s+phi_ss,     b=phi_uu+c(u).              (PSO4)

## 2. The pure-color and angular conditions bound the potential

The diagonal condition b>=0 implies phi_uu>=-c(u). Let

    F(u)=-(A1-theta)u logu
                         -(A0-theta)(1-u)log(1-u).

Then F(0)=F(1)=0 and -F''=c. The function phi-F is convex in u
with zero endpoint values, so it is nonpositive. Consequently

    0<=phi(s,u)<=F(u)<=B                           (PSO5)

for one structural B, independently of the strip width or the
chosen candidate. Thus allowing a large nominal prefactor on Q
does not evade the angular condition.

On any fixed closed interior interval, for example
U0=[1/4,3/4], phi_u is also bounded structurally. To verify this,
use phi_uu>=-C on the slightly larger interval [1/8,7/8] and the
two one-sided Taylor inequalities over a fixed distance 1/8,
together with 0<=phi<=B.

## 3. The radial condition has only a bounded total budget

Assume phi is defined on -Z<s<Z with Z>2. The condition a>=0 says

    (exp(s) phi_s)' >=0.

For -Z+1<=s<=Z-1 this and PSO5 give a structural bound on phi_s.
Indeed

    phi(s+1)-phi(s) >= (1-exp(-1))phi_s(s),

and

    phi(s)-phi(s-1) <= (exp(1)-1)phi_s(s).

These inequalities hold with their displayed signs whether phi_s
is positive or negative. Boundedness of phi yields upper and lower
bounds for phi_s.

Put I=[-Z+1,Z-1], L=|I|=2Z-2. Integration in s therefore gives

    int_(I x U0) a dsdu
      =int_U0 [phi_s+phi]_(left)^(right) du <=C_A.  (PSO6)

Meanwhile the bounds for phi_u and the explicit c give

    int_(I x U0) b dsdu <=C_B L.                   (PSO7)

All constants are independent of Z and of the potential.

## 4. The mixed term requires a linearly growing budget

The mixed derivative integrates exactly:

    int_(I x U0) phi_su dsdu
      =phi(right,3/4)-phi(right,1/4)
        -phi(left,3/4)+phi(left,1/4).

Its absolute value is at most 2B. Hence

    |int_(I x U0)(phi_su+Delta/2)|
                 >= |Delta| L |U0|/2-2B.           (PSO8)

But PSO4 implies |phi_su+Delta/2|<=sqrt(a b).
Cauchy--Schwarz, PSO6 and PSO7 give

    |int_(I x U0)(phi_su+Delta/2)|
                           <=sqrt(C_A C_B L).      (PSO9)

The lower bound is linear in L and the upper bound is of order
sqrt(L). They are incompatible for sufficiently large Z.

Therefore there is a finite structural maximum log-density strip
width on which such a positive zero-axis potential can satisfy the
all-gradient inequality. In particular no one candidate works for
all P>0, and no width-dependent family works on strips with Z
tending to infinity.

## 5. The same obstruction survives CSP's delta Z -> 0 regime

This section uses the exact CSP Hessian, not a formal exchange of
limits with arbitrary gradients.

Let r=1+delta, 0<delta<=1/2, and define

    k_delta(u)=u^r+(1-u)^r-2^(-delta).

CSP's linear monotone repair does not change its Hessian. Its
nonlinear part is -P^r k_delta(u)/delta. For constant A_i and
copy theta, write the exact quadratic current as

    J_delta/P=j00 g^2+2j01 g v+j11 v^2.

Let A_bar=(1-u)A0+u A1. Direct bilinear Hessian calculation gives

    j00=-P^delta [r k_delta(A_bar-theta)
                                  +k_delta' U Delta],

    2j01=-P^delta [r k_delta Delta
                 +k_delta'(A0+A1-2theta)
                 +(k_delta''/delta)U Delta],

    j11=-P^delta [k_delta' Delta
                      +(k_delta''/delta)(A_tilde-theta)].        (PSO10)

On -Z<=s<=Z with delta Z<=1, these formulas imply

    |j00|<=C delta,
    -j11<=C/[u(1-u)],                                             (PSO11)

uniformly on 0<u<1. Indeed k_delta<=delta log2 and
U|k_delta'|<=C delta; the remaining bound uses
u^(delta-1)<=1/u and its reflected counterpart.

On the fixed interior interval U0, if delta Z tends to zero,

    j01 -> -Delta/2 uniformly.                                   (PSO12)

Suppose now a family Q_delta=P phi_delta(s,u) satisfies the same
nonnegativity and zero-axis conditions, and the pointwise payment
of this exact CSP current. The necessary matrix has entries

    a=phi_s+phi_ss-j00,
    b=phi_uu-j11,
    c=phi_su-j01.                                                (PSO13)

The angular condition and PSO11 again bound phi between zero and
a fixed multiple of Shannon h. They bound phi_u on U0 as before.

The radial condition gives phi_s+phi_ss>=-C delta. Apply the
previous radial argument to

    chi(s,u)=phi(s,u)+C delta(s+Z).

It is nonnegative, bounded by B+2C delta Z, and has
chi_s+chi_ss>=0. Thus phi_s is uniformly bounded on the interior
strip, and

    int a <=C+C delta L,       int b<=C L.                        (PSO14)

The mixed integral is, by PSO12,

    |int c|>=|Delta| L |U0|/4-2B                                (PSO15)

for all sufficiently small delta Z. The positive-semidefinite
condition again bounds it by
sqrt[(C+C delta L) C L]. Since delta L tends to zero, this is
O(sqrt L), contradicting PSO15 as Z tends to infinity.

Thus the exact CSP regularization and its fixed-floor monotone
shift do not restore this particular positive pointwise potential
ansatz in the regime used by MOM/RQP.

## 6. What this excludes and what it does not

The result applies to a general potential depending on the two
densities and any fixed coefficient labels: restricting those
labels to constant A0,A1 along the common heat flow gives the
scalar function phi above. Extra fixed parameters may be included
without changing the proof. Nonnegative potentials whose proposed
fine-face bound forces them to vanish on both pure-color axes
are in this class.

An all-pairs pointwise finite-jump inequality with this local
quadratic limit also cannot hold. Its expansion at a small
increment would imply PSO4 or PSO13. This does not say that a
complete full-stable SPATIALLY INTEGRATED inequality must reduce
to this pointwise condition. Full receiving tails, Gaussian
structure, boundary terms, or explicit observation dependence
can change that problem.

In particular the following are not excluded:

- a genuinely signed auxiliary potential with a separately paid
  negative part;
- an explicitly covariance-dependent potential with its full
  extra derivative;
- a spatially integrated cancellation that does not hold for
  arbitrary local gradients;
- a new native-history restriction on the allowable jets.

The original coefficient row can be common in phase while its
two conditional labels are different: two latent colors may
occupy distinct spatial slices. The theorem here nevertheless
remains an algebraic all-gradient test, not a construction of a
native future solution or a counterexample to Holder regularity.

A zero-order clock term cannot repair an inequality required for
ALL gradient magnitudes at a fixed state: scaling g,v makes the
quadratic form decisive. This observation does not remove actual
Gaussian jet restrictions in a proposed integrated estimate.

## 7. Provenance and next action

The exact Shannon current is BPF16--17, source blob
36bbd00ea2d52419a69c013eb4575ab9efbee323.
CSP28 v2, blob 63c7990674ab58bf8a66cecf64aeb09c3c618a56,
supplies the corrected power Hessian used in PSO10.

The strip integration argument and its exact CSP extension are
derived here. The remaining finite-factor research should retain
a spatial cancellation, observation derivative, genuinely signed
potential, or native restriction that lies outside this theorem,
rather than repeat the prohibited pointwise completion.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
