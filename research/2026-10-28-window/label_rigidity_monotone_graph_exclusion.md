# Actual kinetic laws avoid monotone velocity graphs at every positive time

Date: 2026-10-28. Core geometric idea: /root; derivation and write-up:
/root/label_rigidity. Status: complete auxiliary theorem; root audit requested.
Inputs inspected: OJS1 (original selected-channel enlargement) and TFS1--3
in tagged_full_support_dense_covariance_degeneracy.md, especially its
residual-only large-jump suppression and conditional small-noise proof.

## MGE1. The actual-law statement

Let (X,V) be an existing conservative d-dimensional kinetic law with
X'=V, cadlag V, no continuous velocity martingale, zero symmetric-truncation
drift, and predictable increment-even jump density satisfying

    lambda |w|^(-d-sigma) <= K_r(w) <= Lambda |w|^(-d-sigma),
    0<sigma<2.

No Markov selection, uniqueness, initial density, or initial moment is
assumed. Fix t>0. Let b:R^d -> R^d be a finite Borel map satisfying

    (b(x)-b(y)).(x-y) >= -L |x-y|^2,     all x,y,          (MGE1.1)

for some finite L>=0. Then

    P(V_t=b(X_t))=0.                                     (MGE1.2)

In particular every single-valued full-domain monotone graph is avoided.
The same result holds with the opposite one-sided bound
(b(x)-b(y)).(x-y)<=L|x-y|^2. A local version holds on any open spatial
patch U on which one of these inequalities holds for every x,y in U:
P(X_t in U,V_t=b(X_t))=0.

For a jointly Borel field b(t,x), physical time may be arbitrary Borel.
Apply the statement separately at each deterministic time where the
corresponding finite one-sided constant exists. Fubini gives zero graph
occupation on that set of times. No uniform constant in physical time
is required for this qualitative conclusion.

This is a terminal and partial-graph exclusion, unlike the whole-occupation
continuous/cadlag graph lemmas. The open/full spatial domain is essential
to the proof: the comparison value must exist at a ballistic past center.
A graph prescribed only on an arbitrary singular Borel spatial carrier
does not meet that premise in general. MGE6 removes the domain restriction
in dimension one when the values themselves satisfy the one-sided bound
on that carrier.

## MGE2. A two-jump conditional escape with structural probability

Let s=t-delta, A=M delta^(1/sigma), where M>=1 is fixed (M=1 suffices).
Let e be ANY F_s-measurable unit vector. There is p>0 depending only on
d,sigma,lambda,Lambda and the fixed M such that, conditionally on F_s,
with probability at least p the endpoint increments satisfy

    Delta V := V_t-V_s = A e + E_v,
    Delta X := X_t-X_s-delta V_s = -(3/4)delta A e + E_x,
    |E_v| <= A/16,       |E_x| <= delta A/16.               (MGE2.1)

The probability is independent of delta, the state, the direction, and
the coefficient's path dependence. The event lives in a permissible
independently marked enlargement; its conditional probability conclusion
and disjointness from original graph events pass back to the original
filtration.

Prescribe a first selected original mark near -2A e at time s+delta/4
and a second near +3A e at time s+3delta/4. Their net velocity is A e,
and their integrated-position displacement at t is

    (3delta/4)(-2A e)+(delta/4)(3A e)=-(3/4)delta A e.

Choose a fixed sufficiently small eta>0. Use mark balls of radius eta A
and time windows of half-width eta delta. The selected finite even channel
J is lambda |w|^(-d-sigma) on the union of these two balls and their
reflections. It is F_s-measurable and, conditionally on F_s, deterministic;
all its marks stay uniformly away from zero. Take epsilon>0 much smaller
than eta. Suppress ONLY residual original jumps with |w|>epsilon A by
the bounded likelihood

    D_t=exp(integral_s^t ell_r dr) 1_{no such residual jump},
    ell_r=integral_(|w|>epsilon A) [K_r(w)-J(w)] dw.

As in TFS2, this is a martingale with conditional expectation one and

    D_t<=L_epsilon:=exp(C Lambda epsilon^(-sigma) M^(-sigma)).

Under Q=D_t P, the selected channel retains J, residual jumps below
epsilon A retain their original compensator, and residual jumps above
epsilon A are absent. Both removed and retained channels are even, so no
annular drift is introduced. Revealing the ENTIRE selected Poisson
skeleton preserves the small-residual martingale and its quadratic-test
compensator by OJS1, conditional also on F_s. Consequently

    Q(sup_(s<=r<=t)|M_r^small-M_s^small|>eta A | F_s,N)
       <= C Lambda eta^(-2) epsilon^(2-sigma) M^(-sigma).

Choose epsilon so that this is at most 1/2. The event E of exactly the
two prescribed selected marks/windows and no other selected marks has
conditional Q-probability at least

    q_E=c_1 M^(-2sigma) exp(-C_1 M^(-sigma))>0.

Indeed each mark-ball intensity is at least c A^(-sigma), each window
has length 2eta delta, and the total channel rate is at most C A^(-sigma).
The constants are uniform over the random direction e. Conditional Doob
is used BEFORE averaging over E, so the joint event has Q-probability
at least q_E/2. Its original conditional probability is at least
p=q_E/(2L_epsilon).

