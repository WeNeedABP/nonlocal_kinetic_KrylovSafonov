# Independent audit of the lacunary absolute-work calibration

Date: 3 November 2026. Reviewer: `/root/communication`.

CANDIDATE_VERSION: `defect_absolute_work_lacunary_obstruction.md`, frozen Git
blob `baaced7a7a138a1d2413f221644d36e0b1ea0881`. The proof was first audited
at `f78ae47952c46e385e94df6fa8e1077c16d188be`; the author then incorporated
the two sign/scope clarifications below without changing the mathematical
construction. The revised local bytes were hashed and the changed passages
were inspected before this receipt was updated.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separately spawned research agent,
reassigned by `/root` to reconstruct this self-contained proof. I read the
complete source and independently checked its actual kinetic process,
majority polynomial, spectral separation, work identity and cancellation.
The authoritative target and complete repository procedure were already
read. This is written mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: AWO1--AWO6 in the stated one-color, whole-phase,
fixed additive-row calibration. No balanced two-anchor family, stopped local
law, reference-selection optimum, arbitrary-row theorem, or target
counterexample is supplied. No external theorem is load-bearing here.

VERDICT: **NO_GAP_FOUND** in that auxiliary scope, with the two convention
clarifications below. They do not change the work or bracket conclusions.

## Convention and scope clarifications

1. The future conditional expectation U in AWO4 solves the BACKWARD generator
   equation

       (partial_t+v partial_x+kappa L_v)U=0.

   If the phrase “classical homogeneous kinetic solution” is read with the
   authoritative target's forward sign, its precise realization is

       F(tau,x,v)=U(1-tau,x,-v),
       (partial_tau+v partial_x)F=kappa L_v F.

   Increment evenness preserves L under velocity reflection. This puts a
   bounded smooth finite-polynomial solution in the exact target convention,
   with zero forcing and unchanged fixed ellipticity. The calibration itself
   uses the backward martingale U, as PGC does.

2. The lower work lies at elapsed times t in [3/4,1]. Its remaining reference
   time h=1-t tends to zero. It therefore does NOT refute an estimate with a
   fixed positive buffer to the terminal payoff. The distinction is decisive:
   for t<=1-delta the stable semigroup smooths every frequency at a fixed
   scale and this particular total variation cannot accumulate indefinitely.

The initial uniform position is on a fixed compact interval of the REAL line.
Only the payoff is periodic; no torus velocity or altered transport law is used.

## Actual law, classical profile and bracket

For b>0, the velocity increment has stable exponent b|xi|^sigma. The spatial
noise accumulated over a remaining time h has exponent

    b |xi|^sigma integral_0^h r^sigma dr
      =b |xi|^sigma h^(1+sigma)/(1+sigma).

This proves AWO4 exactly. Directly differentiating its finite Fourier series
gives the backward generator equation above. The function is C1 in time,
C1 in position and C2 in velocity through the one-sided terminal face, for
every 0<sigma<2; no higher time smoothness is required. All profile values
lie in [0,epsilon_N] globally, including arbitrary velocities.

Along the ACTUAL kappa-row law, U_N is a bounded conditional-expectation
martingale. Its continuous local martingale part is zero: X has finite
variation and the stable velocity has no Brownian part. The ordinary jump
formula therefore gives precisely the full-row carré-du-champ bracket.
Small increments are square integrable after applying this fixed smooth
bounded profile; large marks have finite activity and bounded responses.
Thus

    E[M]_1=E[M_1^2]-E[M_0^2]<=epsilon_N^2.

There is no need for any raw stable velocity moment. The random initial
position is already in the starting sigma field, so the random M_0 causes
no problem for this identity. The two fidelity estimates follow from the
same pointwise amplitude bound.

## Exact reduction of absolute work

Conditional on the ENTIRE velocity path, X_t+hV_t is X_0 plus a fixed shift.
Its residue modulo 2pi is therefore uniform. Scaling the stable generator
in velocity gives L_v[g(x+hv)]=h^sigma L_xg(x+hv). Consequently AWO5 is
literal original-law expectation after the substitution

    r=a h^(1+sigma)/(1+sigma),        dr=a h^sigma dh.

The prefactor is |kappa-a|/a, with no lost h-power. Absolute values are taken
before spatial averaging. Every receiving mark is retained.

## Most fragile step reconstructed: bounded data with sqrt(N) semigroup variation

The weights defining H_N are products of nonnegative Bernoulli weights on
[-1,1]^N and sum to one. Hence H_N lies in [0,1]. For odd N, symmetry gives
constant coefficient 1/2. Its singleton coefficient is half the probability
that N-1 unbiased bits tie, namely

    b_N=2^(-N) binom(N-1,(N-1)/2).

Writing N=2m+1, the claimed lower bound follows from
`binom(2m,m)/4^m>=1/(2sqrt(m))`; the induction ratio inequality is correct
after squaring, with a strictly positive remainder.

Monotonicity of majority makes H_N nondecreasing in each z_j. Its derivative
in z_j is independent of z_j by multilinearity and stays nonnegative after
substituting the lower cosines and setting later coordinates to zero.
This gives A_j>=0 in AWO9. With R>=4, every nonempty signed sum of distinct
lower K_l is nonzero, so the mean of A_j is exactly b_N. Its Fourier support
is contained in [-L_(j-1),L_(j-1)]. All nonconstant Fourier frequencies of
|cos K_jx| are integer multiples of 2K_j and exceed that support. Its
absolutely convergent Fourier series may therefore be integrated against
A_j term by term, giving

    ||cos(K_jx) A_j||_1=(2/pi) integral A_j=(2/pi)b_N.

No independence of deterministic phases is used.

The largest frequency in any signed subset sum dominates every smaller one.
Thus M_j is exactly the orthogonal low-frequency part of F_N, and F_N-M_j
has frequencies at least D_j=K_(j+1)-L_j in absolute value. These are true
orthogonal projections, so each has L2 norm at most ||F_N||_2<=1. The ratio

    D_j/L_j=R-2+(R-1)/(R^j-1)>R-2

verifies the low/high separation used in AWO11. At the selected r_j, the
low-mode multiplier error and the surviving high-mode multiplier are each
at most eta_N/2. Parseval, followed by L1<=L2 on normalized Haar measure,
proves AWO12 with the stated eta_N. The r_j strictly decrease. Increasing
K_1 puts all these times below r_* and makes the initial coarse value within
eta_N of the mean 1/2. The terminal approximation error is zero.

Finally, absolute continuity of a finite polynomial's semigroup orbit gives
total variation at least the sum of its changes at the selected times.
Subtracting at most 2eta_N per interval leaves

    N(2b_N/pi-2eta_N)=(7/(4pi))Nb_N >= c0 sqrt(N).

Multiplication by epsilon_N=N^(-1/2) therefore leaves a fixed positive work
lower bound, while its actual profile fidelity and bracket tend to zero.

## Signed cancellation and the unresolved gate

Every spatial stable generator has zero mean on a periodic function. The
same conditional-uniform-position observation shows that the expected signed
integrand vanishes at EACH physical time. The finite-polynomial integral is
absolutely finite for each N, so integration gives AWO3 without an exchange
problem. Equivalently, both actual and reference payoff expectations equal
epsilon_N/2.

Thus the construction rules out a uniform vanishing ABSOLUTE-work estimate
from its listed one-color budgets. It does not rule out PGC's signed paired
defect, whose actual value here is exactly zero. The absent balanced normalized
two-anchor geometry remains an explicit missing premise of any stronger
counterexample claim. A signed repair must retain cancellation across spatial
states or reference smoothing scales, particularly near the terminal face.
