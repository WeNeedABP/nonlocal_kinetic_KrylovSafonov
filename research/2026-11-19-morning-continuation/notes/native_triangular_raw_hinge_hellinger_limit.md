# THL32: the native triangular-array Hellinger limit

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: auxiliary functional limit and exact weighted-source identities.
The complete native current and its endpoint absorption remain open.

The limit of the actual growing raw-hinge optimizer is a WEIGHTED
Hellinger affinity. Its weights suppress the inward native heights.
The proof below uses the polynomial losses and the original finite-order
overshoot moments. It never introduces an exponential moment of a
prelimit raw field: that moment can be infinite under the full stable
tails. The backprojected Hellinger potentials have an exact L2 bound
under the weighted original source measures, even though the raw loss
does not have a uniform L2 bound under the unweighted live population.

## 1. Inputs, notation, and scope

Read inputs are RMO32,
`receiving_subquadratic_raw_optimizer_and_endpoint_log_bound.md`, blob
`7b2db2463e6aa4e2fad6881c1396a8e98f831071`; RRM32,
`receiving_centered_regularizer_raw_optimizer_moments.md`; and HTF32,
`native_hinge_safe_row_tube_posterior_feedback.md`, blob
`8c359688b21e016dd83c601d166f294e15687eb4`. RMO/RRM use the original
AHB/NPF finite-order overshoot moments and the real optimizer.

The exact one-receiver/Jensen principle predates this note: JFR31,
`../../2026-11-18-late-continuation/notes/root_shared_receiver_fenchel_jensen_decomposition.md`,
blob `d5296d9044b43a88d21bf6321aec3f7378963195`, with its independent
audit `6b0bc8477b39783f95dc9940d38e4338d66c7523`, was read completely.
Its no-double-spending warning remains in force. OBC28,
`../../2026-11-17-evening-continuation/notes/receiving_optimized_backprojection_finite_population_tests.md`,
blob `4ac49a73e5f7ca7e0181b43c849fdb0b28baa7ed`, already shows why
output integration and row maximization alone do not prove a favorable
current. Neither mechanism is claimed as new here.

Fix one physical time and one positive observation age. Let K be a
bounded, strictly positive continuous probability density on phase
space. The same argument applies to a fixed finite collection of ages;
no derivative or fine-age limit is implicit in this statement.

For n tending to infinity let alpha_n,delta_n tend to zero, let
Q_n>=3 be integers tending to infinity, and assume

    tau_n=2 Q_n alpha_n/delta_n -> tau in (0,infinity),
    0<tau_-<=tau_n<=tau_+,       2 e C_m tau_+<=1/2.   (THL1)

On the live original color-i population write the actual raw field as

    W_n=i+(1-2i)alpha_n Y_i,n.                        (THL2)

Let M_i,n be its joint subprobability on (z,Y_i,n). It is the ACTUAL
live population; the two colors are not refitted after observing y.
Assume phase tightness and the original outward moments

    int (Y_i,n^-)^k dM_i,n <=(C_m k)^k,
                          1<=k<=2 Q_n.               (THL3)

In the native application these are requested only below the original
stable moment ceiling, so `2 Q_n alpha_n<beta` is also required. They
are available along the usual logarithmic Q_n schedule. First remove
the classical regularization at fixed alpha_n by its actual-law
argument; THL3 does not reverse that limiting order.

Assume the live branches lie in `W_n<=g` for i=0 and `W_n>=1-g`
for i=1, with fixed g<1/2, and `delta_n+eta_n<1/2-g` eventually.
Thus for every decision a in `[-eta_n,delta_n+eta_n]` only its own
hinge can be active at each live sender. No receiver is being clipped
by this hypothesis; the present result is a statement about the live
snapshot functional, not its before-removal current.

## 2. The exact reparametrized loss uses polynomial powers

Set

    a=delta_n/2+delta_n s/(2 Q_n),
    J_n^s=[-Q_n(1+2eta_n/delta_n),
             Q_n(1+2eta_n/delta_n)].

The real loss `2^(Q_n-1) A_a(W_n)^Q_n` is EXACTLY

    l_i,n(s,Y)=(1/2)
       (1+[(-1)^i s-tau_n Y]/Q_n)_+^Q_n.             (THL4)

For every fixed M<infinity the moments THL3 imply

    sup_n sup_|s|<=M int l_i,n(s,Y)^2 dM_i,n
                                                    <=C_M. (THL5)

Indeed

    l_i,n(s,Y)^2
       <=(e^(2M)/4)(1+tau_+ Y^-/Q_n)^(2Q_n).

Expand the integer power. For k>=1 its integrated kth term is at most

    binom(2Q_n,k)(tau_+/Q_n)^k (C_m k)^k
                                      <=(2e C_m tau_+)^k.

The k=0 term is at most one. Summing the geometric series proves
THL5. This step needs moments only through 2Q_n, not an exponential
moment at stage n.

