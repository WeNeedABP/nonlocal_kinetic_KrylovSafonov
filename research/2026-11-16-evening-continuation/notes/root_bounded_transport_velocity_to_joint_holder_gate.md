# Bounded kinetic transport alone supplies the missing joint modulus

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **BTG26**, version 1.
Status: complete auxiliary proof; separate audit requested.

This strengthens the extra-premise restriction in FHT26: no independent
spatial gradient bound is needed. It is an elementary transport-rectangle
argument combined with a primary elliptic Holder estimate. The exact
target supplies no uniform bound on its transport derivative, so this
does not resolve the target or assert a new unrestricted regime.

## 1. The elementary interpolation lemma

Write T=partial_t+v dot grad_x. Let F be bounded and classical on
`(1/4,1) times B_(3/4) times B_(3/4)`, with

    |F|<=M,                 |T F|<=K,

and suppose, uniformly in t,x, that

    |F(t,x,v)-F(t,x,v')|<=V |v-v'|^a,     0<a<1.       (BTG1)

The velocity comparison is for v,v' in B_(3/4). Then, on
`(1/2,1) times B_(1/2) times B_(1/2)`,

    ||F||_(C^b)<=C_a(M+K+V),       b=a/(1+a).           (BTG2)

The constant also depends on the fixed interior margins and dimension.
Neither grad_x F nor partial_t F is separately bounded in the premise.
All paths below stay at or before the starting time, so there is no
uncontrolled distance to the open upper time endpoint.

### Spatial increments

First allow x,x+z in B_(5/8), v in B_(5/8), and t in (1/2,1).
For small z set

    s=|z|^b,       w=z/s,       |w|=|z|^(1/(1+a)).

Choose a fixed threshold z_a>0 so that s<=1/8 and |w|<=1/8
whenever |z|<=z_a. The exact identity is

    F(t,x+z,v)-F(t,x,v)
      =[F(t,x+z,v)-F(t,x+z,v+w)]
       +[F(t,x+z,v+w)-F(t-s,x-sv,v+w)]
       +[F(t-s,x-sv,v+w)-F(t-s,x-sv,v)]
       +[F(t-s,x-sv,v)-F(t,x,v)].                       (BTG3)

It uses `x+z-s(v+w)=x-sv`. The two velocity increments cost
at most 2V|w|^a. The two characteristic segments cost at most
2Ks by the fundamental theorem of calculus along T. Their times
belong to (3/8,1). Their spatial endpoints have norm at most
5/8+(1/8)(5/8)<3/4, and the whole segments stay in the convex
spatial ball; their velocities have norm at most 3/4. Hence every
use of BTG1 and of the transport bound is inside its stated domain.

Both costs have the same power:

    |F(t,x+z,v)-F(t,x,v)|
                      <=2(V+K)|z|^b.                  (BTG4)

For |z|>z_a, the bound 2M pays the same Holder seminorm with
a constant depending on a. Thus BTG4, with C_a(M+V+K), holds
on the enlarged spatial ball B_(5/8).

### Time and full Euclidean increments

Let t>s both belong to (1/2,1), x,v in B_(1/2), and t-s<=1/8.
The backward characteristic ending at (t,x,v) begins at
`(s,x-(t-s)v,v)`. Its increment costs K(t-s). The spatial
comparison at time s costs C_a(M+V+K)|(t-s)v|^b by the just
proved B_(5/8) estimate. Therefore the time increment is at most
C_a(M+V+K)|t-s|^b. Larger time increments use 2M.

Velocity increments already have the stronger exponent a>b.
A three-coordinate telescoping, keeping each intermediate point
in the inner cylinder, proves BTG2 in the ordinary Euclidean metric.

## 2. Consequence for the original exact target class

Let f satisfy the exact target equation with one fixed tuple, and
assume the EXTRA estimate

    ||T f||_(L-infinity((1/4,1) x B_(3/4) x B_1))<=K.   (BTG5)

For every fixed t,x in this region, its full velocity equation is

    L_(q(t,x,...)) f(t,x,.)=T f(t,x,.)-h(t,x,.).

The right side is bounded by K+H, H=||h||_infinity. Original
increment evenness and the fixed two stable bounds place this
classical equality between the two full nonlocal extremal
inequalities. The global velocity bound M=||f||_(L-infinity(D))
is available exactly as required in the target; no velocity tail
is cut away.

Caffarelli--Silvestre's published Theorem 12.1 therefore supplies
some a in (0,1), depending only on d,s,lambda,Lambda, such that

    sup_(t,x) [f(t,x,.)]_(C^a(B_(3/4)))
                                   <=C(M+H+K).          (BTG6)

The estimate on B_(3/4) follows from the unit-ball theorem by a
fixed interior covering/rescaling. Decrease a if necessary; the
same fixed a works for all t,x and all original rows. The theorem
requires neither base continuity nor a kernel derivative bound.

Apply Section 1. With b=a/(1+a),

    BOX:
    ||f||_(C^b((1/2,1) x B_(1/2) x B_(1/2)))
                              <=C(M+H+K).               (BTG7)

This is a quantitative bounded-transport proper-class estimate.
It cannot be turned into the requested M+H bound by deleting K.

## 3. The same restriction for natural ground fields

Let P solve `(T+L_q^g)P=F` on the corresponding cylinder, with
one fixed positive Student ground `g(v)=c<v>^(-d-sigma)`, bounded
P, bounded F, and bounded T P. Put W=gP. The exact identity is

    L_q W=g L_q^g P+P L_q g.                            (BTG8)

For the ORIGINAL even row, complete paired small marks and the
full large receiving convolution give `|L_q g|<=C g` uniformly.
Thus W has a uniformly bounded original velocity forcing.
The primary elliptic theorem gives a uniform local velocity
Holder bound on W, and division by the fixed smooth positive
ground gives one on P. Section 1 then gives a joint Euclidean
Holder bound without any extra grad_x P premise.

Backward versus forward convention only changes the sign of
the bounded right side in this argument. The extremal theorem
uses both inequalities and the bound on its absolute magnitude.

## 4. Implication for the current laminate program

NSL and NSM have a fixed smooth baseline plus theta(t,x)h_N(v).
The velocity perturbation has uniformly bounded amplitude and
fixed compact support. Their transport derivative is

    T P_N=T U_0+(theta_t+v dot grad_x theta)h_N.

It is uniformly bounded for the fixed template and cutoff. Hence
their joint Holder restriction follows from Section 3 even if
one elects not to use their separate spatial derivative bound.
FHT's direct geometric-sum proof is stronger for the explicit
family because it identifies its exact positive critical exponent.

At one fixed ellipticity tuple, any normalized proposed family
with all-positive-exponent failure must therefore have unbounded
transport derivative on the larger comparison cylinder. Making
only a spatial gradient large while keeping T bounded cannot
supply the missing kinetic mechanism. The original target gives
no independent K bound, so this is a necessary condition on a
counterexample program, not a proof of the target.

## 5. Sources and prior scope

The primary source was reopened by root, including Section 3's
extremal class and the complete statement of Theorem 12.1 with
its adjacent oscillation proof:

Luis Caffarelli and Luis Silvestre, *Regularity Theory for Fully
Nonlinear Integro-Differential Equations*, CPAM 62 (2009), 597--638,
printed page 631 (PDF page 35),
https://www.math.uchicago.edu/~luis/preprints/Regularity%20theory%20for%20nonlocal.pdf.

The theorem uses the two opposite extremal inequalities with a
bounded right side and global boundedness. Its factor 2-sigma
is absorbed into the fixed ellipticity constants. The later
C^(1+alpha) theorem's extra kernel hypotheses are not used.

The inherited complete note
`../../legacy-root/notes/2026-10-25/velocity_modulus_interpolation_20261025.md`,
blob `5ac0e9e16884740a83678312b98953d597b4e08d`, was fetched,
byte-verified, and read. It already contains the same transport
rectangle and proves a velocity-to-joint implication for actual
target solutions using stochastic characteristic comparison.
Its exponent is beta/(1+sigma), with a velocity regularity
premise but NO bounded-transport premise. BTG does not claim
discovery of that geometry or replace its stronger PDE setting.
Here the additional T bound makes the characteristic increments
direct and yields the elementary exponent a/(1+a).

FHT26 v1,
`challenge_fixed_template_holder_threshold_and_transport_gate.md`,
`59f372111cdefc55f49fb4f71256df63fdf7123c`, motivated the exact
scope strengthening. No claim of novelty relative to general
kinetic interpolation theory is made.
