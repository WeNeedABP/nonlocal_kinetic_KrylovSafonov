# Nonlinear kinetic focusing: a positive-time model and an order obstruction

Date: 2026-10-28. Author: /root/counterprobe.
Status: new concrete probe and two auxiliary rigidity statements;
independent audit requested. Dimension one.
This investigates nonlinear/state-dependent focusing beyond the affine BV
clock exclusions in counter_bv_focal_rigidity.md. It does not construct an
immutable spatial tag or refute the saved classical Holder target.

## NFG1. A critical velocity derivative loses the stable order

Fix a phase point (t,x,v) and a scalar map F(t,x,v) differentiable in v
there. Suppose partial_v F(t,x,v)=0. Let the actual velocity jump measure
at that point be
    k(w)|w|^(-1-sigma)dw,  lambda<=k<=Lambda.
The induced nonzero jump measure for Y=F(t,X,V) is its pushforward under
    w -> F(t,x,v+w)-F(t,x,v).
Call this measure N_F; any mass sent to zero is ignored.

Then
    lim_(r down to0) r^sigma N_F{|y|>r}=0.                    (NFG1.1)

Proof. For every epsilon>0 there is delta>0 such that
|F(v+w)-F(v)|<=epsilon |w| for |w|<delta. The part |w|>=delta
has finite intensity C Lambda delta^(-sigma). The part |w|<delta
contributing to |y|>r has |w|>r/epsilon. Therefore
    N_F{|y|>r}<=C Lambda epsilon^sigma r^(-sigma)
                                  +C Lambda delta^(-sigma).
First let r decrease to zero and then epsilon decrease to zero.

If F is C2 near v with a bounded second derivative, the stronger estimate
    N_F{|y|>r}<=C r^(-sigma/2)+C
holds for small r. This follows by the same calculation with
|F(v+w)-F(v)|<=C|w|^2.

Thus at a critical point the image law cannot have ANY positive
sigma-stable lower intensity in its own jump coordinate. In particular,
if a nonlinear transform is intended to reproduce a nonkinetic
sigma-stable-comparable law run at physical clock rate a_t, then a_t=0
at every such focus point. This statement is about the compensator itself,
not an expectation or a pathwise first-moment estimate. A compensating
drift cannot repair the missing jump order.

A nonsmooth map or a different stable order is not excluded by this
lemma. Neither is a mechanism whose singular carrier is maintained by
the residual finite-variation dynamics while the original-order clock
is zero. Those are separate obligations.

## NFG2. An explicit smooth martingale focus on a positive occupation set

For strict contrast 0<lambda<Lambda, state-dependent positive-time
focusing is nevertheless possible in a weaker sense. The following
example shows why the affine clock exclusions must not be overextended.
The strict inequality is needed to extend a(v) inside the prescribed
ellipticity interval; NFG1, NFG3, and NFG4 do not require strict contrast.

Choose a nonzero even smooth function eta>=0, supported in
{1<|v|<3}, and put
    psi_0(v)=-v eta(v).
For |v|<1, psi_0(v)=0. Let L_0 be the symmetric unit stable generator.
In this region
    L_0 psi_0(v)=integral psi_0(u)|u-v|^(-1-sigma)du.
The integral is smooth in v and odd. Differentiating at zero gives
    (L_0 psi_0)'(0)
       =-(1+sigma) integral eta(u)|u|^(-1-sigma)du =:-C_eta<0.

Set a_0=(lambda+Lambda)/2 and
    psi=psi_0/(a_0 C_eta).
Then (L_0 psi)'(0)=-1/a_0. The function
    a(v)=-v/(L_0 psi(v)),  a(0)=a_0,
is smooth near zero and positive. Choose 0<delta<1/2 so small that
lambda<a(v)<Lambda on |v|<=2delta. Extend a smoothly to all R with
lambda<=a<=Lambda, retaining this formula on |v|<=delta.

There is an explicit actual velocity process with generator a(v)L_0.
Start a unit symmetric stable process L at v_0 in (-delta/2,delta/2),
define the increasing clock
    T(u)=integral_0^u 1/a(L_r)dr,
and let A be its inverse. Then V_t=L_(A(t)) has actual jump multiplier
a(V_(t-)), zero symmetric-truncation drift, and no Brownian part.
Set X_t=x_0+integral_0^t V_s ds and
    tau=inf{t>=0: |V_t|>=delta}.
Right continuity and the strict interior start imply tau>0 almost surely.

Consider the smooth transform
    F(x,v)=x+psi(v).
Inside |v|<delta its kinetic generator is
    v partial_x F+a(v)L_0 F
       =v+a(v)L_0 psi(v)=0.                                  (NFG2.1)
Therefore F(X_(t wedge tau),V_(t wedge tau)) is a local martingale.
On a fixed finite time horizon it is bounded: X before exit moves at
speed at most delta, X is continuous at exit, and psi is bounded.
Thus it is an actual bounded martingale on that stopped horizon.

For EVERY t<tau,
    F(X_t,V_t)=X_t,  partial_v F(X_t,V_t)=0.                   (NFG2.2)
The focus set therefore has strictly positive expected occupation on
every positive time horizon. The kinetic drift is not simply discarded:
its expectation is canceled by the genuine remote-jump contribution
a(v)L_0 psi(v)=-v.

But the transformed jump measure before exit has FINITE total nonzero
activity. Since psi(v)=0 and psi is supported in 1<|u|<3, a nonzero
transformed jump requires
    1-delta<|w|<3+delta.
Its intensity is at most
    Lambda integral_(1-delta<|w|<3+delta)|w|^(-1-sigma)dw<infinity.
