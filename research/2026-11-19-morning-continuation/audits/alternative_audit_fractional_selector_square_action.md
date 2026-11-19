# Independent audit of the fractional selector and its full square-action law

Date: 2026-11-19 UTC. Auditor: `/root/alternative`.
Frozen source: FSR32 version 1,
`../notes/native_fractional_selector_regularizer_and_square_action.md`,
Git blob `e902634da45d332d37d2bb5cf6a71edfc9b4d89a`.
Verdict: **NO_GAP_FOUND in the stated auxiliary and restricted-law scope.**
In particular, the full change-of-measure conclusion is restricted to
`sigma<2/3` and to the globally height-cutoff row qbar. It does not close
the native common-component versus retention comparison.

## 1. Source, geometry, and normalized modulus

I read the complete source and checked its dependencies at the audited
UGL32 and NUI32 versions, blobs
`5c721217102b734b832735f360707121a55f0c78` and
`ea75929d1a40cd28b12e28595d65b107980216c2`. My independent audits of
those versions remain the source-law inputs here.

The selector approximation error is pointwise at most
`epsilon min(|w|^kappa,1)`. Its stable integral is exactly the sphere
factor times `1/(kappa-sigma)+1/sigma`, finite for kappa>sigma.
No part of the original paired-curvature margin changes. The selector
is continuous in the sender for every nonzero mark, and its bounded
row gives the uniform small-mark quadratic domination on smooth tests.
Thus UGL32's full generator/source/exit passage applies with the stated
replacement of the source constant. A fixed epsilon creates a finite
source debit, not a vanishing one; FSR32 keeps this distinction.

The square-root Lipschitz statement follows by taking the infimum of
the augmented Euclidean norms of the competitors. Subtracting Q_t from
the envelope makes its competitors affine in the center, proving the
semiconcavity bound. The low-height estimate on both receiving square
roots gives FSR6. Applying the same square-root bound before and after
a pure position displacement proves FSR7, including when the displaced
center has a larger height than the original one. The scalar selector's
global Lipschitz constant in its argument is `1/(epsilon |w|^kappa)`.
This proves FSR8 without differentiating a contact map.

The three cases in FSR9 follow from splitting the radial integral at
`A^(1/kappa)` and one. The discarded region is only where the low-mark
estimate was not invoked; its full bounded-row contribution is
`C r^sigma`. The choice `sigma<kappa<min(2,1+sigma)` is possible for
every sigma in (0,2). This is a weighted operator modulus at low-height
senders, not a uniform pointwise modulus over all marks.

## 2. The restricted Hellinger range

When kappa<1, FSR6 gives
`|q_U-m|<=C min(1,(L_H/epsilon)|w|^(1-kappa))`.
Its square is integrable against the full small-mark Levy measure if
and only if `2(1-kappa)>sigma`. Simultaneously requiring kappa>sigma
is possible precisely for sigma<2/3. The outer marks have finite rate
and remain present. On the fixed positive row interval, squared row
differences and squared square-root row differences are comparable.
This proves the finite deterministic bound G_H.

The continuous cutoff in U makes the same bound with H+1 GLOBAL for
qbar, while preserving qbar=q_U at every sender with U<=H. In
particular no estimate at Lebesgue-a.e. twice-differentiability points
is being substituted for an actual occupation bound.

## 3. Full infinite-activity change of measure, reconstructed

This is the main existence point of the audit. On the additive kinetic
law of row m, let N be its velocity jump measure and put
`g(t,w)=qbar(t,Z_(t-),w)/m`. The ratio g stays in a fixed compact
subinterval of (0,infinity). Moreover the deterministic global bound
implies, on every finite time interval,

    int_0^T int (g-1)^2 m nu(dw)dt <=C G_(H+1) T.

The same bound holds with `(log g)^2` and with the absolute value of
`log g-g+1`, by bounded contrast. For a symmetric inner cutoff delta,
the finite-rate likelihood has logarithm

    log L_delta
       =int_(|w|>delta) log g [N-m nu dt]
          +int_(|w|>delta)[log g-g+1]m nu dt.

The first term converges as delta decreases to zero in L2 and in the
maximal martingale norm; the second converges absolutely. The limiting
log likelihood is finite, so its exponential is strictly positive.

For each fixed p>1, the standard exponential-martingale calculation
can be read directly from the finite-cutoff jump formula: the compensator
in the pth-power likelihood is

    int [g^p-1-p(g-1)]m nu dt <=C_p G_(H+1) T.

After localization, the remaining positive exponential local martingale
has expectation at most one. Hence
`E L_delta^p<=exp(C_p G_(H+1)T)` uniformly in delta. This proves uniform
integrability, mean one of the positive limiting likelihood, and the
full changed compensator qbar nu. No finite count of jumps is assumed
after taking the limit.

The reverse change has exactly the same deterministic square action:

    int (sqrt(m/qbar)-1)^2 qbar nu
         =int (sqrt(m)-sqrt(qbar))^2 nu.

The identical argument therefore applies starting from any martingale
law with the full characteristics declared in the source. The annular
velocity drift corrections vanish by evenness. In the restricted range
sigma<2/3 the small-mark first moment is also absolutely finite, so there
is no compensation ambiguity in this step. The position path still
satisfies X'=V, and no continuous martingale part is introduced.

After the reverse change, the canonical velocity characteristics are
the deterministic additive stable ones, whose martingale problem is
unique. The reverse likelihood is positive, and its inverse is the same
forward likelihood functional on the canonical path, as seen first at
finite cutoffs and then by their logarithmic limits. This proves weak
uniqueness for qbar, as well as equivalence of its finite-horizon path law
with the additive one. The construction is measurable in the initial
state; it may be obtained from the measurable finite-cutoff likelihoods
using their uniform moment/convergence estimates. Restarting gives the
canonical Markov continuation asserted in the source.

## 4. Pasting at the actual stop and the common-component limitation

Before the genuine domain or height exit, the original UGL source law
has row qbar=q_U. At an exit jump, the outgoing row is still the same;
the literal exit receiver is retained. Pasting the supplied qbar
continuation at that stop yields a full qbar martingale law. Weak
uniqueness identifies it with the canonical law just constructed, so
the stopped source estimates and true exit values have not been
transferred to an unrelated selection.

Equivalence of full path laws implies equivalence of their positive-time
phase marginals. The additive kinetic stable law has a strictly positive
phase density, so full, un-killed qbar laws from compact entrance
populations have a common nonzero phase component. This conclusion does
not supply a common component after killing in arbitrary low-height
regions. FSR32 explicitly retains the resulting losses.

The constants depend on the metric, epsilon, H, and the time horizon
through G_(H+1). The frozen source correctly does not claim that this
common component exceeds NUI32's fixed-metric retention error. Sharpening
the metric worsens the present likelihood bound, and no uniform favorable
parameter comparison is proved. The exact unrestricted target therefore
remains open after the checked restricted-law construction.
