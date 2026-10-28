# Uniform Riccati explosion and the remaining harmonic outflow trace

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: written auxiliary proof, author checked; root reconstruction requested.
The stochastic lemma applies to every existing actual predictable law in its
stated class. It does not assert existence or uniqueness for every prescribed
Borel state-dependent kernel. The harmonic application retains that distinction.

## REX1. Actual law and deterministic path equation

Fix a>0, 0<sigma<2, and 0<lambda<=Lambda. Let M be a real càdlàg
semimartingale on [0,infinity), with no continuous martingale part,
zero symmetric-truncation drift, and predictable even jump density k_t(w)
such that

       lambda |w|^(-1-sigma)<=k_t(w)<=Lambda |w|^(-1-sigma).

Assume M_0=0. Starting from any finite z0, solve the pathwise equation

       Z_t=z0+M_t+ integral_0^t a Z_s^2 ds                      (REX1.1)

up to its maximal lifetime zeta. Equivalently, Y=Z-M is the maximal
Carathéodory solution of Y'=a(Y+M)^2, Y_0=z0. The time coefficient M
is locally bounded and measurable, and the right side is locally
Lipschitz in Y, so this pathwise local solution is unique.

The jump characteristics may depend on the entire past of Z, and may
carry additional retained labels. If a process was originally given
only before zeta, the lemma can be used after extending its noise by
an independent admissible stable noise after zeta; no pre-explosion
statement changes. This paragraph is an extension convention, not an
existence theorem for a prescribed Borel generator.

There is p=p(a,sigma,lambda,Lambda)>0 such that, conditionally on any
alive starting history with finite Z,

       P(zeta<=3 | starting history)>=p.                      (REX1.2)

Consequently,

       P(zeta>3n)<=(1-p)^n,       E zeta<=3/p,                 (REX1.3)

and explosion is almost surely finite and only toward +infinity.

## REX2. The uniform noise estimate used in the proof

There is C=C(sigma,Lambda) such that for every stopping time S,
delta>0 and A>0,

       P(sup_(0<=u<=delta)|M_(S+u)-M_S|>A | F_S)
                           <= C delta A^(-sigma).            (REX2.1)

Truncate jumps at A/4. The rate of larger jumps is at most
C A^(-sigma), while the quadratic-variation rate of the compensated
smaller jumps is at most C A^(2-sigma). Conditional counting and
Doob's square-martingale inequality give (REX2.1), after changing C.
All compensator first-moment corrections on finite annuli vanish by
evenness, so there is no hidden truncation drift. Large-jump first
moments at infinity are not used. The same estimate holds after
removing any fixed finite even channel, because the remaining
intensity is still even and obeys the same upper bound.

Choose A>=1 so large that C A^(-sigma)<=1/8.

## REX3. Bounded noise brings every negative start into one fixed region

On the first-unit-interval event sup_(t<=1)|M_t|<=A, which has
probability at least 7/8, either explosion has already occurred or

       Z_1>=-C0,       C0=max(3A,A+4/a).                      (REX3.1)

Indeed Y'=a(Y+M)^2>=0. Whenever Y<=-2A,
Y'>=aY^2/4. If it remains in that region until time t, integrating
( -1/Y)'=Y'/Y^2 gives Y_t>=-4/(at). If it has left that region,
monotonicity gives Y_t>=-2A. At t=1, subtract at most A for M_1.
The argument is uniform over arbitrarily negative finite z0.

## REX4. One original positive marked jump creates a large state

Choose B sufficiently large that

       B>=2(C0+A),       B>=4A,       B>=8/a,

and that the rate q below is at most one. On the next unit interval
mark the fixed even channel

       J(w)=(lambda/2) 1_(B<|w|<2B)|w|^(-1-sigma),
       q=integral J(w)dw
         =lambda(1-2^(-sigma))B^(-sigma)/sigma >0.             (REX4.1)

