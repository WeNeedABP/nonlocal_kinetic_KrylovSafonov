# A localized rare patch has a cheap genuine reference history at the enhanced observer clock

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **RPH38**, version 1.
Status: written reference-history calibration; independent audit pending.
This is not the actual optimized QSL/WCM law and not a counterexample
to the unrestricted kinetic target.

## 1. Purpose and precise surviving gap

RSH38/RSE38 exclude persistent wide-tangential slab screens at
several native parameter scales. Their slab geometry matters.
This note constructs a genuine compact classical two-color history,
on a fixed positive normalized-age interval, whose rare high-color
region is a localized phase-space patch.

For the enhanced observer eta=pk the history has both initial
own-fidelity defect and actual full native energy o(1/k), at every
stable order sigma<2. It obeys a global source inequality with
zero scalar forcing under one constant even reference row.
This is a full time interval and a genuine jump law, not a legal
time jet at one instant.

The calculation does NOT prove that the evolved continuous prior
has ZBS's enhanced-current failure, nor that the constant reference
row is the new objective's selected raw optimizer. It also does
not embed this interval into the entire fixed macroscopic native
stage with its original birth and cap-chain data. Those are the
exact remaining interfaces.

## 2. Normalized kinetic law

Use RSH38's endpoint coordinates and interval u in [-theta,0]:

    l(u)=(1-(m+2)u/2, sqrt(m(m+2))u/2),
    m=2/sigma, beta=sigma/2,
    epsilon=C_(sigma,A) k^(-beta).

Let the reference row q_0>0 be constant and strictly inside its
allowed fixed box. The process has independent symmetric jumps
with characteristic Lévy measure at the endpoint

    epsilon n(dz)
      =epsilon q_0 int_(-theta)^0 du
                     int nu_sigma(dh) delta_(h l(u))(dz).       (1)

All physical marks are retained.

The map (u,h)->z=h l(u) has Jacobian
sqrt(m(m+2))|h|/2. If B=sqrt(m(m+2))/2 and A_1=(m+2)/2, then

    h(z)=z_1+(A_1/B)z_2, u(z)=z_2/[B h(z)].

Therefore n has the explicit two-dimensional density

    n(z)=q_0 c_sigma/B |h(z)|^(-2-sigma)
          1_{u(z) in[-theta,0]}.                    (2)

It is supported on the closed double cone
C={h l(u):u in[-theta,0], h in R}, away from its harmless boundary.
On that cone |h(z)| is comparable to |z|. Symmetry gives zero drift.

The vectors from the common centers (0,0),(-1,0),(1,0) to the rare
center z_r=(0,2) stay a fixed positive distance from C.
Indeed on the past-time cone the nonzero coordinates have opposite
sign and |z_2|<|z_1|, whereas each indicated displacement has
|z_2|>|z_1|. A sufficiently small fixed neighborhood of these
three target vectors is likewise separated from C.

## 3. A full-law off-cone hitting upper bound

Let X_epsilon have the endpoint law (1). If a compact target set
K stays a positive distance from C and from zero, then for any
fixed integer N and every sufficiently small ball B_rho(z) with
z in K,

    P(X_epsilon in B_rho(z))
              <=C_N epsilon^2 rho^2+C_N epsilon^N.  (3)

Here is a direct proof, retaining all small jumps.

Choose a small fixed Euclidean cutoff a>0 and split the Lévy
process into independent jumps larger than a and the compensated
small-jump process M. The large-jump law is compound Poisson.
Its jump density is bounded because n is bounded on |z|>a.
The sum of the components with at least two large jumps therefore
has a density bounded by C_a epsilon^2: convolution of a bounded
probability density cannot increase its L-infinity norm, and the
Poisson probability of two or more jumps is O(epsilon^2).
Convolution with the small-jump law preserves that bound.
This part gives C_a epsilon^2 rho^2.

With zero or one large jump, membership in B_rho(z) requires
|M|>=d_0 for a fixed d_0>0, because the one large jump lies in C.
For any unit vector e,

    E exp(t e.M)
      =exp{epsilon int_(|z|<=a)
                         [cosh(t e.z)-1]n(z)dz}
      <=exp[C epsilon t^2 a^(2-sigma)exp(t a)].

Take t=log(1/epsilon)/(2a).
The last exponent stays bounded as epsilon tends to zero.
A coordinate union bound then gives
P(|M|>=d_0)<=C epsilon^[d_0/(2sqrt(2)a)].
Choosing the fixed a small enough proves the arbitrary power
epsilon^N in (3). Independence of the compound Poisson part and
M is legitimate here because q_0 is constant; no analogous
claim is made for the actual selected source-dependent row.

The elementary full-law displacement bound

    P(|X_epsilon|>=r)<=C epsilon r^(-sigma)            (4)

when the right side is small follows by excluding jumps above
r/2 and applying the small-jump second-moment bound below that
cutoff. It also holds as a bound with min(1, C epsilon r^(-sigma)).
Both (3) and (4) hold uniformly for the shorter subinterval laws.

## 4. Compact terminal data and a classical source-feasible profile

Let phi_rho be a smooth bump, equal to one on B_rho(z_r), supported
in B_(2rho)(z_r), and valued in [0,1]. Add a distant spectator bump
phi_s, equal to one on a large ball of radius R_s and supported
in the concentric ball of radius 2R_s. Let z_s be its center.
Take an outer compact cutoff zeta equal to one on the supports
of both bumps and on fixed neighborhoods of the three common
centers. Its transition can be arbitrarily far away.

Make the two positive bumps disjoint and define

    F=-zeta+2phi_rho+2phi_s.

Then F is smooth, compactly supported, and lies in [-1,1].
It equals +1 in the rare and spectator cores and -1 near the
common centers.

