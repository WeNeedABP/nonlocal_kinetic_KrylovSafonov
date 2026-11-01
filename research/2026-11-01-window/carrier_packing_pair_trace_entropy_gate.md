# A precise pair-trace obligation in the pressureless entropy route

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: primary-source scope check plus a proved static obstruction to
paying its trace from nonatomicity, Frostman bounds, and continuity.
No actual-law counterexample or new closure is claimed.

## PTE1. Source check

Jabin and Rey, *Hydrodynamic limit of granular gases to pressureless
Euler in dimension 1*, QAM 75 (2017), DOI
[10.1090/qam/1442](https://doi.org/10.1090/qam/1442), use the equation
partial_t f+v partial_x f=-partial_vv m with a nonnegative finite
measure m. Section 2 introduces a near-diagonal pair trace

    Lambda_k=limsup_(delta->0) delta^(-1)
       integral_(x<y<x+delta) (v-w)_+^k
                                  f(dx,dv) f(dy,dw).         (PTE1)

Theorem 2.1 assumes integrability of these traces. Theorem 3.1 requires
their time integrals to vanish along an approximation, together with
moment and initial functional bounds, to obtain the Oleinik conclusion.
The trace hypothesis is additional to being monokinetic.

Checked primary PDF: [NSF public-access copy](https://par.nsf.gov/servlets/purl/10170097),
equations (2.1)--(2.2), Theorem 2.1, and Theorem 3.1; web retrieval
references `turn43view0`, `turn43view1`, `turn44view0`, `turn44view1`.
This paragraph records the source's premises, not their applicability
to the present research law.

## PTE2. A continuous monokinetic graph with infinite pair traces

Let C be the middle-thirds Cantor set and rho its usual Bernoulli
probability. Use its unique representation with digits in {0,2}:

    x=sum_(n>=1) 2 xi_n 3^(-n),   xi_n in {0,1}.

This symbolic representation gives a homeomorphism from {0,1}^N
onto C, including its endpoints. Choose a
permutation pi of the positive integers as follows. At odd index
m=2j-1 choose a previously unused new record

    pi(m)=N_j,

with N_j larger than every previous choice and N_j/j tending to
infinity; for example take successively available integers at least
2^(2^j). At the following even index choose the smallest unused
positive integer. This defines a permutation: every fixed integer
is eventually removed by the smallest-unused steps.

Define on C

    b(x)=-sum_(m>=1) 3^(-m) xi_(pi(m)).              (PTE2)

Each coordinate xi_n is continuous on C and the series converges
uniformly. Thus b is bounded and continuous on C. Extend it
continuously to [0,1] by linear interpolation across complementary
Cantor intervals, and constantly outside that interval. Put

    f(dx,dv)=rho(dx) delta_(b(x))(dv).

This is an exactly monokinetic probability with a continuous velocity
graph. Its spatial marginal is nonatomic and satisfies a uniform
Frostman bound of exponent beta=log(2)/log(3).

Fix an odd record index m=2j-1, put n=N_j-1 and delta=3^(-n).
Restrict the pair integral in PTE1 to pairs x,y which have the same
first n Cantor digits, with xi_(n+1)(x)=0 and xi_(n+1)(y)=1. Then

    x<y<x+delta

outside a rho-product null endpoint set. All velocity digits before
index m agree, because their spatial indices are at most n. The
m-th velocity digit contributes 3^(-m) to b(x)-b(y), while the
absolute sum of all later contributions is at most

    sum_(l>m)3^(-l)=(1/2)3^(-m).

Therefore b(x)-b(y)>=(1/2)3^(-m). Summing the masses of these pair
sets over the 2^n common prefixes gives total pair mass 2^(-n-2).
For every fixed k>0, the delta-scale expression in PTE1 is at least

    2^(-k-2) (3/2)^n 3^(-mk).                       (PTE3)

This tends to infinity along the chosen record indices, since n/m
tends to infinity. Hence Lambda_k=infinity for every fixed k>0.

The Frostman estimate used above is elementary: an interval of length
comparable to 3^(-n) meets only a bounded number of level-n Cantor
intervals, each of rho mass 2^(-n). The continuity of b therefore
does not rescue PTE1 from the factor delta^(-1) against a spatial
measure of dimension below one.

## PTE3. Exact conclusion and further unpaid hypotheses

PTE2 is a static measure, not a solution of the kinetic equation or
pressureless moment equations. In particular, its continuous static
graph could not be a whole occupation graph of the actual stable law
by the previously proved chronological exclusions. Its role is only
to show that a trace estimate cannot be inferred from the listed
measure-theoretic inputs alone. Actual chronology would have to do
additional work.

The sign of the paper's defect is compatible with formally reversing
time and velocity in a convex-source identity. This observation does
not pay the finite positive Radon defect and global moment hypotheses:
full stable rows need not have a second velocity moment, and cutting
off large marks or localizing introduces further terms. Nor does the
proper singular carrier automatically inherit a closed pressureless
equation, because complementary velocity variance fluxes remain.

Even in a setting where these other issues have been paid, PTE1
identifies a concrete remaining two-path crossing trace. Pointwise
spatial atomlessness, a positive Frostman exponent, and Lusin or even
continuous graph representatives do not by themselves make that
trace vanish. The source-time averaged actual-law estimate, rather
than a frozen single-time measure calculation, remains the next
substantive obligation.

## PTE4. A separate limit-interchange safeguard

A pointwise-in-time limsup in PTE1 must not be silently interchanged
with time integration. This is an elementary issue independent of the
Cantor diagnostic. Consider the free two-particle solution

    f_t=(1/2)delta_(t,1)+(1/2)delta_(1-t,-1),  0<=t<=1.

It solves partial_t f+v partial_x f=0 and is monokinetic except at
the single collision time t=1/2. For the orientation in PTE1, its
delta-scale pair expression equals

    (2^(k-2)/delta) 1_( (1-delta)/2 < t < 1/2 ).

Thus the pointwise limsup is zero at every time, including t=1/2
because of the strict spatial inequality, whereas the time integral
of the scale expression is 2^(k-3) for every sufficiently small delta.
For the opposite spatial orientation the same concentration occurs
just after the crossing.

Consequently a bound on the integral of a pointwise limsup, by itself,
does not control the limsup of the time integrals or exclude a singular
crossing-time trace. Any use of the source's dissipative functional
argument in the present problem must verify the required domination,
uniform integrability, or measure-level trace separately. This note
does not audit the original granular-gas approximation, whose stronger
integrability assumptions may provide those inputs. It prevents using
the displayed pointwise trace condition as an automatic closure here.

