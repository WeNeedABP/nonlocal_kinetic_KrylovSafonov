# A strict entropy contraction for the fresh-clock posterior

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete auxiliary candidate; independent audit requested.
The contraction is for a SPECIFIED fresh-clock posterior. It is not
inserted as a strict coefficient in RDG or the physical current balance.

## FCE1. Exact channel and payoff hypotheses

Use the unchanged original physical path/control and fresh disjoint
A/B/REST categories of RSG and PRV. The original control does not read
these new category seeds. On a finite horizon [s,T], let the deterministic
B joint mark intensity be J(dq,dw)du, with w-marginal j(w)dw, and assume

    j(w)<=c r_u(w),   r_u(w)=K_u(w)-a(w)-j(w),        (FCE1)

at every actual predictable history, for one finite c>=0. Let H_s be
the complete original physical/control history and A history through s;
past B labels may also be retained. The future B clock C is a Poisson
random measure independent of H_s.

Let F>=0 be a bounded terminal payoff measurable from the original
physical/control history and A data through T. More generally it may
use independent auxiliary randomness sampled before the new marking.
If used, that independent randomness is included in the original
filtration from the start, and therefore in H_s and every subsequently
revealed history; this preserves the physical characteristics and makes
the terminal identity M_T^C=F literal.
It must be INVARIANT under reclassifying any one non-A mark from B to
REST, with the physical path and A data held fixed. In particular it
cannot directly read the new B label or a clock-built observation.

Write

    g(C)=E[F | H_s,C],
    Ent_s(F)=E[F log F | H_s]
                   -E[F|H_s] log E[F|H_s],
    Ent_C(g)=E[g log g | H_s]
                   -E[F|H_s] log E[F|H_s].

Then the candidate theorem is

    Ent_C(g)<=theta Ent_s(F),   theta=c/(1+c)<1.      (FCE2)

The inequality is conditional on H_s, almost surely. Coarsening the
full marked B clock to its q clock only decreases its left side. The
same argument for quadratic entropy gives

    Var(E[F|H_s,C] | H_s)<=theta Var(F | H_s).        (FCE3)

The clock may have infinite small-mark activity. No Markov property of
the physical law or regularity of its coefficients is assumed.

## FCE2. The interior add-one prior is a genuine REST posterior jump

First take epsilon<=F<=M, and fix H_s by disintegration. Given the full
clock C, define the bounded positive martingale

    M_u^C=E[F | original/A history through u, C],
    s<=u<=T.

Its initial value is g(C) and its terminal value is F. At an inserted
B point z=(u,q,w), remove that point from the retained clock. Up to u-,
the original/A history law is unchanged by the insertion: the selected
B channel has deterministic intensity and its current mark is
independent of that past. This remains valid after the other future
B points are conditioned on, since those future increments are also
independent of the original/A past.

After the physical mark, supply the COMPLETE original/A posthistory.
The now-past fresh B/q label carries no further future information.
The payoff F is unchanged by relabeling B as REST. Hence the postjump
conditional payoff is the value of the SAME martingale M^C at the
corresponding REST posthistory. The no-extra-atom value uses M_(u-)^C.
For the FULL marked clock, the incoming pair g(C+delta_z) and g(C),
z=(u,q,w), is therefore the common conditional average of this post/pre
pair over the original histories, with w held fixed. For the coarser
q clock one additionally averages w according to J(dw|q), by the same
conditional Jensen argument. The full marked case is proved first.

This statement is understood on the joint Campbell measure. PRV2's
exact fresh-seed identity transfers null sets from the actual REST
histories to the inserted-B histories; no arbitrary conditional version
is evaluated at an unsupported counterfactual state. The physical path
and all later control responses are retained.

For the entropy Bregman function

    Psi(x,y)=x log(x/y)-x+y,    x,y>0,

joint convexity and the preceding common averaging give

    Psi(g(C+delta_z),g(C))
       <= E_B-Palm[Psi(M_u^C,M_(u-)^C)
                                  | H_s,C,z].       (FCE4)

Integrate over z=(u,q,w) and the no-extra clock, with intensity
nu(dz)=du J(dq,dw). The exact B/REST fresh-seed
identity PRV2, together with j<=c r, then yields

    D_C(g):=E_C integral Psi(g(C+delta_z),g(C)) nu(dz)
       <=c E_C E[sum_(s<u<=T,REST)
                         Psi(M_u^C,M_(u-)^C) | C].   (FCE5)

This is the interior-atom analogue of the incoming comparison used for
RCI11. It is NOT an inverse Poisson inequality for an arbitrary bounded
function of the clock. The physical payoff's label invariance and the
remaining actual REST channel are essential.

## FCE3. The posterior martingale pays the exact entropy remainder