This is a channel of ORIGINAL jumps, dominated pointwise by k_t.
Independent jump marks extract it. Its marked counting process has
deterministic intensity q and mark distribution J/q; in particular
it is a Poisson point process relative to the enlarged filtration.

Let T be its first time in this waiting interval. Removing the
entire even channel by the mean-one likelihood

       dQ/dP = exp(q) 1_(no selected mark in the unit interval)

leaves intensity k-J and zero symmetric drift. This is a bounded
absolute-continuity change, not an asserted independence of the
residual dynamics from future marks. Its restrictions to earlier
times have likelihood exp(qt)1_(T>t), since a deterministic Poisson
compensator gives the usual conditional no-mark probability.

For every predictable pre-mark path event H_t, first-mark
compensation gives the exact identity

       E_P[1_(T<=1, positive mark) H_T]
          =(q/2) integral_0^1 exp(-qt) E_Q[H_t] dt.           (REX4.2)

Take H_t to be the event that residual noise since the beginning
of this interval has stayed in [-A,A] up to t. On a no-mark
history it equals the actual pre-mark noise. By (REX2.1),
E_Q H_t>=7/8. Therefore the event of one first positive selected
mark before time one with this pre-mark noise control has probability
at least

       (7/16)(1-exp(-q)).                                    (REX4.3)

If the process is alive, its nonnegative drift and (REX3.1) imply
that just before this mark Z>=-C0-A. The mark is at least B, so

       Z_T>=B-C0-A>=B/2.                                    (REX4.4)

If explosion has already occurred, success has already been obtained.
One can retain the independent post-explosion noise extension when
using (REX4.2); it affects neither this dichotomy nor pre-explosion
probabilities. This avoids conditioning on a hypothetical surviving
path as if it had an independent residual law.

## REX5. Large positive states explode on the next controlled segment

Given the history at the positive mark, put delta2=8/(aB)<=1.
The event

       sup_(0<=u<=delta2)|M_(T+u)-M_T|<=A

has conditional probability at least 7/8, again by (REX2.1).
On this event, subtract the post-mark noise from Z and denote the
result by Y. It starts at Y_0=Z_T>=B/2>=2A, is nondecreasing,
and satisfies Y'>=aY^2/4. It must therefore explode by time

       4/(aY_0)<=8/(aB)=delta2.

Multiplying the three conditional lower bounds gives a valid
uniform success probability at least

       (343/1024)(1-exp(-q)).

For example p=(1/8)(1-exp(-q)) is a convenient conservative choice.
The total duration is at most 1+1+delta2<=3.

The construction is conditional on the starting filtration and
uses only deterministic characteristic bounds. Repeating it in
successive deterministic blocks gives (REX1.3) without any strong
Markov or uniqueness assertion.

Finally, on every finite time interval M is bounded. The pathwise
variable Y=Z-M is nondecreasing. If its maximal lifetime is finite
and Y stayed bounded, the local ODE continuation theorem would
extend it. Hence Y->+infinity and therefore Z->+infinity at every
finite explosion. Negative explosion is impossible.

## REX6. Harmonic consequence with one outflow trace

Suppose bounded F in C2(R) has an actual law of the preceding type
from each starting point z, and along that law

       L_(k_t)F(Z_t)+a Z_t^2 F'(Z_t)=0
                         for dt-a.e. t<zeta.                 (REX6.1)

The selected predictable kernel may differ between starting points.
Local Itô formulas make F(Z) a bounded local martingale before
explosion. For tau_R=inf{t:|Z_t|>=R}, bounded optional stopping gives

       F(z)=E_z F(Z_(tau_R)).                                (REX6.2)

These stopping times tend to zeta. Since the noise is bounded up to
finite explosion and the drift integral is nonnegative, negative
exits are eventually impossible on each path; hence
Z_(tau_R)->+infinity almost surely.

