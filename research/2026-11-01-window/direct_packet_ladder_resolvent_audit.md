# Independent audit of the finite-ladder resolvent calibration

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Sources:

- `direct_packet_ladder_resolvent_probe.py`, blob
  `674f87542f2416859d433140939abb2f343c38eb`.
- `direct_packet_ladder_resolvent_calibration.md`, blob
  `ec181d177c74c59c4662ad6477baa0d4242b3389`.

Verdict: **PASS for the stated finite-ladder model.** The transition
normalization, reflected finite-grid indexing, two outside-grid bounds,
contraction remainder, and finite-time actual characteristic relation
are correct. The numerical output is ordinary floating-point evidence;
the word "certified" in its iteration-error field refers to the exact
contraction formula, not certified rounding of its inputs or outputs.
The accompanying calibration note states this limitation explicitly.

## 1. Exact transition probabilities and actual-law identification

Let sigma=d=1, let the physical Fourier levels be A_min B^j with
0<=j<J, B>=2 integer, and take 1<L<=B. Write b_j=B^j and normalize
frequency eta=A_min k. The selected physical mark band is
1/(A_min b_j)<=|w|<=L/(A_min b_j). Its total accepted probability is

    p_j(k)=q (2/pi)[F(L|k|/b_j)-F(|k|/b_j)],
    F(u)=integral_0^u (1-cos z)/z^2 dz.

Each sign has half this probability. This follows by integrating both
mark signs and dividing by a0*pi*A_min*|k|. No factor of two is missing.
The primitive in the code is exactly
Si(u)-2 sin(u/2)^2/u; its small-u expansion through u^7 is correct.

Disjointness of the bands gives sum_j p_j(k)<=q. For k!=0 the remaining
probability kills the embedded chain; at k=0 the physical rate is zero
and the state is absorbing with reward one. The event count before
either killing or hitting zero has tail at most q^n. In particular there
is no event explosion despite rates growing with |k|.

The eventual hitting probability psi is the unique bounded solution of
the displayed recurrence with psi(0)=1, since differences vanish at zero
and the remaining operator contracts in sup norm by q. Reflection
symmetry of that unique solution justifies storing only k>=0.

For finite J the perturbation acts on a finite-intensity physical mark
set bounded away from zero. One may run the baseline process outside
that set and interlace its bounded state-dependent inside-set jumps.
This gives the stated actual velocity law. Its Fourier Duhamel equation
coincides with the killed-chain backward equation and has a unique
bounded solution by the same positive Duhamel contraction. Thus the
finite-time survival representation is an actual characteristic identity,
not just an abstract chain associated to similar coefficients.

## 2. Derivation of the finite-time comparison

Let tau_0 and tau_d denote the hitting-zero and killing times of the
frequency process starting from nonzero integer k. Define

    kappa=(1-q)a0*pi*A_min.

Before tau_0 or tau_d, every state is a nonzero integer and therefore
the killing rate is at least kappa. For V_0=0, the initial Fourier reward
is one, so

    f_t(A_min k)=P(tau_d>t),
    psi(k)=P(tau_0<tau_d).

Here tau_d=infinity after tau_0. Eventual success implies survival at
every finite horizon, even before the success time. More explicitly,

    f_t(A_min k)-psi(k)
       =E[1_{t<tau_0 and t<tau_d}(1-psi(K_t))].

It is nonnegative and at most P(t<tau_0 and t<tau_d). The survival
inequality for the killing hazard, stopped also at tau_0, yields

    psi(k)<=f_t(A_min k)<=psi(k)+exp(-kappa t).         (LRA1)

For example, add an independent rate-kappa killing clock to the
remaining nonnegative killing intensity; avoiding absorption requires
that this clock has not rung. Localization and the geometric event-count
bound remove finite-rate cutoffs. The proof works for every A_min>0;
the source's integer A_min>=1 is a valid narrower choice.

The constant-X=0 restriction is essential to this argument: with nonzero
spatial frequency, intervening drift does not keep eta in this integer
lattice and its nonzero values need not stay above A_min.

## 3. The finite-grid brackets and iteration error