Let

    U(u,z)=E[F(z+X_(u,0))],

where X_(u,0) is the same reference kinetic increment from u to
zero. This is a bounded classical solution of the BACKWARD
reference equation

    partial_u U+epsilon q_0 L_u U=0, U(0,.)=F.        (5)

Fix delta in (0,1), for example delta=1/4, and a fixed integer
alpha>=4. Define

    v_0=[(U-delta)_+/(1-delta)]^alpha,
    v_1=[(-U-delta)_+/(1-delta)]^alpha.               (6)

The two fields lie in [0,1], have disjoint supports, and have the
classical physical regularity needed for sigma<2.
Their active supports are compact uniformly on this closed interval:
F is compact, the reference increment laws are uniformly tight,
and U(u,z) tends uniformly to zero as |z| tends to infinity.

Convexity and (5) give the exact global source inequalities

    A_(q_0) v_i>=0, i=0,1.                           (7)

All receiving tails are included in this chain rule. Thus the
scalar source forcing is zero in this reference calibration.

This proves the weaker original one-sided source feasibility.
It does not assert the full cap-chain birth inequality of an
unexamined native stage or identify q_0 with the new raw optimizer.

## 5. Initial cohorts and exact fidelity estimate

Use the four-atom binary source locations at u=-theta, with relative
rare weight w=1/k and fixed common proportions as in ZBS38.
Scale the bad block by 1/[2(1-w)] and add the far color0 spectator
mass so the two labeled cohorts each have mass exactly one half.
Let these labels evolve under the actual reference law q_0.

For the rare initial point, (4) gives

    1-U(-theta,z_r)<=C epsilon rho^(-sigma).

For a common initial point z_j, the decomposition of F and (3)
give

    1+U(-theta,z_j)
       <=C_N[epsilon^2 rho^2+epsilon^N]
          +outer/spectator tail errors.             (8)

The spectator own loss is at most C epsilon R_s^(-sigma).
Choose its distance much larger than its radius, and then choose
the outer cutoff much farther still, so every common-to-spectator
and outer-cutoff error is as small as a prescribed power of k.
This uses (4), with the true tails retained.

For s in [-1,1], the defining power cutoff satisfies
1-[(s-delta)_+/(1-delta)]^alpha<=C(1-s).
Consequently the total initial own-fidelity defect obeys

    D_in<=C_N[w epsilon rho^(-sigma)
                     +epsilon^2 rho^2+epsilon^N]
                                  +arbitrarily small tails.    (9)

The constant is independent of p,k,rho after the fixed exponent
choices and cutoff shape are declared.

Equation (7) and Dynkin's formula show that the same reference
cohorts retain this fidelity budget throughout the actual interval.
Moreover, since v_0v_1=0 and v_0^2+v_1^2<=1,

    A_(q_0)(v_0^2+v_1^2)
                         >=Gamma_(q_0)(v_0)+Gamma_(q_0)(v_1).

Integrating the actual law therefore yields the full native energy
bound

    int du int[Gamma_(q_0)(v_0)+Gamma_(q_0)(v_1)]dmu_u
                                                    <=2D_in.   (10)

The jump activity epsilon is included in Gamma here. There is no
omitted observer copy and no claim that the reference current pays
one; (10) concerns the actual native energy alone.

## 6. Parameters with o(1/k) native cost at every order

Set

    rho=k^(-gamma),
    max(0,(1-sigma)/2)<gamma<1/2.

Using epsilon=C k^(-beta), the two leading exponents in (9) are

    w epsilon rho^(-sigma)=C k^[-1-beta+gamma sigma],
    epsilon^2 rho^2=C k^[-sigma-2gamma].              (11)

Both are o(1/k). The choice gamma<1/2 also makes
epsilon rho^(-sigma) tend to zero, so the rare own value tends
to one. Choose N sufficiently large and the true cutoff scales
after k to make the other errors negligible.

An optimal equal-exponent choice is

    gamma_*=(2-sigma)/[2(sigma+2)],
    e_*=(sigma^2+sigma+2)/(sigma+2)
                         =1+sigma^2/(sigma+2)>1.

It gives D_in=O(k^(-e_*)) up to the arbitrarily smaller tail terms.
Therefore one may choose

    H=k^h, 1<h<e_*,

and obtain D_in=O(1/H), zero scalar forcing, and
k times the full native energy tending to zero.

These history costs are compatible with a QPW-type arithmetic
choice after choosing p and k=p^(-a) appropriately; this statement
alone does not establish any current comparison. A fixed positive
normalized-age interval is used throughout. The small activity
epsilon_k is exactly the enhanced observer's kinetic scaling,
rather than an independently shortened interval.

## 7. What this calibration rules out and what it does not

The fidelity obstruction for a long rare slab cannot be extended
to arbitrary localized patches using the same one-jump geometry.
The common-to-rare displacement is outside the one-jump kinetic
cone, and the target area supplies the extra rho^2 in (3).
Both rare escape and common arrival costs can then be smaller
than the rare mass 1/k.

For the natural observer eta=p the normalized activity is a fixed
structural constant. This small-activity calibration no longer
gives o(1/k); RSE38's fixed rare-escape event remains available.

The following obligations are OPEN:

1. Relate the continuous evolved reference prior, its optimized
   source values, and the entire receiving current to the ZBS
   static asymptotics uniformly as p,k vary.
2. Replace the constant reference row by the actual source-feasible
   raw optimizer, keeping the same fields and every native
   curvature/birth requirement.
3. Embed the reference interval in the original full native
   macroscopic stage and its prescribed order of limits.

A short reference history with compact classical fields is genuine
mathematical evidence, but none of these three missing bridges is
supplied by it. The unrestricted kinetic target remains open.