Apply the jump Ito formula to Phi(M)=M log M under each conditional
clock law. The bounded positive martingale term has zero expectation.
Any continuous martingale contribution is nonnegative. Consequently

    E[sum_(REST) Psi(M_u^C,M_(u-)^C) | C]
         <=E[F log F | C]-g(C)log g(C).

Averaging over the clock and restoring the initial conditional mean
shows

    D_C(g)<=c [Ent_s(F)-Ent_C(g)].                    (FCE6)

In particular the add-one entropy integral is finite. It has been paid
by the entropy still hidden from the fresh clock, not merely by a bound
on the terminal payoff.

## FCE4. The Poisson entropy inequality and strict coefficient

For a positive bounded functional g of a Poisson random measure,

    Ent_C(g)<=E_C integral Psi(g(C+delta_z),g(C))nu(dz)
              =D_C(g).                              (FCE7)

For completeness, in finite intensity this follows by revealing the
Poisson points in chronological order. The Doob martingale of g has
entropy increments equal to the expected sum of its jump Bregmans.
Its post/pre pair at a specified point is a common conditional average
of (g(C+delta_z),g(C)) over the unobserved future configuration. Joint
convexity of Psi and the deterministic Poisson compensator give FCE7.
For a sigma-finite clock, condition successively on increasing finite
bands. Conditional Jensen bounds each finite-band add-one Bregman by
the full-clock one; bounded martingale convergence passes the entropy
and proves the same inequality.

Primary source checked directly for the exact orientation of FCE7:
Liming Wu, *A new modified logarithmic Sobolev inequality for Poisson
point processes and several applications*, Probability Theory and
Related Fields 118 (2000), 427--438, Theorem 1.1, equation (1.2),
printed page 430. DOI in the paper: 10.1007/s004400000089.
Publisher PDF:
https://link.springer.com/content/pdf/10.1007/PL00008749.pdf .
Its integrand is exactly Phi(g+)-Phi(g)-Phi'(g)(g+-g)=Psi(g+,g).

Combining FCE6 and FCE7 gives

    Ent_C(g)<=c[Ent_s(F)-Ent_C(g)],

which is FCE2. Replacing F by F+epsilon and letting epsilon decrease
to zero proves the bounded nonnegative case. Truncation also extends
it to nonnegative F with finite entropy, when needed. Replacing Psi
by the squared difference and FCE7 by the Poisson Poincare inequality
proves FCE3 through the identical posterior-energy remainder.

The same argument supplies the useful intermediate bound FCE5--6 for
interior add-one responses. For a bounded future-birth potential it is
a structured Poisson-influence estimate. It does not bound an atom-time
derivative of that response.

## FCE5. The constant is sharp already for a constant Poisson row

Take no A channel and independent constant-rate Poisson counts N_B,N_R
with rates j,r, so the original physical count is N=N_B+N_R. For
F=exp(a N), a!=0, the clock posterior is

    g(N_B)=exp(a N_B) exp(r(T-s)(exp(a)-1)).

Direct Poisson moment calculation gives

    Ent_C(g)/Ent(F)=j/(j+r)=c/(1+c).

Bounded truncations approach the same ratio, so FCE2's coefficient cannot
be uniformly improved under only FCE1. For the quadratic statement,
F=N gives the exact variance ratio j/(j+r).

## FCE6. Exact placement and the missing endpoint comparison

For physical current weights G_s and Z_h(s), F is already H_s-measurable.
The future clock is independent of H_s, so its additional posterior
entropy is zero. FCE2 gives no new control of their spatial entropy.
For terminal Doob weights it can contract the part of their entropy
revealed by the future fresh clock, including the bounded future-birth
remainder. This is a valid but different quantity from the full
fine-observation entropy in RDG.

In particular conditioning on a TERMINAL physical endpoint generally
changes the law of the clock from its Poisson reference. FCE7 cannot
then be reused without a new argument. Likewise an auxiliary Gaussian
observation whose covariance is built from C is not invariant under
B/REST relabeling. Such an observation cannot be inserted into F while
citing FCE1--2.

The conditional endpoint gap

    Ent(E[F|Y,C])-Ent(E[F|Y])

is therefore not bounded by FCE2 merely because the marginal clock
entropy Ent(E[F|C]) is contracted. Conditioning on Y can create a
clock/payoff dependence absent from either marginal. A proof that uses
theta<1 in RDG must exhibit an exact identity placing ITS SAME fine and
coarse priors in FCE2; no such identity is established in this note.
The original unrestricted Holder question remains unresolved.

## FCE7. Future-path conditioning can destroy the same strict coefficient

There is an exact calibration inside the constant additive stable law.
Choose a finite annulus and a finite time block, and select the fresh B
channel as the constant fraction theta in (0,1) of the stable row. Take
A=0, so j/rest=theta/(1-theta) and FCE2's coefficient is exactly theta.
Let Y be the future physical-path event that the chosen block contains
exactly N annular marks and that all their signs agree. This event has
positive probability. Let I be their common sign on Y; define I by the
first annular sign, with any fixed convention outside Y.