If the SINGLE outflow limit lim_(z->+infinity)F(z)=ell exists,
bounded convergence in (REX6.2) gives F(z)=ell for every z. No
negative-infinity trace is needed. This improves the endpoint
requirement of the analytic MKF4 argument, at the cost of the
explicit actual-realization premise (REX6.1).

For a profile with a fixed smooth kernel the usual local process
construction supplies this premise. For a general Pucci sandwich,
one must supply an appropriate actual relaxed-control realization;
the present note does not silently identify a common Borel forward
coefficient with a unique Markov process.

## REX7. Explosion alone does not settle an oscillatory outflow trace

Bounded martingale convergence supplies a random terminal value of
F(Z_t) as t increases to zeta. Without a deterministic +infinity
trace, (REX6.2) only identifies F(z) with the expectation of that
terminal value. It does not show that the value is the same for
different starting states or paths.

The following elementary path example pinpoints a gap in a purely
topological argument. It is NOT a stable-noise counterexample.
Let epsilon_n=2^(-n-4), start Z_0=1/2, follow Z'=aZ^2, and whenever
the path first reaches n-epsilon_n, jump immediately to
n+epsilon_n. Between these jumps retain the same Riccati ODE.
The additive forcing is

       M_t=sum_n 2 epsilon_n 1_(t>=t_n),

a bounded càdlàg finite-variation path, with a finite limit at its
finite explosion time. Its jumps tend to zero. Choose a smooth
bump of height one supported inside each
(n-epsilon_n/2,n+epsilon_n/2), and let F be their locally finite
sum. Then F is bounded C-infinity, has no limit at +infinity, but
F(Z_t)=0 along the whole exploding path. Each nonzero bump is
skipped by a jump, despite the bounded additive noise and its
vanishing jump sizes near explosion.

Thus a rigorous exclusion of oscillatory tails needs additional
information from the ACTUAL stable dynamics or from the profile
equation, such as a quantitative probability of visiting narrow
high/low intervals or an outflow regularity estimate. The example
has neither an even stable compensator nor harmonicity (REX6.1),
so it refutes only the proposed inference from explosion and path
continuity properties alone. Explosion alone does not settle the
oscillatory-tail profile problem. The next section supplies an additional
crossing estimate below order one; orders sigma>=1 remain outside it.

## REX8. Below order one, high levels are reached continuously with high probability

Assume now 0<sigma<1, and retain all actual-law assumptions of REX1.
Let tau_R=inf{t:Z_t>=R}, with R larger than twice the positive part
of the starting point. There are structural constants C and R_* such
that for R>=R_*,

       P_z(Z_(tau_R) != R)<=C R^(-sigma).                     (REX8.1)

This is a statement about the actual process with arbitrary predictable
coefficients, not a frozen Levy approximation. The bound is uniform in
the starting state subject to z<R/2. The process reaches tau_R before
its almost surely finite explosion, so the stopped value is defined.

### A stopped noise bound

The proof of (REX2.1), stopped at any S+tau with finite conditional
mean duration, also gives

       P(sup_(0<=u<=tau)|M_(S+u)-M_S|>r | F_S)
          <= C r^(-sigma) E(tau | F_S).                     (REX8.2)

The large-jump expected count is bounded by the conditional mean
duration times its deterministic rate. The small compensated
martingale's terminal second moment has the same factor; stopped
Doob inequality completes the proof. Taking tau to be the remaining
lifetime and using (REX1.3) makes the right side at most C r^(-sigma),
uniformly over alive starting histories.

### The singular occupation barrier near a high upper level

Put theta=1-sigma>0 and define the bounded nonnegative function

       V_R(z)=min((R-z)_+^theta, R^theta).

For R/4<z<R, write y=R-z. Then V_R'(z)=-theta y^(-sigma).
Because sigma<1, the velocity noise is a finite-variation pure-jump
process with zero continuous drift under the raw-jump convention.
The generator therefore uses the ordinary absolutely convergent
increment integral for locally Lipschitz bounded tests at these
interior points.

