# Actual ball-source fidelity forces source-spatial segregation

Date: 2026-11-03. Author: `/root/entropy_gate`.
The fixed-ball common-receiver test was suggested by `/root`.
Status: auxiliary necessary condition; independent audit requested.
No spatial density, positive source overlap, or target resolution is
claimed. The source coordinate below is the PAIR `(time,position)`.

## BSS1. Two actual sources and their common receiver measure

Work in the scalar full stable-row setting of BVT/GSL/GSC. For each
immutable label i=0,1 let beta_i be its actual distinguished-source
PREmeasure on `(t,x,u)`, of mass one. The two sources use the SAME
ball mark law and the SAME selected deterministic slab:

    Gamma_B(dw)=1_(|w|<B)dw/(2B),
    beta_i^post(dt,dx,dv)=int beta_i(dt,dx,du)Gamma_B(v-u)dv.
                                                               (BSS1)

This is the real original source mark and real original postfuture;
the GSL likelihood is independent of that mark. Let U be the original
continuous profile, and assume the two paid receiving errors are

    epsilon_i=int |U(t,x,v)-i| d beta_i^post < infinity.          (BSS2)

For 0<R<B, define the finite source-spatial measures

    sigma_i^R=projection_(t,x)[1_(|u|<=R) beta_i],
    sigma_i=projection_(t,x) beta_i.

For every |u|<=R and |v|<B-R, one has |v-u|<B. Therefore the
following is an inequality of ACTUAL receiving measures:

    beta_i^post >= (1/(2B)) sigma_i^R(dt,dx)
                                      1_(|v|<B-R)dv.            (BSS3)

No Lebesgue density in `(t,x)` occurs in this statement.

## BSS2. Exact overlap bound and source classifier

For two finite positive measures define their overlap
tau=sigma_0^R wedge sigma_1^R by taking the minimum of their
Radon--Nikodym densities with respect to sigma_0^R+sigma_1^R.
The common measure

    m(dt,dx,dv)=(1/(2B)) tau(dt,dx)1_(|v|<B-R)dv

is dominated by BOTH postsource laws. Since
`|U|+|U-1|>=1` at every receiver point, BSS2--3 imply

    (sigma_0^R wedge sigma_1^R)(all)
          <= [B/(B-R)](epsilon_0+epsilon_1).                    (BSS4)

If squared errors e_i=int |U-i|^2 d beta_i^post are what has been
paid, the equally exact version is

    (sigma_0^R wedge sigma_1^R)(all)
          <= [2B/(B-R)](e_0+e_1),                              (BSS5)

because `|U|^2+|U-1|^2>=1/2`. Neither statement replaces an L2
budget by an unproved linear L1 budget.

Let t_i(R)=beta_i{|u|>R}. Applying the elementary density inequality
`min(a,b)<=min(a',b')+(a-a')+(b-b')` when 0<=a'<=a and 0<=b'<=b
to a common dominating source-spatial measure gives

    (sigma_0 wedge sigma_1)(all)
       <= [B/(B-R)](epsilon_0+epsilon_1)+t_0(R)+t_1(R).          (BSS6)

In particular this is a necessary segregation condition. Since
sigma_0 and sigma_1 each have mass one, there is a measurable set
A in source `(t,x)` space such that

    sigma_0(A^c)+sigma_1(A)=(sigma_0 wedge sigma_1)(all).         (BSS7)

One may take A where the sigma_0 density is at least the sigma_1
density with respect to sigma_0+sigma_1. Thus BSS6 quantifies the
error of reading the immutable label from actual SOURCE time and
position. The set A may depend on the channel, slab, and profile.
It is not an ordinary-time velocity graph or a fixed-time density.

## BSS3. Uniform PREsource tails, with the rare-channel factor retained

Here are explicit sufficient hypotheses for a quantitative family
version. Fix a macroscopic original interval [a,b] of length T>0,
ell>0, and a genuine original upper-row family. Assume |V_a|<=R_0
under each label and retain the original conditional weak-stable
maximal estimate. For R>=max(1,2R_0), it gives

    sup_(a<=r<=b) P_i(|V_(r-)|>R)<=C_T R^(-sigma).               (BSS8)

An original uniform weak-sigma velocity tail at a can replace its
bounded support, with the corresponding constant. No spatial
moment or spatial density is required.

For B>=1 choose the ACTUAL ball channel

    j_B(w)=[lambda_*/(2B^(1+sigma))]1_(0<|w|<B),
    lambda_B=int j_B= lambda_* B^(-sigma),                       (BSS9)