Both I and Y are functions of the original unmarked physical jump path,
so they are invariant under every fresh B/REST relabeling. Conditional
on Y, symmetry makes I a fair bit. The number of retained B marks in
the block is Binomial(N,theta), independent of I. If this number is
positive, the retained clock reveals I exactly. If it is zero, the
remaining retained clock is independent of I: disjoint Poisson blocks
are independent, and the conditioning treats the two signs symmetrically.
Consequently

    I(I; C | Y=1) = [1-(1-theta)^N] log 2.            (FCE8)

Equivalently, for F=2*1_(I=+) under the conditional law given Y=1,
the ratio of clock-posterior entropy to full entropy is
1-(1-theta)^N. It approaches one and exceeds theta for N>1.

Thus FCE2 cannot be reconditioned on an arbitrary future physical-path
observable while retaining its same coefficient, even for an actual
additive stable process and fresh categories. The event Y here is a
path observable, not asserted to be a terminal phase coordinate. The
example calibrates exactly the conditioning step that FCE6 leaves
unpaid; it is not a counterexample to the original kinetic estimate.

## FCE8. A terminal-velocity calibration in the bounded-jump stable class

The full-mark conditioning obstruction already occurs after conditioning
on a coarse TERMINAL VELOCITY event in an actual additive kinetic law.
This paragraph concerns the full marked B clock, not an unmarked Gaussian
variance clock whose labels omit the physical signs.

Let V_0=X_0=0, X'=V, and take the constant truncated stable row

    K(dw)=kappa |w|^(-1-sigma)1_(|w|<=1)dw,
    0<sigma<2.

Select B by fresh constant-fraction thinning theta in (0,1), and take
A=0. Thus j=theta K, REST=(1-theta)K, exactly the bounded-jump auxiliary
stable class. Fix N>=2 and 0<delta<1/4. For T decreasing to zero let

    Y_T={ |V_T| belongs to [N-delta,N-delta/2] },
    I_T=sign(V_T) on Y_T.

Symmetry makes I_T a fair bit conditional on Y_T. Split V=S+J at a
fixed tiny epsilon>0, where J contains the compound-Poisson marks
|w|>epsilon and S contains the compensated smaller marks. They are
independent in this additive constant-row example.

For z>0, the small component has exponential moment bounded by

    log E exp(z S_T)
       =T integral_(|w|<=epsilon) (cosh(zw)-1)K(dw)
       <=C T z^2 epsilon^(2-sigma) exp(z epsilon).

With z=log(1/T)/(2epsilon), Chernoff gives, for fixed a>0,

    P(|S_T|>a)<=C_a T^(a/(2epsilon))                 (FCE9)

for all sufficiently small T. Choose epsilon so small that the exponent
at a=1-delta exceeds N+1. If J has at most N-1 marks, or exactly N marks
with mixed signs, its absolute terminal sum is at most N-1. Hence Y_T
in either case requires |S_T|>=1-delta, and has probability O(T^(N+1)).
The probability that J has more than N marks is also O(T^(N+1)), since
its fixed epsilon-dependent rate is finite.

On the other hand P(Y_T)>=c_N T^N. To see this, prescribe exactly N
positive marks in a small neighborhood of 1-3delta/(4N), whose sum is
strictly inside the positive target interval, and require S_T smaller
than its fixed margin. The latter event has probability tending to one.
The negative reflected event has the same positive asymptotic order.
Consequently, conditional on Y_T, with probability tending to one there
are exactly N macroscopic marks and all have sign I_T.

Fresh constant-fraction thinning is independent of the original path.
Therefore at least one of these N marks is retained with probability
1-(1-theta)^N. Whenever a retained macro mark exists, its sign estimates
I_T with conditional error tending to zero. Let E_T be the event that
the retained clock contains such a macro mark. Binary conditional-entropy
bounds then give

    liminf_(T->0) I(I_T; C | Y_T)
          >=[1-(1-theta)^N] log 2.                   (FCE10)

Indeed P(E_T|Y_T) tends to that number, the sign error on E_T tends to
zero, and H(I_T|C,Y_T) is at most
P(E_T^c|Y_T)log2 plus the vanishing binary error entropy on E_T.
For N>1 the right side of FCE10 is strictly greater than theta log2.
Averaging the two indicator-payoff entropy inequalities would contradict
this if FCE2 could be reconditioned on Y_T with its same coefficient.

Thus a coarse terminal-velocity conditioning can destroy that coefficient
even under a constant actual truncated stable row. The original global
stable tails are not claimed here; this is the exact bounded-jump class
already used in the retained-clock reduction. It does not produce a
singular occupation or refute the original Holder estimate.