Positive increments of V_R come only from negative jumps w=-u.
Concavity and the cap imply

       V_R(z-u)-V_R(z)<=theta y^(-sigma) u,   0<u<=R,
       V_R(z-u)-V_R(z)<=R^theta,             u>R.

Discarding all negative increments, the stable upper bound gives

       L_k V_R(z)
         <= Lambda theta y^(-sigma) integral_0^R u^(-sigma)du
                         + Lambda R^theta integral_R^infinity u^(-1-sigma)du
         <= Lambda(1+1/sigma) R^(1-sigma) y^(-sigma).          (REX8.3)

Here y<R was used in the last tail comparison. Meanwhile,

       a z^2 V_R'(z)<=-(a theta/16)R^2 y^(-sigma).

For all sufficiently large R, uniformly over every allowed k,

       (L_k+a z^2 partial_z)V_R(z)
                    <=-(a theta/32)R^2 (R-z)^(-sigma).       (REX8.4)

Start from any state in [R/2,R), and stop on leaving (R/4,R).
Dynkin's formula and nonnegativity of the stopped V_R yield

       E integral_0^exit (R-Z_t)^(-sigma)dt
                    <=[32/(a theta)] R^(-1-sigma).          (REX8.5)

For completeness, apply the formula first before leaving
(R/4,R-epsilon). V_R is C2 near the live region and bounded on all
receiving states; its two exterior corners may be approximated in
the integrable jump tails. The stopped formula therefore applies.
Nonnegativity gives the same uniform bound. Let epsilon decrease to
zero and then remove a deterministic time cutoff by monotone
convergence. The increasing exit times converge to exit from
(R/4,R): an apparent first approach to R followed at that announced
time by an inward jump has probability zero, because the jump
compensator has no time atoms. No boundary differentiability of V_R
at R is assumed.

The rate of a positive jump from z<R to [R,infinity) is at most
(Lambda/sigma)(R-z)^(-sigma). The stopped Levy-system identity and
(REX8.5) consequently show

       P(upper exit by a jump)<=C R^(-1-sigma).              (REX8.6)

This estimates the first exit from the interval, counting its exit
jump when present. It does not identify a spatially smoothed law
with a pointwise hitting law.

### Entrance and lower-exit errors

From the original starting state z<R/2, let S=inf{t:Z_t>=R/2}.
An overshoot to Z_S>=R requires a positive jump of size at least
R/2. Its probability is at most the expected number of such jumps
before zeta, hence at most C R^(-sigma) E zeta<=C R^(-sigma).
Apart from this event, Z_S is in [R/2,R).

Condition on this entrance history. Exiting (R/4,R) through the
lower side requires a subsequent noise displacement at most -R/4,
because the integral drift in (REX1.1) is nonnegative. Bound this
event by (REX8.2) up to the remaining lifetime. Its conditional
probability is at most C R^(-sigma).

On the complement of the entrance-overshoot, lower-exit and
upper-jump-exit events, the first passage to [R,infinity) is
continuous and Z_(tau_R)=R. Combining the three bounds proves
(REX8.1). A jump landing exactly at R has probability zero, by the
Lebesgue jump density, so this language is unambiguous.

### Bounded harmonic profiles need no assumed trace at sigma<1

Under the actual harmonic realization premise (REX6.1), bounded
optional stopping at tau_R and (REX8.1) give

       |F(z)-F(R)|<=2||F||_infinity C R^(-sigma).             (REX8.7)

For any two fixed starting points, let R tend to infinity. The
same F(R) occurs for both laws, even if their predictable controls
or martingale selections differ. Hence F is constant. In
particular, the +infinity trace is now a conclusion rather than an
input for these subunit orders.

This proof does not extend to sigma>=1: the positive-jump variation
integral integral_0^R u^(-sigma)du in (REX8.3) diverges, and the
nonnegative barrier exponent theta ceases to be positive. A different
outflow estimate is needed there. This limitation is mathematical,
not a statement that the remaining profile or original kinetic
problem has a counterexample.
