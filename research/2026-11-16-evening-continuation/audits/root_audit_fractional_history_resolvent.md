# Independent audit: a contracting fractional history norm

Date: 16 November 2026 UTC. Reviewer: /root.

Frozen target: `../notes/fourier_fractional_history_resolvent_and_single_mode_decay.md`,
FHR26 v1, Git blob **25e41ea8f0be6185da6a0e23cf4d4edb15ab789b**.

Verdict: **NO_GAP_FOUND in FHR4 and the all-contrast single-mode
conclusions FHR2--3, at the stated finite outgoing-phase proper-class
scope.** I read and reconstructed the complete proof. In particular I
checked the near-one constant and the treatment of the actual horizon;
neither follows from the earlier fixed-order bounds. This is independent
written mathematical review, not formal verification.

## 1. The small fractional Hardy constant

For smooth compact nonnegative f, restricting the defining double
integral to |u|>=16|t| and using |f(t)-f(u)|>=f(t)-f(u) is legitimate.
The positive integral is bounded below using
|t-u|<=(1+1/16)|u|. The subtracted integral is bounded above using
|t-u|>=(1-1/16)|u| and the length 2|u|/16 of its inner domain.
This gives exactly the bracket displayed before FHR6. For
0<alpha<=1/4 that bracket exceeds 1/(2alpha). Hence the factor
2alpha in FHR5 is valid, uniformly in the center T.

Positive convolution does not increase D_alpha. Multiplication by a
smooth cutoff adds at most C R^(-alpha)||f||_1. Approximation, followed
by Fatou for the nonnegative weighted integral, therefore extends the
inequality to the stated L1 class. Direct integration for an interval
gives 4 l^(1-alpha)/(alpha(1-alpha)), as in FHR6.

## 2. The full next-clock channel

Integrating the mark density in FHR7 gives
a0|eta+cH|^sigma times its survival probability. The latter tends to
zero at infinite age unless both eta and H vanish. Thus the channel is
a probability measure, with the specified no-event atom handling the
one degenerate case. Its clocks are the pre-shift clocks of the actual
Fourier word.

The three radial regions in FHR9 give, respectively, bounds of order
|delta| R^(sigma-1), the corresponding middle integral, and |delta|^sigma,
where R=|y|+|y'|. For sigma=1 the middle logarithm is absorbed by any
fixed gamma<1. For other orders, the strict condition
gamma<min(1,sigma) gives exactly the stated common bound. The same
inequality for the stable symbol follows either directly or by
integrating the cosine difference.

At normalized parameters a distance at most 1/4 apart, both constant/
slope pairs lie in one compact set away from their simultaneous zero.
Affine norm equivalence gives FHR10. The intensity difference and the
integrated hazard difference have only the displayed polynomial growth
in the normalized age. Multiplication by the uniform survival envelope
makes both integrable. The stable scaling of dc times nu(dw) cancels
exactly, giving FHR8 with a constant independent of incoming frequency,
history, and physical mark count. For larger perturbations the full
variation bound two suffices. All small and large marks remain present.

For eta(t)=A-tS, orthogonal projection onto S gives
|eta(t)|>=|S||t-T|. This proves the relative-distance channel bound
FHR11 also in dimensions larger than one. The possible no-event atom
at a single parameter value does not affect any integrated seminorm.

## 3. Why the history norm tends to one

FHR12 is the correct probability-channel inequality. Its second term
contains min(f(t),f(u)). On pairs at comparable distances from the
affine center, integration of the gamma-Hölder channel difference
costs C/(gamma-alpha) times f(t)|t-T|^(-alpha). On pairs at
noncomparable distances, bounding the minimum by the value at the
FARTHER point is essential: the nearer variable ranges over an interval
of length comparable to that farther distance, so the cost is only
C f(u)|u-T|^(-alpha). It has no 1/alpha tail.

Thus FHR13 has a constant bounded as alpha decreases to zero, when
alpha<=gamma/2. Combining it with the O(alpha) Hardy constant proves
the actual one-step factor 1+C0 alpha. A crude replacement of the
minimum by f(t) on all pairs would give an O(1) excess and would not
prove the theorem. The frozen proof makes the required sharper split.

## 4. History bookkeeping and contraction

For a fixed retained data history, the elapsed age b and signed labels
are fixed data. The current free frequency and incoming velocity
frequency are exactly

    H=n+S,       eta(t)=bH+Z-tS.

The next physical-mark gate and sign choice depend on the history and
new data, not separately on the observation parameter t. Applying the
channel inequality, retaining a probability rho, and then discarding
killed data therefore gives FHR16. The conditional laws are not
replaced by independent actual waiting times. The unnormalized densities
retain all dependence on the common observation parameter.

Pointwise history mass is at most rho^j f(t). Infinite interactions
before killing have probability zero. For each finite physical family,
the exact Fourier expansion is already justified by its finite
perturbation intensity; the positive killed representation bounds its
absolute word sum. The initial characteristic factor has modulus at
most M. These observations prove FHR18 without a density or moment
assumption on the initial measure.

Choosing alpha sufficiently small for rho(1+C0 alpha)<1 sums the
history seminorms at EVERY fixed strict ratio rho<1. This is a genuine
all-order bound on this norm, rather than an inference from individual
Taylor-coefficient estimates.

## 5. The horizon and long waiting interval

The pathwise pigeonhole argument is applied to an actually surviving
path at age t before any positive enlargement. With fewer than J
interactions, its completed waiting intervals and its final free
interval number at most J and sum to t>=h. One has length at least
h/J. The next full clock at the corresponding genuine prefix must
therefore exceed h/J. Its conditional probability is exactly FHR20.

Only after this event inclusion is established does the proof drop
the prefix-age restriction b<t in a positive upper bound. It makes
no assertion about the fractional norm of that indicator. This avoids
the otherwise uncontrolled boundary cost. The at-least-J event has
probability at most rho^J.

Affine norm equivalence supplies FHR21 uniformly in the interval
length. Prefixes with |H|>=N/2 give the exponentially small term, whose
history masses sum geometrically. In the other case |S|>=N/2. Projection
onto S gives a single center depending on the complete prefix, and
the survival exponential is bounded by
C N^(-alpha) ell^(-alpha/sigma)|t-T_Hist|^(-alpha).
The centered Hardy inequality is uniform in that history-dependent
center. Summing FHR16 proves precisely FHR23.

Taking J a sufficiently large multiple of 1+log N makes its first term
at most h N^(-2alpha), its second term faster than any fixed inverse
power, and its third term the stated N^(-alpha) logarithmic factor.
This proves FHR2. The Markov bound |Phi|<=M gives FHR3 immediately.

## 6. Exact limit of the conclusion

The norm controls histories with one spatial mode fixed. FHR3 cannot be
summed over a d-dimensional block without paying its number of modes.
No spatial density, overlap, arbitrary time-dependent Fourier routing,
or unrestricted kinetic Hölder theorem is established here. Full
infinite-family laws or a stronger spatial column norm require their
own construction and proof. These limitations are correctly stated in
the frozen note.