where lambda_*>0 is a fixed lower-floor constant small enough that
j_B lies below half the original stable lower bound. All omitted
marks remain in the original law; K-j_B keeps a uniform lower and
upper row. This choice is within the full-tail problem. A bounded-
jump auxiliary law permits it only while B is inside its retained
jump radius, so the growing-B corollary below is not claimed there.

Let tau be the first B-channel event after a, and choose any GSL
slab (s,t] of length ell h. Its normalizing factor is

    z=integral_s^t e^((r-s)/h) lambda_B e^(-lambda_B(r-a))dr.

The exact predictable compensation of the first event gives

    beta_i{|u|>R}
      = (lambda_B/z) integral_s^t e^((r-s)/h)
          E_i[1_(no B-event in (a,r))1_(|V_(r-)|>R)]dr
      <= e^(lambda_B T) sup_(a<=r<=b) P_i(|V_(r-)|>R)
      <= C_T R^(-sigma).                                      (BSS10)

The constant is uniform in B>=1, h, and the chosen slab: lambda_B
occurs in BOTH numerator and z, and lambda_B<=lambda_*. This is
an estimate BEFORE the distinguished forced jump. Its proof never
inserts the size-B postvelocity into the tail. Equivalently one
can use the original survival-biased left law and the uniformly
bounded residual row, but BSS10 displays the cancellation directly.

## BSS4. Quantified source segregation with a varying ball

Suppose the original martingale has endpoint L1 errors delta_0,
delta_1 as in GSL1. For source-free U set Delta=delta_0+delta_1.
If M_t=U(t,Z_t)-integral_a^t f is the martingale, instead set

    Delta=delta_0+delta_1+2T||f||_infinity.                       (BSS11)

This explicitly includes the original profile restoration cost.
For every h with floor(T/(ell h))ell h>=T/2, GSL selects a COMMON
slab for the two labels and yields

    epsilon_0+epsilon_1
       <= e^ell(delta_0+delta_1)/(1-e^(-lambda_B T/2))
                                      +2T||f||_infinity
       <= C_T,ell B^sigma Delta.                               (BSS12)

The last inequality follows from
`1-e^(-z)>=z e^(-z)` and lambda_B=lambda_*B^(-sigma).
It is essential: a channel moved to large marks is rare, and its
receiving-fidelity constant is not uniform in B.

Take B=2R with R>=max(1,2R_0). Equations BSS6, BSS10, and BSS12
give for the selected actual source laws

    (sigma_0 wedge sigma_1)(all)
                       <= C[Delta R^sigma+R^(-sigma)].         (BSS13)

For 0<Delta sufficiently small choose R^sigma=Delta^(-1/2),
enlarging R by the fixed lower cutoff if needed. Then

    (sigma_0 wedge sigma_1)(all)<=C sqrt(Delta).                 (BSS14)

The channel, its rate, selected slab, actual source laws, and source
classifier all depend on Delta in this last statement. The estimate
holds for arbitrarily small admissible h, but does not give a fixed-
positive-h tight postvelocity family: the forced source size grows.
Only its PREvelocity tail was used. In a sharp family with the
displayed original Delta=O(alpha), BSS14 is O(sqrt(alpha)).

For a prescribed fixed B, retain BSS6 and BSS12 instead. The error
from |u|>R cannot be deleted while keeping both R<B and B fixed.
One obtains arbitrarily small fixed tail floors by first choosing a
large fixed B and then sending the original fidelity to zero.

## BSS5. Exact logical role and the remaining sign test

The theorem supplies an UPPER bound for overlap. If an independent
actual-row communication argument gave

    (sigma_0^R wedge sigma_1^R)(all)>=c_*>0

for a fixed B>R and fixed structural c_*, BSS4 would contradict a
vanishing original-profile receiving error. No such lower bound is
proved here. Finite pressure, a positive vertical connector, a normal
whole current, or bounded total current mass does not by itself
supply one. The source measures may be mutually singular in position
while sharing the same first-event time distribution.

In particular this does not infer fixed-time position absolute
continuity from free ballistic propagation. Nor does it replace the
original source future by a Markov semigroup chosen at a fabricated
receiver. It is an exact necessary condition on the actual source
laws, which makes that remaining communication obligation explicit.

Provenance: BVT1 and BVT6 provide the legal ball channel and actual
receiving measure. GSL1--3 supplies the common slab, its exact source
normalization, and original L1 postvalue budget. GSC preserves the
actual selected chronology. The common-minorant test BSS3--6 was
suggested by /root; BSS10--14 tracks its rare-source and prevelocity
constants explicitly. No earlier spatial graph/density theorem is
reproved or inferred.