On |k|<=M, give every exit reward zero for the lower problem and one
for the upper problem. Strong Markov conditioning at exit shows that
these bound the infinite chain, because its true continuation reward
lies in [0,1]. Lower iteration from zero off the fixed value at k=0
increases; upper iteration from one decreases. Each iterate already
brackets psi in exact arithmetic.

The implementation represents reflection by |k-b_j|. This index stays
within the grid when b_j<=M, as it does for its intended parameters.
Only k+b_j can leave the retained nonnegative grid. That term is omitted
for the lower boundary and added with reward one for the upper boundary.
Resetting the zero entry to one implements absorption rather than an
extra accepted event at zero.

If a finite iteration has contraction constant r<1 and last update
Delta_n=||x_n-x_(n-1)||_infinity, summing its future updates gives

    ||x_infinity-x_n||_infinity<=r Delta_n/(1-r).       (LRA2)

The code uses the full accepted row mass, including exits, which is an
upper bound on the actual retained-variable Lipschitz constant. Thus its
use of LRA2 is conservative and valid. Widening the monotone brackets by
this error is harmless, though unnecessary for bracketing in exact
arithmetic. The reported energy 2 sum_(k=0)^R psi(k)^2-psi(0)^2 correctly
counts the reflected states once and the zero state only once.

The mathematical parameter domain is J>=1 integer, B>=2 integer,
1<L<=B, padding>=1 integer, 0<q<1, and positive tolerance, with array
indices representable in int64. The script is a calibration driver,
not a validated public API for arbitrary inputs; not every one of these
domain restrictions is checked at its command line. Defaults and the
reported runs satisfy them. Floating evaluation of Si and subtraction
of nearby primitive values is not interval arithmetic, and clipping
tiny negative computed rates does not itself certify their error.

An independent small run with B=L=4, J=2,3, and q=.5,.99 completed and
gave positive ordered brackets and contraction remainders below 2e-11.
Its output is `direct_packet_ladder_audit_probe.json`. This smoke check
corroborates implementation behavior; the proof of LRA1--2 is independent
of those numerical values.

## 4. Additional exact all-loop tail and boundary bounds

The finite ladder has maximum integer write A_max=B^(J-1). Starting at
k, a path that reaches zero must make at least ceil(|k|/A_max) accepted
events. Every conditional accepted probability is at most q. Therefore

    psi(k)<=q^(ceil(|k|/A_max)),
    sum_(k in Z) psi(k)^2
               <=1+2 A_max q^2/(1-q^2).              (LRA3)

The second formula groups the A_max positive integers with each value
of the ceiling. This is an exact upper bound including every signed,
repeated, and returning chronology. It is not uniform in ladder depth.

The first bound supplies sharper outside-grid values than one. It also
gives analytic estimates for the original finite-grid boundaries. Write
L_M and U_M for the zero- and one-exit fixed points, and for |k|<=M set

    n_exit=ceil((M+1-|k|)/A_max),
    n_return=ceil((M+1)/A_max).

Since an exit needs at least n_exit accepted events,

    0<=U_M(k)-L_M(k)<=q^n_exit.                      (LRA4)

On any exit, the true future success probability is at most
q^n_return by LRA3. Conditioning at that exit improves the error of
the lower solution to

    0<=psi(k)-L_M(k)<=q^(n_exit+n_return).             (LRA5)

Equivalently, use q^(ceil(|k_out|/A_max)) as the upper reward at each
exterior landing state. All these are mathematical bounds unaffected
by numerical slope fitting; numerical use would still have to account
for arithmetic error separately.

There is also a useful interpretation of the exact finite-ladder
solution. The sequence psi is positive definite, since LRA1 makes it
the limit of the characteristic coefficients of A_min V_t modulo
2*pi. LRA3 gives absolute summability with exponential decay. Hence
the periodic probability density with Fourier coefficients psi exists
and is real analytic, with an analyticity width that may shrink as
A_max grows. The Fourier stationary equations are precisely the
recurrence for psi, and uniqueness of bounded solutions gives uniqueness
of the stationary probability on that torus. This is a finite-ladder
velocity calibration, not a regularity claim uniform in J or a spatial
trace conclusion.
