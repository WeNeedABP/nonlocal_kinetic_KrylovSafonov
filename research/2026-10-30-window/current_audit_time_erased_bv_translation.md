# Independent audit of the BV-weighted time-erased translation theorem

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: cutoff_time_erased_bv_weight_translation.md, frozen Git blob
da63e78f05fe42bc9ff150ccdb7eb21534c76419 (BWT).
Verdict: NO_GAP_FOUND in BWT's stated scalar-projection, time-erased scope.

The complete BWT proof was read and reconstructed. The exact MWP2 source,
trace_martingale_weighted_packet_energy.md, blob
243e24d2ecc429604d9060bf42de09c87aa242f2, was reread in full. PTC,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, had already been read in full
for the SAE and QMS audits; only its scalar concentration estimate is
used here, without a velocity-density inference.

## Checked estimates

For f_r(v)=b(v)chi((e.v-c)/r)/(e.v-c), the supremum, gradient and Hessian
scales are respectively r^(-1), r^(-2), r^(-3), with the common factor
C||b||_(C_b^2). The centered generator split at |w|=r gives
r^(-3)r^(2-sigma)+r^(-1)r^(-sigma)=O(r^(-1-sigma)); the squared jump
increment split gives r^(-4)r^(2-sigma)+r^(-2)r^(-sigma)
=O(r^(-2-sigma)). Neither estimate differentiates the measurable row.
The constants are uniform in the Galilean shift c and projection e.

PTC applied to e.V gives the resonant slab error

    ||m-j_r||_TV <= C_T||b|| A(a) r^theta.

The initial layer is explicitly integrable because theta<sigma and
||a||_infinity<=|Da|(R) for the zero-extended BV weight. No initial
velocity moment or initial density has entered this step.

For a bounded terminal H, M_t=E[H|F_t] remains a martingale under the
original law. MWP2's Hilbert projection supplies the jump integrand of
energy at most E|H-EH|^2<=1. It need not represent the full martingale.
The expected product identity used in BWT3 follows directly by pairing
the terminal martingale with the actual compensated jump integral.
Additional continuous or orthogonal martingale randomness contributes
no omitted term. Complex H and b follow by the same complex Hilbert
calculation or by real and imaginary parts.

The transport factor is exactly

    (e.V-c) f_r(V)=b(V)chi((e.V-c)/r),

so its product with phi' is bounded even with no first velocity moment.
The three derivative-measure costs are

    r^(-1)||a'||_1,
    r^(-1-sigma)||a||_1,
    r^(-1-sigma/2)||a||_2.

The last exponent is correct: it is the square root of the squared
jump estimate, multiplied by the original-law projection energy.
The zero-extension BV norm pays ||a||_2, and r<=1 puts all costs below
C A(a)r^(-1-sigma). Approximating BV a by interior smooth functions
in L1 with uniformly bounded zero-extension variation correctly pays
the endpoint terms without assumptions on unrelated fixed-time jumps
of the filtration's martingales.

## Measure and norm passage

A finite measure j_r whose spatial distributional derivative has finite
total variation has a BV L1 density. Mollification, local BV compactness,
identification of the weak measure limit, and lower semicontinuity give
this without assuming an initial density. Its translation cost is at
most |z||D j_r| and its density supremum is at most a constant times
|D j_r|, since an integrable BV function has zero limits along sequences
at infinity.

The approximation error tends to zero in TOTAL VARIATION, so m itself
has an L1 density. Optimizing

    r^theta+|z|r^(-1-sigma)

at r=|z|^(1/(theta+1+sigma)) gives exactly epsilon in BWT1. Replacing
|z| by the Lebesgue measure of a test set gives the asserted small-set
mass bound. Level-set testing yields weak-L^p with
p=1/(1-epsilon)=1+theta/(1+sigma), without a strong endpoint assertion.
The proof applies to total variation of a complex measure as stated.

For an adapted cadlag FV weight, the jump product combines the ordinary
FV increment and its jump cross term into f_r evaluated AFTER the
physical jump times Delta B. Its absolute contribution is bounded by
||f_r||_infinity TV(B). Left and right versions agree dt-almost everywhere
in the occupation and drift terms. The product's actual martingale
term has bounded predictable weight and zero expectation. Thus the
1+C_B extension, including geometric receiver weights, is paid.

## Consequences and limits

Uniform time-erased masses and translation bounds give local L1
compactness; global compactness additionally needs the stated spatial
tightness. An age interval normalized by its vanishing length has a
growing BV norm and is explicitly excluded from a uniform conclusion.

The final Fourier claim uses c=-tau/|xi| and the scalar projection
e=xi/|xi|, then a translation with phase pi to recover the Fourier
coefficient from the TV difference. Choosing the bounded terminal
complex sign of the path integral is legitimate because the theorem
was proved for every terminal H with a uniform constant. It yields the
claimed expected absolute path-oscillation bound, not a hidden estimate
for arbitrary path-dependent time weights.

Only scalar spatial projections after integrating physical time are
shown to have these densities. The argument does not supply a joint
dt dx density, a deterministic-time density, a phase density, or a
decoder after time has been erased. These limitations are essential
and are correctly retained in BWT. The source explicitly reconciles
the inherited GFD Fourier exponent and TPD density result; this audit
makes no broader novelty claim for those individual estimates.
