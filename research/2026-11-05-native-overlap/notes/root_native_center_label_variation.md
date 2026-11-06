# Uniform center variation of a finite-height native color label

Date: 2026-11-06. Author: `/root`. Abbreviation: NCL.
Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**

This uses the sharp native same-time seminorm, not only an arbitrary
adapted convex graph. It gives a quantitative finite-perimeter bound
for the common-profile color as a function of center at one fixed
physical fiber. It does not control a singular conditional center law
or a moving physical fiber along the actual scheme.

## 1. Fixed native fiber and assumptions already supplied

Use NUP, `native_overlap_union_profile_energy_ledger.md`, frozen blob
`41c531a50b51b66026e944c381dbc97957c41284`, and NCI/FLR at the exact
versions recorded there. On every prescribed fixed compact the native
diagonal can, and here does, retain the sharp same-time bound

    |W_j(t,x,v)-W_j(t,x,w)|
                         <=(1+alpha_j eta_j)|v-w|^(alpha_j),
    eta_j ->0.                                             (NCL1)

The pure-velocity restriction of STF's smooth eighth-power same-time
gauge is exactly |v-w|. The o(alpha) choice is explicitly available
in FLR's finite-level-separation diagonal; a merely fixed Holder
constant greater than one would not give the conclusion below.

Fix a compact physical source set K, b>0, R>=1 and H<infinity, all
before j. At one `(t,x) in K`, write

    D(c)=inf_v [U_j(t,x,v)+b|v-c|^2],
    phi(c)=[b|c|^2-D(c)]/(2b).

Assume only that some c0 in B_R satisfies D(c0)<=H. Attainment uses
the native-index order, not an assertion about arbitrary far Borel
data. An approximate minimizing sequence at c0 has bounded U_j and
quadratic cost, hence is confined to a fixed velocity compact by
NUP4. Choose j large enough that this compact lies in the original
classical region. Continuity there gives an actual minimizer. Its
competitor bound below confines approximate minimizers at every
nearby center to a second fixed compact; increase the native index
after that compact as well. Thus all the minima used below exist.
The source and receiving values are unchanged from NUP.

## 2. One finite center controls all nearby centers

Let v0 be an active winner at c0. Since
`U_j(v0)+b|v0-c0|^2<=H`, using v0 as a competitor gives

    D(c)<=H+2 sqrt(bH)|c-c0|+b|c-c0|^2.

Consequently, on B_(R+2),

    D(c)<=Hhat:=[sqrt(H)+sqrt(b)(2R+2)]^2,
    |v|<=V:=R+2+sqrt(Hhat/b)                              (NCL2)

for EVERY active winner v at c. In particular its actual U_j value
is at most Hhat. All velocities used below lie in one prescribed
compact, so NCL1 and the native compact overshoot estimate apply.

NUP8 supplies a constant A, depending only on K,b,R,H and the fixed
structural/barrier parameters, for which every such winner obeys

    min{|W_j(v)|,|1-W_j(v)|}<=A alpha_j.                    (NCL3)

For large j these alternatives are disjoint. Label a winner by
`I(v)=1_(W_j(v)>1/2)`. If two winners at possibly DIFFERENT centers
in B_(R+2) have opposite labels, NCL1--3 imply

    |v1-v0|^(alpha_j)
       >=(1-2A alpha_j)/(1+alpha_j eta_j)
       >=1-(2A+1)alpha_j.

For eta_j<=1 and `(2A+1)alpha_j<=1/2`, taking logarithms gives

    |v1-v0|>=delta:=exp[-2(2A+1)]>0.                       (NCL4)

Thus the two sets A0,A1 of all active winning velocities of each
color over the closed center ball of radius R+2 are uniformly
separated; the same bounds extend to its boundary by continuity.
No transport in
time or across distinct spatial fibers has been used.

## 3. Convex center geometry gives the label a BV bound

The explicit representation

    phi(c)=sup_v [c dot v-|v|^2/2-U_j(t,x,v)/(2b)]

