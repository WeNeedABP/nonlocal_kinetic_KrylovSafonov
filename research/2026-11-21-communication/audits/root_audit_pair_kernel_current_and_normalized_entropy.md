# Audit of PKH36: normalized actual-pair kernel current

21 November 2026 UTC. Auditor: `/root`.
Verdict: **NO_GAP_FOUND at the stated pair-current scope.**
The complete target and signed copy-payment comparison remain open.

I read the complete frozen candidate
`../notes/current_pair_kernel_current_and_normalized_entropy.md`, blob
`93c0a807fb631a29846ca93fb214029fc513394a`. I reconstructed its density
tail proof, entropy identities, kinetic sign, normalization, negative
budgets, native fine face and exit secants. PMR36 was separately read
and audited here. I reread the relevant complete DHC scalar/current
estimates and the BHC limiting convention; the inherited exact CBF
identity and HHD score/remainder estimates were already read in this run.

## 1. The pointwise density tail is justified

The fixed normalized CBF law is infinitely divisible with bounded
physical jumps in phase and finite second moment. Its half-intensity
law has the same bounded-jump Chernoff tail. Restricting its birth
parameter to a fixed interior interval and its velocity marks to a
small ball gives the Fourier lower bound

    Re psi(xi,eta)>=c integral_(1/4)^(3/4)
                       |eta+(r-1)xi|^sigma dr-C.

The homogeneous integral is positive on the Euclidean unit sphere:
an affine function of r which vanishes on a positive interval has
both coefficients zero. Compactness therefore gives a uniform positive
lower bound there. (For sigma<1 this is a homogeneous comparison, not
an assertion of the triangle inequality for a norm.) Thus the
half-intensity characteristic function is integrable and its density
is bounded.

In `p=p_half*p_half`, at least one convolution argument has norm at
least |z|/2. Bounding the other density by its supremum and using the
half-intensity probability tail proves the pointwise density tail K6.
This supplies K7, which would not follow merely from a tail probability
without this additional density argument. Only the artificial kernel
has been given a density; none is assumed for the actual pair.

## 2. The normalized entropy is on the actual raw pair measure

For `omega=g(U)p(Z_h)/C_*` between zero and one and
`D=integral omega dmu`, the carrier density relative to mu/M is
`M omega/D`. Expanding its relative entropy gives exactly

    KL(Pi||mu/M)+E_Pi[-log omega]=log(M/D).

Both terms are nonnegative and finite: `omega log(1/omega)` is bounded,
and the other likelihood is bounded above by M/D. Hence the entropy
budget simultaneously controls height and pointwise kernel information.
K7 bounds the first envelope moment by C L. A concave majorant of a
fixed logarithmic power then gives the log-score moments in K12 for
every fixed positive exponent. No conditional independence is needed.

Strict positivity of p and finite U give D>0. On a compact positive-age
time band, a positive raw-mass component with bounded path and height
suprema also gives a law-dependent positive lower bound for D. Thus
the displayed negative estimates can be integrated on such bands.
No structural positive lower bound is claimed.

## 3. The kinetic and normalization signs are correct

CBF uses the reflected/terminal-flight covariance convention for which

    partial_h K_h-W.grad_D K_h=B_h K_h.

For the actual pair D'=W and h=T-t, transport plus explicit kernel
time differentiation is therefore `-B_h K_h`. This is a pointwise
test identity, not a convolution-score argument.

At each physical mark the actual joint receiving remainder is

    g(U')K'-g(U)K-g'(U)K(U'-U).

The physical linear truncation term has zero paired integral under
the original even row; no modified residual row is used. The source
upper bound for U, multiplied by negative g', yields
`-2A b_g gK+eta b_g gK B`, with all favorable vertical and decreasing
terms retained. The formula includes the true post-potential U'.

Differentiating the scalar normalization `h^q/C_*` contributes exactly
`-q D/h`, since dh/dt=-1. K16 includes this adverse term. The raw copy
term has no pointwise sign, and the candidate correctly does not import
the Hellinger convolution square into this linear pair observable.

## 4. The full-row negative budget transfers to this carrier

DHC's one-receiver conjugate holds pointwise at the actual U' and K'/K.
HHD supplies the lower logarithmic remainder and the scaled score
bound at Z_h. The moment inputs needed to integrate DHC are exactly
the Q-power and log-score estimates obtained from K10--K12.

For clarity, the curvature factor is bounded by
`Q^(1-sigma/r) log Q <= C Q^(1-sigma/(2r))`. The score-height product
uses the DHC Holder split with a height power strictly below one;
its score logarithmic moment is supplied by K12. This yields
`C D L^(1-sigma/(2r))/h` for every `max(1,sigma)<r<2`, with constants
independent of epsilon. The separate physical A-source is
`C epsilon A D L`, and the exact raw-copy envelope is `C D L/h`.

These are integrable negative majorants on compact positive-age
bands. The finite-localization product formula consequently passes
to a lower measure inequality, retaining nonnegative actual receiving
excess and vertical/source terms by Fatou. This is not a subtraction
of two undefined infinite generator terms.

## 5. Positive source, fine face, and exits remain separate

Substitution of PMR's actual source gives precisely K23, including
the soft factor `(1+|W|/h^(1/sigma))^(-sigma)`. There is one total-height
tangent weight, but no lower bound on this soft factor at distant
relative velocities. PMR's separable companion-parent identity is
essential; it cannot be replaced by a generic scalar barrier.

Under the stated native phase gap, on `|Z_h|<=h^(-k)` the physical
kinetic distance is at most `C h^(1/sigma-k)`. The DHC height weight
therefore gives the first term of K25. On the complement the POINTWISE
density tail gives the second. Optimizing these two exponents gives
exactly the strict cap in K26. No artificial noise tail is omitted.

The normalized test lies in [0,1], so a raw killed mass delta costs
at most delta in absolute observable mass. This does not make the
exit cost proportional to D. K27 retains that distinction, as well
as the difference between a physical exit and an artificial potential
reset. The source/copy comparison and true face payment are not proved
by the entropy identity. Within this stated scope, no gap was found.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
