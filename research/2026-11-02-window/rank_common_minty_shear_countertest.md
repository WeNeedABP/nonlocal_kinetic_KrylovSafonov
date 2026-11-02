# Scalar physical Hessian weights can produce an inverse-gap Minty shear

Date: 2026-11-02. Author: /root/rank_source.
Status: exact source-free countertest for a proposed chart shortcut.
It does not satisfy the actual stable lower jump hypothesis.

## CMS1. The question tested

PHS gives D^2 F=theta D^2 U with bounded theta at each fixed h.
One might hope that, in the physical Minty chart of U,

    H_F=grad F composed with G,
    P=grad U composed with G=Id-G,

the derivative were simply D H_F=(theta composed with G) D P, or
that |theta|<=C forced a Lipschitz bound depending only on C.
Continuous gradients, scalar proportionality of the physical Hessian
measures, and the ordinary graph do not justify either assertion.
The explicit calculation below retains all three of those premises.

## CMS2. Two free singular streams and two bounded constant tags

Let mu be a compactly supported nonatomic Cantor probability on a
closed Lebesgue-null set C. For definiteness, use the two-digit
middle-fifth Cantor set. Then C-C is also Lebesgue-null; it is covered
at level n by at most 3^n intervals of length O(5^(-n)). Define

    F_C(x)=integral (x-z)_+ dmu(z).

The function F_C is convex and C1. Take equal populations with free
velocities 0 and epsilon>0, and the same initial position law mu.
Their ordinary convex potential is

    U(t,x)=[F_C(x)+F_C(x-epsilon t)]/2.             (CMS1)

Give the first population constant tag 1 and the second constant
tag 2. The corresponding positive weighted potential is

    U_T(t,x)=F_C(x)/2+F_C(x-epsilon t).             (CMS2)

The velocity and each tag are constant on every path, so these are
actual bounded free martingale populations. Every spatial marginal
is nonatomic. For almost every time, the two translated singular
measures are mutually singular, by the same Tonelli argument as PHS3.
Thus there is a whole ordinary graph. Its two spatial carrier pieces
give the exact physical matrix-measure identity

    D^2 U_T=theta D^2 U, 1<=theta<=2.               (CMS3)

Both gradients are continuous. Normalizing U_T by its constant total
mass 3/2 would only rescale the example and its fixed tag bounds.

## CMS3. The common-chart derivative is explicitly nonscalar

Write P_phys=grad_(t,x) U. Direct differentiation of CMS1--2 gives

    grad U_T=L_epsilon grad U,
    L_epsilon=[[2,0],[-1/epsilon,1]].               (CMS4)

Indeed, if f=F_C', then P_phys,1=-epsilon f(x-epsilon t)/2 and
P_phys,2=[f(x)+f(x-epsilon t)]/2. The tagged first component doubles,
and the tagged second component is P_phys,2-P_phys,1/epsilon.
Equation CMS4 is a global identity of continuous functions, not a
formal multiplication at a singular Hessian point.

Let S=Id+grad U and G=S^(-1). Convexity makes G firmly nonexpansive;
since U is C1, S and G are one-to-one on their actual domains. Set

    P=grad U composed with G=Id-G.

Then CMS4 gives, exactly,

    H_T=grad U_T composed with G=L_epsilon P,
    D H_T=L_epsilon D P almost everywhere.         (CMS5)

The matrix in CMS5 is neither a scalar nor a commuting factor in
general. In fact it realizes the inverse velocity-gap shear directly.

## CMS4. There is a positive-area chart set where D P=Id

Use the linear coordinates xi=x and zeta=x-epsilon t. The two-stream
Monge--Ampere measure of U is

    MA[U]=(epsilon/4) (mu(dxi) tensor mu(dzeta))

after the change of variables (xi,zeta)->(t,x). This follows by
convolving F_C, computing det D^2 U=epsilon^2 f'(xi)f'(zeta)/4,
and using weak continuity of convex Monge--Ampere measures.
It has positive mass on xi,zeta in C with 0<xi-zeta<epsilon T
for a suitable (and indeed any nontrivial) positive time horizon T.

Let E be a compact positive-mass piece of that set. Its Lebesgue
measure and its trace-Hessian measure tr(D^2 U) are zero: each trace
summand has one Cantor coordinate and one Lebesgue coordinate, while
both coordinates belong to C on E. For Phi=|(t,x)|^2/2+U, the
two-dimensional identity

    MA[Phi]=Lebesgue+tr(D^2 U)+MA[U]

therefore gives MA[Phi](E)=MA[U](E)>0. Since grad Phi=S is one-to-one,
the image S(E) has positive Lebesgue area.

On S(E), both scalar Lipschitz functions xi composed with G and
zeta composed with G take values in the Lebesgue-null set C. The
scalar coarea formula gives zero gradient almost everywhere on each
such preimage. These two independent linear coordinates imply

    D G=0 and D P=Id almost everywhere on S(E).     (CMS6)

Combining CMS5--6,

    D H_T=L_epsilon on a positive-area chart set.  (CMS7)

Thus no scalar representative of theta on the collapsed image can
make D H_T=(theta composed with G) D P there. Moreover
||D H_T|| is at least 1/epsilon on that set although the physical
weight remains in the fixed interval [1,2].

## CMS5. Consequence for the actual-source route

For every fixed epsilon the lifted tagged gradient is Lipschitz, with
a constant that reflects the actual velocity gap. The example rules
out a bound from the tag cap alone and rules out the proposed exact
scalar chain rule. It does not say that the actual BCR label lacks
better estimates under its continuous even annular source.

The free law has no stable lower jump floor. The route still open is
to use the specific BCR reset, its dt compensator, source chronology,
or an actual inverse-gap estimate. Physical scalar proportionality
and continuity by themselves do not erase the tagged pressure shear.
This is consistent with TSL's explicit inverse-gap input and BCR16.