Two useful uniform tail bounds follow. By Cauchy--Schwarz and THL3
with k=2, the contribution to the L1 cost from Y<-R is at most
`C_M C_m/R`. On Y>R,

    l_i,n(s,Y)<=(1/2)exp(M-tau_- R),                  (THL6)

using `(1+x/Q)_+^Q<=exp(x)`. The right side is used only for positive
Y, where it decays. No integration of exp(tau_n Y^-) at stage n is
performed.

## 3. Joint compactification and limiting weights

After a subsequence, phase tightness and THL3 give weak convergence of
M_i,n on phase times the compactification `[-infinity,+infinity]` to
a finite measure M_i. There is no mass at Y=-infinity: THL3 with k=1
already excludes it uniformly. Mass at Y=+infinity is permitted and
will have weight zero. The total masses can also be made convergent.

Every fixed outward moment passes by truncated lower semicontinuous
tests. Hence the LIMIT measure has

    int (Y^-)^k dM_i <=(C_m k)^k   for every fixed k.  (THL7)

It follows by a nonnegative power series and `k^k/k!<=e^k` that the
limit has a small exponential outward moment. Define the finite
WEIGHTED LIMIT source measure

    nu_i(dz)=int exp(-tau Y) M_i(dz,dY),
    exp(-tau*(+infinity))=0,
    R_i=K*nu_i,          m_i=nu_i(phase).             (THL8)

THL1 is more than sufficient for this integrability. In contrast,
the expression `exp(-tau_n Y_i,n) M_i,n` need NOT define a finite
measure at any stage n and is not used.

On compact Y intervals, THL4 converges uniformly for bounded s to
`(1/2)exp((-1)^i s-tau Y)`. The negative tail is uniformly integrable
by THL5 and the preceding Cauchy--Schwarz estimate; the positive tail
is controlled by THL6. Therefore, at every output y and uniformly on
compact s intervals, the real candidate costs converge to

    C_n(s,y)=sum_i int K(y-z)l_i,n(s,Y)dM_i,n
       -> C(s,y)=(1/2)[exp(s)R_0(y)+exp(-s)R_1(y)].   (THL9)

For completeness, pointwise convergence on rational s follows first
by the tail splitting just proved. Each C_n is convex in s; convergence
of finite convex functions to the displayed continuous limit implies
uniform convergence on every compact s interval. Alternatively the
same moment calculation bounds their first derivatives there.

The centered costs converge in L1 in output. They converge pointwise
by THL9, and their total integrals converge by the same joint-measure
argument with K integrated to one. Scheffe's lemma applies to these
nonnegative functions:

    C_n(0,.) -> (R_0+R_1)/2 in L1(dy).              (THL10)

## 4. The ACTUAL minimizer and its risk

Let s_n(y) be any actual constrained minimizer of C_n on J_n^s.
Since J_n^s contains [-Q_n,Q_n], every fixed compact interval is
admissible eventually. If m_0,m_1>0, positivity of K gives R_i(y)>0.
The limiting function in THL9 is then strictly convex and coercive,
with unique minimizer

    s_*(y)=(1/2)log[R_1(y)/R_0(y)],
    inf_s C(s,y)=sqrt(R_0(y)R_1(y)).                 (THL11)

Choose M=M(y) so large that C(+-M,y)>C(0,y)+1. By THL9 the same
strict comparison holds at finite n. Convexity prevents any minimizer
from lying outside [-M,M]. Compact uniform convergence now gives
s_n(y)->s_*(y) and convergence of the minimum. This argument uses the
REAL optimizer, not a decision substituted after the limit.

If one limiting weighted mass is zero, take arbitrary fixed s in
THL9 and then let s tend toward the favorable end of the real line.
Nonnegativity and this limsup test give convergence of the minimum
to zero. Both cases yield

    B_n(y)=C_n(s_n(y),y) -> sqrt(R_0(y)R_1(y)),
    B_n -> sqrt(R_0 R_1) in L1(dy).                 (THL12)

The L1 conclusion follows from `0<=B_n<=C_n(0)` and THL10: the
centered envelopes are uniformly integrable and tight in output.
Pointwise convergence and these properties give L1 convergence.

The same conclusion holds for HTF's actual centered quadratic output
regularizer. Its constant part does not affect the decision, and its
nonconstant part in the s variable is

                   epsilon_o,n R_aux,n(y) s^2/(4Q_n^2).

Assume this coefficient tends to zero pointwise. It is nonnegative;
the centered decision has zero nonconstant penalty. The identical
coercivity argument applies, and the REAL cost at its regularized
optimizer remains bounded by C_n(0). Thus THL11--12 still hold for
the real functional. The auxiliary constant contribution, its current,
and every time/age face still have to be retained separately. This
functional limit does not erase them.

## 5. Exact backprojected Hellinger identities