The hidden velocity still has infinite stable activity; small velocity
jumps are simply invisible to F. The transformed martingale also has a
generally asymmetric jump law, with the compensating finite-variation
part needed to cancel X's transport. It is not a symmetric stable
nonkinetic process in a new clock.

After exit no generator identity for F is asserted, and stopping deletes
the paths leaving the focus region. This example supplies neither an
all-time focus nor a common-coefficient two-tag law. It does demonstrate
that positive state-occupation focus and exact stopped martingality alone
do not contradict the actual stable velocity drift.

## NFG3. A receiver lemma on an arbitrary positive-measure time set

Let E be a deterministic measurable subset of a bounded time interval.
Let H(t,x,v) be jointly continuous, and suppose an UNKILLED actual stable
kinetic law satisfies
    H(t,X_t,V_t)=0 for dt times P-almost every point with t in E.
Assume its spatial marginal has full support in R for almost every
t in E. Then
    H(t,x,v)=0 for every (x,v), for almost every t in E.        (NFG3.1)

Here is the complete jump receiver argument, including fat time sets.
For almost every sample path, H(t,X_t,V_t) is cadlag and vanishes for
Lebesgue-almost every t in E. Let E^+ be the deterministic set of t for
which every interval [t,t+epsilon) has positive intersection measure with
E. E\E^+ has zero measure. Right continuity implies that on the same
sample-path event, H(t,X_t,V_t)=0 at EVERY t in E^+ before the terminal
time: a nonzero value would persist on a right interval and contradict
the zero integral on E.

For each bounded jump annulus, the sum over actual jump times t in E^+
of
    1_{H(t,X_t,V_(t-)+Delta V_t)!=0}
is thus zero. Its predictable compensator is
    integral_(E^+) integral_annulus
       1_{H(t,X_t,V_(t-)+w)!=0} k_t(w)nu(dw)dt.
The integrand is predictable because X is continuous, V_- is predictable,
and E^+ is deterministic measurable. The stable lower bound and annular
exhaustion imply that for dt times P-almost every point with t in E,
    H(t,X_t,u)=0 for Lebesgue-almost every u.
Continuity in u extends this to every u. At almost every fixed t, take a
countable dense set of u and use full spatial support plus continuity
in x to conclude H(t,x,u)=0 for all x,u.

This proof does NOT condition on future survival. It fails for an alive
law if jumps leaving the focus set are deleted, exactly as in NFG2.
It also does not turn a positive PROBABILITY of being focused at each t
into the premise that the entire law is focused there.

## NFG4. Nonlinear smooth full-branch focus on a positive time set is trivial

Let F be jointly C1 in (t,x), with continuous partial_v F, and with enough
velocity regularity and growth for its actual Ito formula. For a precise
sufficient formulation, assume its compensated velocity generator integral
is absolutely convergent and its ACTUAL Ito drift satisfies
    partial_t F+v partial_x F
      +integral [F(t,x,v+w)-F(t,x,v)
                   -1_(|w|<=1)w partial_v F(t,x,v)]k_t(w)nu(dw)=0
along the law for dt times P-almost every point. Bounded C2 velocity
dependence with locally bounded derivatives is one sufficient admissibility
class. The drift condition is in the ORIGINAL filtration, with its actual
coefficient. Suppose that for a
deterministic time set E of positive measure,
    partial_v F(t,X_t,V_t)=0, dt times P-almost everywhere on E,
and that the spatial marginals have full support for almost every t in E.

Apply NFG3 to partial_v F. For almost every t in E,
F(t,x,v) is independent of v for all x. At Lebesgue density points of
that full-measure time subset, partial_t F is also independent of v:
for any fixed x,v,v', the C1 function
F(t,x,v)-F(t,x,v') vanishes on the subset, hence its derivative is zero
at its density points. Use a countable dense set of x,v,v' and continuity
to obtain this statement simultaneously for all of them.
Partial_x F is independent of v at the same times as well.

At these times the ENTIRE jump generator of F vanishes, because
F(t,x,v+w)=F(t,x,v) for all v,w. The zero-drift hypothesis therefore
reduces along the actual law to
    partial_t F(t,X_t,V_t)+V_t partial_x F(t,X_t,V_t)=0.
The function on the left, regarded as a function of (t,x,v), is continuous.
Apply NFG3 once more on the same full-measure time subset. It vanishes for
all x,v. Since partial_t F and partial_x F are independent of v there,
the affine identity in v forces
    partial_x F=0, partial_t F=0
for every x,v at almost every t in E.

Thus a smooth full-branch focus on a positive-measure deterministic time
set carries NO spatial information at those times: F is constant in
both x and v there. This generalizes the obstruction to a deterministic
affine focus clock. The same statement applies to an initially specified
tag branch when that conditional branch is itself an actual stable law
and has the required full spatial support.

The statement does not cover merely positive focused mass, a nonsmooth
transform, stopping and reinjection, or a time set selected from the
future path. It is not an all-time label rigidity theorem.

## NFG5. Remaining executable nonlinear route

A successful nonlinear counterexample cannot merely replace the affine
clock by a smooth change of coordinates and retain a positive
sigma-stable operational rate at velocity-critical focus points: NFG1
forbids that. Nor can a whole actual tag branch remain smoothly focused
on a deterministic positive-measure time set while retaining a nontrivial
spatial transform: NFG4 forbids that.

The concrete positive-occupation model NFG2 shows the remaining debt:
one must use the lower-order/finite-activity image dynamics or a nonsmooth
map, maintain the singular spatial carrier through its transport drift,
identify one common actual coefficient for both tags, and keep the tag
readable from X for almost every physical time. Stopping at each exit
or recovering a singular law only at chosen endpoints does not pay
those obligations.

