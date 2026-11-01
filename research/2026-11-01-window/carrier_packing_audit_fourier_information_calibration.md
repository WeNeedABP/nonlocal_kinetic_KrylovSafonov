# Independent audit of the Fourier-information countercalibration

Date: 2026-11-01. Auditor: `/root/carrier_packing`.
Source: `stable_diagnostic_fourier_information_countercalibration.md`,
Git blob `08d36f46c400573b785eba0fe280b6921b5cd2b5`, FIC1--FIC7,
read in full.
Verdict: no gap found. The example is an abstract probability channel,
not an actual kinetic or occupation-dominated channel.

## AFC1. Primary existence input checked independently

I independently opened Shmerkin's primary arXiv PDF,
[1510.07596v3](https://arxiv.org/pdf/1510.07596), and read Theorem A
on page 3. It supplies exactly the probability measure used: for any
dimension t in (0,1), every Fourier exponent below t/2 is available,
together with both upper and lower t-power ball bounds on its support.
The no-arithmetic-progression conclusion is unnecessary here. The
primary retrieval reference was `turn50view0`, lines 92--108.

## AFC2. Localization and the difference set

The smooth cutoff can be supported away from the circle coordinate
cut and can have positive mass. Multiplying by its uniformly smooth
theta-modulated version gives rapidly decreasing Fourier coefficients
uniformly for theta in [-1/2,1/2]. Their convolution with the original
integer Fourier coefficients gives the claimed real-frequency decay,
with one constant for the fixed localized measure.

The lower mass bound gives an O(r^(-t)) covering number for the full
original support, and therefore also for the localized compact C.
Covering each pair of its covering intervals gives an O(r^(-2t))
cover of C-C. Since t<1/2, its Lebesgue outer measure tends to zero.
Compactness then makes C-C closed and nowhere dense. This argument
does use the covering bound, not an invalid deduction from Hausdorff
dimension alone.

## AFC3. The perfect selector and exact decoding

At a fixed construction level, each new center avoids a finite union
of translates of the closed nowhere-dense set C-C. It can therefore
be chosen inside its prescribed parent interior. After finitely many
centers are chosen, shrinking their intervals makes every distinct
pair of interval differences disjoint from C-C. Later nesting retains
this separation. The binary construction with shrinking diameters
produces a compact perfect set S and proves (S-S) intersect (C-C)={0}.

Consequently addition is injective on C x S and its inverse is
continuous on the compact image. Each small cylinder S_j retains the
same property. The binary-digit map of Phi(B) is Borel and invertible
outside the dyadic null set. Thus the observation U+s_j(B) recovers
B almost surely. The finite-quantizer argument proves infinite mutual
information without invoking differential entropy.

## AFC4. Noise comparison and time-average scope

For a centered Cauchy density of width eta, the second derivative of
its negative logarithm is bounded above by 2/eta^2; its first derivative
has zero mean and is integrable. Taylor's formula therefore gives
the stated translation KL upper bound. Comparing the two joint laws
of (U, observation) before discarding U is legitimate even though U
is singular. The shifts differ by at most eps_j, so data processing
and the arbitrary-reference entropy inequality give

    I(B;U+s_j(B)+eta_j Z)<=eps_j^2/eta_j^2.

Choosing eps_j=o(eta_j) with eta_j tending to zero proves the noisy
information limit while leaving the background Fourier constant
unchanged. An independent visible time label, with a fixed bounded
probability density, preserves these same assertions after averaging.

The latter observation rules out an implication based solely on the
uniform conditional Fourier bound plus an independent time average.
It does not supply the actual selected-clock chronology, state-field
response, or occupation domination required by TGI/MSF. That final
scope distinction is correctly retained in the source.