These statements concern arbitrary finite positive measures nu_0,nu_1
and the same probability observation K; they do not require phase
densities. Assume BOTH masses m_0,m_1 are strictly positive, so each
R_i is positive everywhere and both multipliers below are strictly
positive and finite at each output. The zero-color risk case is covered
by Section 4 and is excluded from the multiplier identities. Put

    H=int sqrt(R_0 R_1)dy,
    gamma_i(y)=(1/2)sqrt(R_(1-i)(y)/R_i(y)),
    F_i(z)=int K(y-z)gamma_i(y)dy.                   (THL13)

All statements below use nonnegative integrals; extended values are
allowed before the identities prove the indicated source integrability.
Tonelli and Jensen give

    int F_i dnu_i=H/2,
    int F_i^2 dnu_i <=int R_i gamma_i^2dy=m_(1-i)/4. (THL14)

More generally for 1<=p<=2,

    int F_i^p dnu_i
       <=2^(-p)m_i^(1-p/2)m_(1-i)^(p/2).            (THL15)

The last step is Holder applied to
`R_i^(1-p/2)R_(1-i)^(p/2)`. Since `gamma_0 gamma_1=1/4` at each
output, Cauchy--Schwarz under the SAME probability K(y-z)dy gives

                       F_0(z)F_1(z)>=1/4.          (THL16)

When one F is infinite, this is read in the ordinary nonnegative
extended sense. In particular it is meaningful on the source-a.e.
finite sets supplied by THL14. These are weighted-source bounds.
They do not assert a uniform raw-loss L2 estimate under M_i; multiplying
by the native weight once again changes that measure and can destroy
the estimate, consistently with CMM/RMO.

## 6. The shared-receiver square and the exact remaining current

There is an additional graph distinction. The joint compactified limit
M_i(dz,dY) in Section 3 need not be supported on the graph of one
original height field. If mu_i is its phase marginal, the identity
`dnu_i/dmu_i=E[exp(-tau Y)|z]` defines an averaged amplitude squared,
but gives that amplitude no inherited original material equation,
source reserve, or true-receiver identity. Applying the following
fixed-amplitude calculation to THL8 would require an actual same-history
graph/current transfer. It cannot be obtained by merely choosing this
Radon--Nikodym square root.

Here take a fixed smooth positive amplitude g_i on an actual colored
population mu_i, so `nu_i=g_i^2 mu_i`. Work first on finite physical
mark annuli and on output restrictions where the displayed integrals
are finite. Hold the actual decision multipliers gamma_i fixed while
evaluating the sender and its true receiver. For one original mark,
write g=g_i(z), g'=g_i(z+D_0w), F=F_i(z), F'=F_i(z+D_0w).

The exact source-adjusted physical expression, AFTER output integration,
is

    F' g'^2-2F g g'+F g^2
      =F'(g'-g F/F')^2+g^2 F(1-F/F').               (THL17)

Thus its common-receiver infimum is `g^2 F(1-F/F')`. The receiver
g' is one original field value; it is not independently chosen for
each output. In a full actual generator identity this comes from

    T(g^2) F +L_q(g^2 F)
      =2g F (T+L_q)g
           +int q[F'g'^2-2Fgg'+Fg^2]nu(dw),          (THL18)

where material differentiation does not act on the frozen F. Explicit
time/output/observer derivatives are separate. Compensation is handled
by the paired even-row convention, or by first keeping a finite annulus
and passing only after the full signed terms have an integrable bound.

For a symmetric translation-invariant endpoint row b, its exact
Hellinger decision-regret is

    E_b=sum_i int nu_i(dz)L_b F_i(z)
       =(1/2)int dy int b(w)nu(dw) sqrt(R_0 R_1)(y)
          [sqrt(R_0(y+D_0w)/R_0(y))
             -sqrt(R_1(y+D_0w)/R_1(y))]^2 >=0.       (THL19)

To check it, apply the concavity chain identity to
`sqrt(R_0 R_1)`, then integrate its own translation generator to zero.
Equivalently use the exact optimized-decision regret before passing
annuli. Equation THL19 requires the usual finite-current passage if a
signed formula is used; its positive right side is defined by Tonelli.

Equations THL14, THL16, THL17, and THL19 identify a more structured
same-prior comparison than a pointwise inverse-kernel bound. They do
NOT prove that the shared square or HTF's narrow-tube current gain
pays THL19. A reverse-Poincare/conditional-variance or actual native
history estimate relating these precise terms remains necessary.
JFR31 already shows that a Jensen reserve and its improved backprojected
generator cannot both be spent as independent gains.

Finally, THL12 is NOT a passage of the complete physical current to an
exponential loss. Raw far tails, original true exits, positive source
atoms, and the first-gray receiving removal remain those of the actual
polynomial RHI/HTF ledger. Passing its generator would require uniform
integrability of the complete signed mark expression and retention of
its positive reserves; an exponential generator at fixed alpha is in
general inadmissible. The next executable test is THL17--19 on that
same native history with the actual source and output optimizer, not
an exponential change of the physical law.