On that event V has only the two selected jumps plus the small martingale.
The latter contributes at most eta A to velocity and eta delta A to
integrated position. The mark and time tolerances contribute at most
C eta A and C eta delta A respectively. Choosing eta once sufficiently
small proves (MGE2.1). No polynomial error is subtracted from the rare
two-jump probability under the original law.

## MGE3. Deterministic geometry contradicts the graph

Freeze the ballistic center and comparison value at the SAME final time:

    x_0=X_s+delta V_s,      b_0=b(x_0),      q=V_s-b_0.

Take e=q/|q| if q is nonzero, and one fixed unit vector otherwise.
On the event (MGE2.1), write kappa=1/16. Then

    q.Delta X <= -(3/4-kappa)|q| delta A,

and

    Delta V.Delta X
       <= [-3/4+kappa+(3/4)kappa+kappa^2] delta A^2
       <= -(1/2)delta A^2.

Thus, without any bound on q or b_0,

    (V_t-b_0).(X_t-x_0) <= -(1/2)delta A^2,              (MGE3.1)
    |X_t-x_0| <= (13/16)delta A.

If V_t=b(X_t), (MGE1.1) instead gives a lower bound
-L(13/16)^2 delta^2 A^2. For every sufficiently small delta depending
only on L, this contradicts (MGE3.1). For example delta<1/(4(1+L))
is more than sufficient. Therefore, if E_t denotes the exact terminal
graph event,

    P(E_t | F_(t-delta)) <= 1-p                          (MGE3.2)

for every such delta.

## MGE4. Upward conditional convergence and localization

The jump compensator has an absolutely continuous time marginal. Counting
jumps larger than 1/n and taking their countable union shows there is no
jump at the deterministic time t. Hence X_t and V_t are F_(t-) measurable,
and so is E_t. Along any deterministic delta_n decreasing to zero,
upward martingale convergence gives

    P(E_t | F_(t-delta_n)) -> 1_(E_t) almost surely.

The uniform gap in (MGE3.2) forces P(E_t)=0.

For the open-patch version, perform the construction only when the past
ballistic center x_0 belongs to U, using any default direction elsewhere.
On that past-measurable event the same escape event is disjoint from
{X_t in U,V_t=b(X_t)}: either the endpoint leaves U, or both endpoint
and center belong to U and the monotonicity contradiction applies.
On the terminal graph event, x_0 tends to X_t in U as delta decreases,
so x_0 eventually belongs to U. Conditional convergence again contradicts
the probability gap. A countable cover gives the same conclusion for
locally one-sided-Lipschitz fields with finite constants on each patch.

## MGE5. Opposite one-sided sign

For the bound (b(x)-b(y)).(x-y)<=L|x-y|^2, use the same direction q/|q|
but marks +2A e early and -A e late. Now Delta V is near +A e and
Delta X near +(5/4)delta A e. The same conditional construction works,
with the reflected channel around these nonzero marks. For small fixed
tolerances,

    (V_t-b_0).(X_t-x_0) >= c delta A (|q|+A),
    |X_t-x_0| <= C delta A.

This contradicts the assumed upper bound when delta is sufficiently
small. The same conditional-convergence argument proves the assertion.
Thus neither sign of a finite one-sided Lipschitz bound permits a
positive terminal graph component under the actual stable law.

## MGE6. Scalar graphs on arbitrary Borel spatial carriers

Let d=1. Fix a deterministic t and let D be any Borel subset of R with
a finite Borel function b:D->R. Suppose, for all x,y in D,

    (b(x)-b(y))(x-y)>=-L(x-y)^2

for one finite L. Then P(X_t in D,V_t=b(X_t))=0, even if D has no
interior and is Lebesgue null. The corresponding upper one-sided bound
has the same consequence.

To prove this, let D_B={x in D:|x|<=B,|b(x)|<=B}. The function
a(x)=b(x)+Lx is nondecreasing on D_B and bounded by C_B=B(1+L).
If D_B is nonempty, define on the WHOLE real line

    a_tilde(x)=sup({-C_B} union {a(y):y in D_B,y<=x}).

This is finite, bounded, and nondecreasing, hence Borel. It agrees with
a at every point of D_B: the value a(x) is one of the competitors and
monotonicity bounds every earlier competitor above by a(x). Thus
b_tilde(x)=a_tilde(x)-Lx is a global finite Borel map satisfying the
lower one-sided bound, and it agrees with b on D_B. MGE1 excludes the
graph event on D_B. Taking the union over positive integers B proves
the assertion. Empty D_B require no construction.

For the upper sign, use the nondecreasing function a(x)=-b(x)+Lx on
D_B, extend it in the same way, and set b_tilde(x)=Lx-a_tilde(x).
A countable union of such scalar graph pieces is also avoided. The
one-sided constants may differ between pieces.

If the domain and graph depend Borel-measurably on physical time, carry
out this extension SEPARATELY at each fixed deterministic time. No joint
Borel assertion about the displayed supremum over a variable fiber is
needed or made. Apply MGE1 at that frozen time and then integrate the
ORIGINAL jointly Borel graph event. Hence zero occupation follows whenever
the frozen scalar graph admits the stated countable one-sided cover at
almost every physical time.