is convex. Its gradient g(c) exists for almost every c and is the
unique active winning velocity there. It satisfies |g|<=V on
B_(R+2). Its distributional Hessian is a positive matrix measure;
write mu=Delta phi. For a cutoff equal to one on B_(R+1), supported
in B_(R+2), and with bounded gradient,

    mu(B_(R+1))<=C_d V(R+2)^(d-1).                         (NCL5)

This follows directly by integration by parts against g. Positivity
also bounds the total matrix variation of Dg by mu.

If both colors occur, define on velocity space

    F(v)=min{1,dist(v,A0)/delta}.

The active sets are compact (use the closed minimizing graph on the
compact center and velocity sets), and NCL4 gives F=0 on A0 and
F=1 on A1. The function F is globally 1/delta-Lipschitz. If just one
color occurs use the corresponding constant function instead.
For almost every center in B_(R+2), therefore,

    I_j(t,x,c)=F(g(c)) in {0,1}.                            (NCL6)

It follows that the center label belongs to BV locally and

    |D_c I_j(t,x,.)|(B_R)
                 <=C_d delta^(-1)V(R+2)^(d-1).             (NCL7)

Here is a direct justification avoiding any delicate jump chain rule.
Mollify phi on the interior. Its Hessian remains positive, and its
gradient g_epsilon converges to g in local L1. Mollify F as well,
preserving its Lipschitz constant. For the smooth composition,

    |grad_c[F_eta(g_epsilon)]|
                     <=delta^(-1) tr D^2 phi_epsilon.

Integrating against compactly supported bounded vector tests and
passing first eta, then epsilon to zero proves the distributional
variation bound. Its right side is bounded by NCL5. Since I takes
only the values zero and one, this is exactly a finite-perimeter
bound for its color-one set, in the distributional definition of
perimeter. No regularity of the set's boundary is assumed.

A useful equivalent direct estimate, for |z|<=1/2, is

    int_(B_R)|I(c+z)-I(c)|dc
           <=C_d delta^(-1)V(R+2)^(d-1)|z|.                 (NCL8)

Indeed first use the Lipschitz bound for F. For a mollified convex
phi, integrate its gradient difference on the line segment from c
to c+z; the norm of its positive Hessian is at most its trace.
Fubini bounds the result by |z| mu(B_(R+1)), and local L1
convergence removes the mollifier. This also proves NCL8 directly.

In dimension one, the monotone winner g can alternate between the
two separated velocity sets at most `1+2V/delta` times. This follows
by summing the at-least-delta velocity increments between successive
opposite-label centers, using monotonicity and total range at most
2V. The assertion is understood for its almost-everywhere label,
with arbitrary values on the null set of nondifferentiable centers
discarded.

## 4. What this pays for an independently sampled center

Suppose, at this SAME fixed fiber, a center has a probability density
r supported in B_R with ||r||_infinity<=M, and let Z be an independent
standard Gaussian. Then for 0<epsilon<=1,

    E[|I(C+epsilon Z)-I(C)| 1_(|epsilon Z|<=1/2)]
       <=C_d M delta^(-1)V(R+2)^(d-1) epsilon.               (NCL9)

Integrate NCL8 against the Gaussian increment to prove this. The
discarded event has probability at most `C_d exp[-c_d/epsilon^2]`.
If labels outside the controlled ball are assigned arbitrarily in
{0,1}, it bounds their entire additional contribution. This is an
explicit center-noise classification modulus under the stated
independent-center density premise.

## 5. The interface that remains

The constants in NCL7--9 are uniform in the native index at a fixed
height and fixed compact. They can grow exponentially in the height
through delta. A fixed-height center slice thus has controlled label
geometry even though the underlying classical field may have very
large derivatives.

The actual NSE/NUP pair `(X_t,C_t)` need not have a bounded conditional
density of C_t given X_t. Its Brownian center marginal alone does not
supply that premise. Also the slice `(t,x)` changes during physical
flight, and NCL8 has no derivative in those variables. Consequently
NCL9 cannot yet be applied to the actual conditional law at a center
shock. NBG's retained positive work and NUP's source energy must still
pay the adaptive joint trace or a replacement for it. This theorem
controls the center geometry; it does not assert label retention,
purity after weak time averaging, or spatial overlap.
