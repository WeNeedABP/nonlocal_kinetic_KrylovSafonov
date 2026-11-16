# Independent audit: transverse moving-source reference gain

Date: 16 November 2026 UTC. Reviewer: /root.

Frozen target: `../notes/native_transverse_moving_product_source_reference_gain.md`,
TMP26 v1, Git blob **1e5f008552530f6893d7d926748dd72a24273c0e**.

Verdict: **NO_GAP_FOUND in TMP2 and its stated source interface.** I read
the complete frozen proof and reconstructed the intercept transform,
frequency-dependent age decomposition, paired small marks, and complete
large tail. The theorem concerns constant reference propagation in d=1.
Its natural-ground and actual-propagator extensions are expressly open.
This is written review, not formal verification.

For each receiving velocity v>=R+1, the map s to X(s)-sv is absolutely
continuous and strictly decreasing, with derivative at most -1. The
one-dimensional substitution is therefore valid without differentiating
X'. Its exact L2 Jacobian is 1/(v-X'(s)). Fourier transformation in x and
then Plancherel in t gives the factor 1/|k|, proving TMP5--6 on all output
times. The age restriction is imposed afterward by its smooth multiplier;
it has not been lost from the retarded reference map.

The Fourier coefficients of the smooth age factor have an integrable
majorant uniform in the output frequency block. For each Fourier
parameter, its source time modulation is independent of k and preserves
the source L2 norm. Only the remaining coefficient depends on k, as an
output multiplier. This order makes TMP8 a valid use of TMP5; putting
that coefficient into the source would not be justified by the identity.

For small physical marks, every required derivative of cos(kbw r)-1
has the same quadratic bound when |kbw|<=2. At larger marks up to one,
the two exact shifted velocities remain at least one above the parent
speed. Thus both branches and the unshifted term satisfy the same
transverse estimate. The full small-mark integral costs at most
C(Nb)^sigma, including the Nb<1 case. Summing the ages around
b_N=N^(-sigma/(1+sigma)) gives exactly the first exponent of TMP2.

The large-mark gain-minus-loss density is bounded pointwise by a fixed
Student-order tail. This uses only the original compact receiving
support, its L-infinity bound, and the bounded mark label; the label may
depend arbitrarily on sender and mark. For the reference spatial annular
kernel, integration by parts gives TMP14 with arbitrary polynomial
decay, since its Fourier support avoids zero. All factors polynomial in
N^sigma h^(1+sigma) can be absorbed into the exponential damping.

When Nb>=1, convolution at scale 1/N preserves the projected Student
envelope at scale b. The bounded-speed path shifts its center by only
O_R(b) within an age band. Integration over that band gives spatial L2
norm C sqrt(b) exp(-cD). When Nb<1, its finite source L1 mass and the
annular kernel's L2 norm give C b sqrt(N) exp(-cD), which is no larger.
The dyadic age sum proves TMP13 and the second exponent of TMP2.
In particular the complete receiving tail was paid, not discarded.

The full-mark Fourier integrals converge by their centered symbol bound;
the norm estimates pass by Fatou. Strict Sobolev summation requires
alpha<min(sigma,1-sigma)/(2(1+sigma)), so the positive-gain conclusion is
indeed restricted to sigma<1. Finite path mixtures use Minkowski. A
stopped actual parent position is R-Lipschitz, and its predictable source
gate and fixed positive receiver-slice mass remain in the source label
and normalization. This validates the literal source selection only.
It does not replace its actual future law by S_h. The note retains that
remaining interface and does not transfer a Sobolev seminorm by bounded
prefix domination alone.

