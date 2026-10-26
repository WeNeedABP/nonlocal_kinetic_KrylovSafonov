# All original uniform marks pay virtual birth colors by a Poisson tail budget

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: written auxiliary proof, self-checked; independent audit requested.
The parent suggested the uncapped Poisson-count product calculation after
the author's regularized f log f calculation gave the weaker logarithmic
bound. No projected-overlap lower bound or target theorem is claimed.

Inputs read completely: `single_reset_entropy_transfer_20261025c.md`
(one added tagged reset and entropy change of measure),
`linear_fiber_deficit_observation_20261026.md` (LFD, full original uniform
first-event channel), SCI, SRE's actual boundary-injected receiver interface,
and ESO. The distinction here is that ALL original uniform marks are
counted, without stopping the channel after its first mark. This directly
pays every virtual birth along the original occupation. There is no
change of path law, likelihood, or optional identity under future survival.

## PMB1. Original channel and exact stopped product identity

Let 0<=F<=1 be an actual original low color f, or high deficit 1-f,
along one parent path, up to a stop tau<=T retaining its terminal overshoot.
Assume the existing original Dynkin interface

    dF=dM+b dr,       |b|<=e,       E F_0<=c,
    delta:=c+eT,      E F_tau<=delta.

All initial/source quantities refer to the original law. For compact
source and receiving velocity sets J_0,J, let H be a bounded probability
density supported in J. Choose q>0 such that

    q H(u) <= K(r,x,v,u)       for v in J_0, u in J.

The stable lower bound permits a structural q: if D exceeds the diameter
of J union J_0, take q||H||infinity<=lambda D^(-d-sigma).
The diagonal point is immaterial. As in LFD, this finite channel can be
split from a full-baseline SCI approximant without changing its marginal
kernel or compensated drift. A constant-rate Poisson candidate clock and
fresh H marks realize the channel while active. It may be predictably
disabled, including by the parent stop.

Let N_r count ALL such original marks up to r wedge tau, including a mark
which triggers tau. Its count is bounded pathwise by a rate-q candidate
Poisson count on [0,T]. Write

    B = E sum_(tag times s<=tau) F_s
      = E int_0^tau q [int H(u) f_color(r,X_r,u) du] dr.   (PMB1.1)

The last equality is the original marked compensator. The receiver in
that expression is the actual post-jump color, at the same clock and
position. For an extra predictable gate, insert it on both sides.

The semimartingale product rule gives exactly

    B = E[F_tau N_tau] - E int_0^tau N_(r-) b_r dr.        (PMB1.2)

Indeed, at a tag, F_- DeltaN+DeltaF DeltaN=F_post. Between tags the
product has the term N_- dF. N_0=0. To justify expectations, first stop
at the nth tag, where N_- is bounded. Then let n increase: all endpoint,
tag-sum and drift terms are dominated by constants times the candidate
count, which is integrable. No unsupported product bound involving
N^2 times the unbounded original Gamma is needed.

Since E N_(r wedge tau)<=qr,

    |E int_0^tau N_- b dr| <= e q T^2/2 <= (qT/2)delta.   (PMB1.3)

This exact product identity is the gain over the already established
first-event observation estimate: the number of retained tags is unbounded
but has a structural Poisson tail.

## PMB2. The optimal count-only upper envelope

For mu=qT, let P_mu be a Poisson random variable of mean mu and define

    Omega_mu(delta)
      := inf_(n=0,1,2,...) { n delta + E(P_mu-n)_+ }.       (PMB2.1)

For any coupling of 0<=G<=1 and a count N dominated by P_mu, with
E G<=delta, the pointwise inequality

    NG <= n G+(N-n)_+

proves E NG<=Omega_mu(delta). No independence between G and the count
is assumed. Hence

    B <= Omega_(qT)(delta)+(qT/2)delta.                   (PMB2.2)

The expectation in (PMB2.1) is explicit:

    E(P_mu-n)_+
      = mu P(P_mu>=n)-n P(P_mu>=n+1).

For every fixed finite upper bound M on mu there is C_M such that, for
0<delta<=1/2,

    Omega_mu(delta)
      <= C_M delta [1+L/log(e+L)],    L=log(e/delta).      (PMB2.3)

One proof uses domination by P_M and
E(P_M-n)_+<=M P(P_M>=n). For n>M, the Chernoff bound is
P(P_M>=n)<=(eM/n)^n. At sufficiently large L, choosing
n=ceil(4L/log L) makes n log(n/(eM))>=2L. Thus the tail costs O_M(delta^2)
and n delta costs O_M(delta L/log L). Enlarging C_M covers the bounded
remaining range of L. The exact envelope (PMB2.1), rather than this
asymptotic choice, is available whenever numerical constants matter.

There is also a convenient closed upper bound, independently reconstructed
by the parent and `/root/clock_hessian/general_prior_passive`. For
0<delta<1 set L_0=log(1/delta). Then

    Omega_mu(delta)
      <= delta inf_(theta>0) [L_0+mu(e^theta-1)]/theta
      <= min{mu, 2delta L_0/log(1+L_0/mu)}.                (PMB2.4)

For the first inequality, enlarge any 0<=G<=1 with E G<=delta to a
variable G' in [G,1] with E G'=delta, by adding a constant multiple of
1-G. The density G'/delta has relative entropy at most L_0 because
G'<=1. The entropy variational inequality and Poisson exponential moment
therefore give

    E GN <= E G'N <= delta[L_0+mu(e^theta-1)]/theta.

