# Independent audit of actual noisy-position relative entropy

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `scalar_noisy_position_relative_entropy.md`, frozen git blob
`0629e97dc8f3dc0944b6c9b93819b0eb84f92ed8`.
Verdict: **NO_GAP_FOUND**, within the source's expressly blurred scope.
The auditor did not participate in the proposed likelihood construction.

## ANP1. The given actual law and the finite change

I reconstructed the change of measure on the GIVEN actual law, rather
than assuming a new law for a scalarized state equation. On marks
`|w|>r`, the multiplier ratio `a0/k` has fixed positive upper and lower
bounds and the total active intensity is bounded by `C r^(-sigma)`.
The finite-rate likelihood is consequently strictly positive and a true
martingale on each finite horizon. Its conditional expectation given the
initial sigma field is one, so all retained initial information has its
original law. The entropy in the forward direction is exactly

    E_P log(dP/dQ)
      = E_P int_[0,h] int_(|w|>r)
          [k log(k/a0)-k+a0] nu(dw)dt <=C h r^(-sigma).

For arbitrary r, the possible truncation difference is an absolutely
integrable annular odd integral and is zero by increment evenness. This
does not require a first moment for the unbounded large jumps.

Under Q the large-jump counting measure has its deterministic scalar
compensator. Its exponential formula gives the scalar Poisson law and
independence of increments from the retained past. The source correctly
does not infer independence from the correlated FUTURE small martingale.

## ANP2. The proxy and the exact augmented density

Adjoin an independent scalar small-mark martingale and keep precisely
the actual large jumps. Under Q this proxy has the free scalar kinetic
law from the same initial phase, jointly with the retained label. Under
P it need not be scalar; that assertion is neither made nor needed.
The two positions differ only by the two small martingale integrals.
Their second moment is bounded by

    C int_0^h (h-s)^2 ds int_(|w|<=r) |w|^2 nu(dw)
       <= C h^3 r^(2-sigma).

The original likelihood is measurable with respect to the original
path; hence the adjoined noise remains independent when that path is
tilted back to P. There is no initial or large-jump moment hidden in
this cancellation.

On the enlarged space, including the observation y, the single density

    Z g_epsilon(y-X_h)/g_epsilon(y-X*_h)

has integral one. Conditional Gaussian integration yields its entropy
as the sum of the finite-rate path entropy and
`E_P|X_h-X*_h|^2/(2 epsilon^2)`. This is an exact entropy identity, not a
triangle inequality. Projection to `(J,y)` then proves the stated KL
bound. Choosing `r=epsilon/h` gives both terms the same scale
`h^(1+sigma) epsilon^(-sigma)`.

## ANP3. Cohort conditioning and the remaining interface

Conditioning first on all birth data and the age is legitimate, since
the constants are uniform and the actual continuation has the required
conditional characteristics. A common `r=epsilon/delta` gives the
claimed recent-cohort bound, with physical observation time and any
initial tag retained. At `epsilon=delta`, the dyadic bounds sum to a
finite number. They concern separate compared observations; the source
correctly makes no assertion about a joint multiscale likelihood.

The reference remains a scalar continuation of the SAME birth law,
followed by an independent Gaussian observation. It is not the original
base occupation tau in RSE. At natural kinetic resolution
`epsilon=h^(1+1/sigma)` the cost is of order one, and finer resolution
increases it. The proof gives no unblurred entropy or uniform
integrability relative to tau. In particular the added observation
Gaussian cannot be replaced by the initial Gaussian velocity when the
actual feedback may depend on that velocity. These restrictions are
material and are stated accurately in NPE6.
