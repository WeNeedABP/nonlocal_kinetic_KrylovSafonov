# An exact invariant spatial label survives arbitrary finite Gaussian resets

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete auxiliary candidate; independent reconstruction requested.
This is an exact-law change of measure after LSP's zero-error limit. It is
not an estimate asserting that an alpha-small defect stays small under an
unbounded likelihood. Nor does it pass a measurable partition through a
weak law limit.

## FGR1. Setting and conclusion

Let P carry a conservative kinetic semimartingale on a finite interval
[0,T], with dX=V dt, no continuous velocity martingale, and predictable
increment-even velocity jump compensator K_t(w) dw dt satisfying

    lambda |w|^(-d-sigma)<=K_t(w)<=Lambda |w|^(-d-sigma).

The filtration retains a binary initial label I with both probabilities
positive. Suppose, as in LSP, one Borel function chi:[0,T]xR^d->{0,1}
satisfies

    I=chi(t,X_t) for dt tensor P-almost every (t,omega).  (FGR1.1)

Fix ANY finite rate q>0 and a strictly positive probability density gamma
on R^d, for example N(0,tau Id) with any fixed tau>0. There is a probability
Q equivalent to P on the entire terminal sigma field, with the SAME joint
initial distribution, under which the path has the original predictable
K_t plus the finite receiving-velocity-reset generator

    q integral [phi(x,v')-phi(x,v)] gamma(v')dv'.         (FGR1.2)

The original stable part K_t retains its exact even bounds. The total new
operator need not be even in increments; it is an auxiliary equivalent-law
construction, not a member claimed to satisfy the original target class.
The invariant partition (FGR1.1) remains exact under Q.

After adjoining independent jump marks, the additional reset events have
constant Poisson rate q, and their receiving velocities are independent
samples from gamma, independent of the pre-reset filtration. The actual
receiving population is therefore a spatial prior times gamma, including
when the prior is tagged by I. The original K_t evolution can depend on the
complete history, including every reset. No independence of its future
from the fresh reset is claimed.

## FGR2. Explicit likelihood, without an unproved uniform ratio bound

Write N(dt,dw) for the actual velocity jump measure under P and put

    J_t(w)=q gamma(V_(t-)+w),
    a_t(w)=J_t(w)/K_t(w).

Then a is predictable and nonnegative, and, pathwise,

    integral a_t(w) K_t(w)dw=q.                         (FGR2.1)

Although a may be unbounded over all possible states, no uniform bound is
needed. Compensation gives

    E_P integral_0^T integral a_t(w)N(dt,dw)=qT.

Thus the sum of a over actual jumps is finite almost surely. In particular
both the product below and its logarithm are well-defined and finite:

    U_t=product_(s<=t)(1+a_s(Delta V_s)),
    L_t=exp(-qt) U_t.                                  (FGR2.2)

There is no omitted small-jump compensation in this formula. The relevant
integral of a against the compensator is the finite quantity qt.

Here is a direct proof that E L_t=1, which avoids invoking an exponential
moment criterion not verified by the stable velocity tails. Expand the
nonnegative product as the sum over ordered distinct jump times:

    U_t=sum_(n>=0) U_n(t),
    U_0=1,
    U_n(t)=integral_(0,t] U_(n-1)(s-) a_s(w) N(ds,dw).

The formula follows first for finitely many jumps, then for their increasing
exhaustions by monotone convergence. Predictability and (FGR2.1) give

    E U_n(t)=q integral_0^t E U_(n-1)(s)ds=(qt)^n/n!.

Tonelli therefore proves E U_t=e^(qt). The same expansion conditional on
any earlier filtration time proves that L is a true martingale. Equivalently
L is the positive stochastic exponential of the compensated integral of a,
with mean one at every time. Conditional expansion at time zero gives
E[L_T|F_0]=1, so the joint initial law, including I, is unchanged.

Define dQ=L_T dP. Since L_T>0 almost surely, Q and P are equivalent. Also
L_T>=e^(-qT), a useful one-sided comparison; no bounded upper likelihood or
uniform transfer of small nonzero errors is asserted.

## FGR3. Check the new characteristics

The elementary jump change-of-measure calculation, by multiplying bounded
compensated jump tests by L and using their jump product, gives

    compensator_Q(N)=(1+a_t(w))K_t(w)dw dt
                    =[K_t(w)+J_t(w)]dw dt.             (FGR3.1)

The continuous covariance is unchanged. In any bounded truncation
convention h(w), the velocity drift gains integral h(w)J_t(w)dw. This
exactly cancels the truncation subtraction in the added jump generator,
leaving the uncompensated finite operator (FGR1.2). The transport dX=Vdt is
a pathwise identity and is unchanged by the measure change.

No global first moment for gamma is required for the bounded-test generator;
choosing Gaussian gamma gives all needed moments in any case. The stable
part keeps its original symmetric-truncation drift zero. Since Q is
absolutely continuous on the existing terminal path space, its paths remain
conservative on [0,T]; no separate existence or nonexplosion assumption for
a newly specified state-dependent equation is needed.

## FGR4. Genuine receiving Gaussian populations

Enlarge the space by independent uniforms marking actual jumps. Under Q,
mark a jump at pre-state V_(t-) and increment w as a reset with conditional
probability

    J_t(w)/(K_t(w)+J_t(w)).

The marked reset measure has compensator J_t(w)dw dt. In receiving variables
v'=V_(t-)+w this becomes the deterministic measure

    q gamma(v')dv' dt.                                 (FGR4.1)

The usual exponential generating-function argument for a counting random
measure with deterministic continuous compensator shows that this is a
Poisson random measure relative to the enlarged filtration. One can verify
it for disjoint receiving sets by testing their exponential counting
martingales; their conditional transforms are exactly those of independent
Poisson increments. Thus each reset's receiving velocity has distribution
gamma independently of its pre-event filtration. The complementary jump
measure still has compensator K_t(w)dw dt.

Because X is continuous and adapted, a Borel function of (t,X_t,I) is
predictable. Equivalence first preserves (FGR1.1), and (FGR4.1) then shows
that the equality also holds at reset times almost surely. For every
bounded predictable test H(t,X_t,I) and bounded test g(v'),

    E_Q sum_(reset s<=T) H(s,X_s,I) g(V_s)
       =q integral_0^T E_Q H(t,X_t,I)dt integral g(v')gamma(v')dv'.
                                                               (FGR4.2)

This is the exact product-receiver identity. It supplies actual fresh
Gaussian velocity populations, to which GFP's frozen receiver calculation
applies at their births. It does not say that the population stays a
product at later physical times.

For completeness, the marked no-reset sublaw is exactly

    Q(A and no reset on [0,T])=e^(-qT) P(A)             (FGR4.3)

for terminal events A depending on the original path variables. Conditional
on such a path, no reset has probability product(1+a)^(-1), which cancels
U_T in the likelihood. This is an exact renewal/no-reset identity, with all
history dependence retained in the original K_t.

## FGR5. What this does and does not settle

The construction shows that an exact limiting invariant spatial partition
must also survive arbitrary finite-rate Gaussian velocity resets. This is
a stronger exclusion test than the original stable law alone. There is no
small-probability receiving-mass penalty: q and the Gaussian variance may
be chosen as any fixed finite numbers after the exact partition is obtained.

It remains necessary to prove that the actual evolution from these fresh
product receivers cannot retain that partition. GFP by itself bounds a
frozen passive functional; AGC shows why adding fictitious Gaussian noise
to an arbitrary evolved prior incurs a genuine positive entropy charge.
FGR creates actual resets, but does not erase the live birth/evolution terms
in a renewal identity. Those terms still require an exact argument.

Likewise, taking q or the Gaussian variance to infinity and using only
weak convergence of path laws is insufficient. A fixed Borel chi can be
discontinuous on a set carrying an entire approximating law. Preservation
of I=chi(t,X_t) in such a limit needs a separate joint occupation-uniformity
or renormalization theorem. Neither equivalent laws for each finite q nor
topological accessibility supplies that missing assertion.