Choose theta=log(1+L_0/mu) for the explicit term, and use E NG<=mu for
the other term. The discrete envelope (PMB2.1) is the optimal count-only
bound: maximize E[P_mu G] by filling the largest count levels first, with
a fractional last level. Its supporting lines are precisely the integer-n
lines in (PMB2.1). Applying the same entropy argument to these optimizers
proves the stated bound for Omega itself. At delta=1 the variational
expression has limit mu; the explicit second term has limit 2mu, so its
minimum with mu has the correct continuous value mu. At delta=0 both
upper bounds have continuous value zero.

The asymptotic order delta log(1/delta)/log log(1/delta) cannot be
improved using only the Poisson count and E G<=delta. Take
G=1_{P_mu>=n}; then E[P_mu G]>=n delta_n, where
delta_n=P(P_mu>=n), and log(1/delta_n) is asymptotic to n log n for fixed
mu>0. This is sharpness of the abstract count envelope, not a construction
of kinetic PDE colors. Even the bounded Doob martingale of this terminal
indicator realizes the corresponding generic martingale example.

The case delta=0 follows directly: F_tau=0 almost surely, e=0, and
(PMB1.2) gives B=0. Define the right side of (PMB2.3) as zero there.

## PMB3. Pure cutoffs and finite injection mass

For a pure receiving cutoff K^epsilon=1_{|u-v|>epsilon}K, the FULL H
channel is not subordinate to K^epsilon. Instead reserve the original
channel

    q H(u)1_{|u-v|>epsilon}.

It is obtained by an additional predictable thinning of the same rate-q
uniform candidate clock. PMB1--PMB2 apply to its count and its truncated
birth integral. The omitted full birth integral is at most

    q T ||H||infinity |B_1| epsilon^d.                    (PMB3.1)

For the SCI full-baseline approximation there is no receiving hole and
no such error. In the pure-cutoff case e includes the individual classical
consistency error; the extra term in (PMB3.1) is retained until that
individual cutoff is chosen. It must not be silently omitted.

The same argument applies to a finite predictable injection population
with total expected mass m<=1. Let c be its total initial first color
cost and delta=c+eTm. Integrate the stopped product identity over the
injection law. Equivalently, normalize the finite mixture of parent-path
laws to a probability by adding an absent dummy path of weight 1-m,
whose F and N are zero. The terminal expected color is at most delta,
and every real path has a rate-q candidate count over at most T units
of time. Thus (PMB2.2) still holds, with source error at most
e m q T^2/2 <=(qT/2)delta. The omitted-hole cost becomes
q T m ||H||infinity |B_1| epsilon^d.

This mixture is an unconditional integration over predictable births.
It does not condition on a future favorable source record. The original
source essential norm and exact terminal values are supplied by SCI/SRE.

## PMB4. Every virtual birth, and finitely many generations

Along the same original parent occupation, create VIRTUAL children with
fresh receiving velocity law H and predictable rate at most gamma. Each
child starts at the parent's actual time and position and then follows
its own original receiving dynamics with fresh randomness. The parent
path is not reset or otherwise modified by these births.

The total first birth color cost c_child is bounded by gamma/q times the
full original q-channel birth integral. Therefore

    c_child <= (gamma/q)[Omega_(qT)(delta)+(qT/2)delta]
                  +gamma T m ||H||infinity |B_1|epsilon^d. (PMB4.1)

The final term is absent for full-baseline parents. The formula also
allows birth densities dominated by gamma H, and applies separately to
low f and high 1-f colors. It improves the square-root first-color
payment obtained from quadratic energy alone.

If gamma T<=1, successive generations have total masses at most one.
Let delta_j=c_j+eT m_j be their first-color/source budgets, and use
compatible compact source/receiving regions so the same original channel
is available. The exact stopped first- and second-moment identities pay
each child's subsequent color occupation and Gamma from delta_j as in
SRE. Its source part satisfies

    eT m_(j+1)<=gamma T delta_j.

Thus, with full-baseline parents, or after retaining and choosing the
individual pure-cutoff errors for a fixed finite number of generations,

    delta_(j+1) <= C_* delta_j R(delta_j),
    R(delta)=1+log(e/delta)/log(e+log(e/delta)).             (PMB4.2)

Here C_* is structural and independent of the deficits. For each fixed
integer n and sufficiently small delta_0, monotonicity of the envelope
and of delta R(delta), together with the fact that R decreases as delta
increases, yields the explicit safe bound

    delta_n <= (max{C_*,1} R(delta_0))^n delta_0.          (PMB4.3)

The upper argument stays below the small-deficit threshold for any fixed
n once delta_0 is sufficiently small. Consequently all finitely many
virtual generations retain vanishing color and energy budgets. This is
a finite-generation assertion; it gives no uniform infinite-generation
estimate and no permission to choose n from an uncontrolled coefficient
or solution modulus.

## Exact remaining obligation

PMB pays repeated interior uniform-velocity launches on the actual source
clock without altering parent marginals or postulating receiving density
domination. It does not show that two such virtual populations have a
positive common projected (r,x) occupation. That geometric/analytic
overlap question still requires proof for arbitrary measurable t,x
dependence. This result supplies a stronger budget for investigating it,
not the missing overlap or final oscillation reduction.
