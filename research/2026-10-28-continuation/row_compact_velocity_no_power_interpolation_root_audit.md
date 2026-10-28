# Root audit of compact-prior information non-interpolation

Date: 2026-10-28. Reviewer: /root.
FROZEN_SOURCE_GIT_BLOB: 13f172ea86e0a133aab8f2061780750ee36adb2f
VERDICT: NO_GAP_FOUND in the stated static-prior scope.

The reviewer read the entire candidate, independently reconstructed the
scale and amplitude calculations, and reread BSD2's exact polynomial
reference-kernel lower bound. SE's previously audited positive-scale
kernel/generator facts are imported; no variable-coefficient density
theorem is used.

The killed stable occupation is a bounded compact velocity density:
short-time domination by the full stable convolution and long-time
semigroup splitting with exponential survival give an integrable
uniform density bound. Its finite positive mean lifetime follows from
an interior start and the independent finite rate of jumps larger than
two. Dynkin's formula gives A0 rho=(exit-initial)/m with the stated sign.
Large exit locations require large jumps, so optional compensation pays
the logarithmic exit moment; boundary hitting without a jump is harmless.

Nearest-opposite-support classification pays the explicit Shannon Dini
bound. The split n<=sqrt(log(1/h)/2) gives exponential error there and
a remaining mass of order log(1/h)^(-5/2). Binary Fano and conditioning
on the extra velocity coordinate are used in the correct direction.

For the vertical KL bound, the binary perspective derivative is exactly
sum_i (-log b_i) A0 q_i. Binary symmetric-channel regularization keeps
the posteriors bounded away from zero and preserves positive source and
sink measures. The unflipped sink uses b_i^epsilon>=(1-epsilon)b_i;
the flipped sink has weight epsilon and posterior at least epsilon.
Dropping the negative initial-source contribution is therefore valid.
BSD2 and compact prior support pay the remaining logarithmic sink bound.
Fatou gives full ordinary posterior KL, without a compact-support
translation-ratio assumption.

The amplitude identity is integrated for one fixed prior. Since
M_h^a-B_h^a=(a/h)G_h, Tonelli and the Shannon Dini bound select one fixed
amplitude with finite unweighted oblique information. This is not an
h-dependent selection. The final common phase dilation has
ell^sigma=1/a, so it converts that smoother to the prescribed coefficient;
the corresponding jump-energy factor is exactly a.

At the nth spatial pair the spatial and velocity scales are delta_n and
epsilon_n. The exact rescaling has prefactor delta_n/m_n. Translation
continuity of rho gives the full-sequence local L1 limit. Other pairs
are separated by at least c2^(-n), and the stable spatial tail gives the
displayed vanishing error. Receiver translations preserve this joint
convergence. On shears r=hu, marks w=epsilon_n W, and h=h_n t, the
stable mark factor h_n^(-1) cancels dh=h_n dt. Thus Fatou gives a positive
order-m_n information contribution on every sufficiently large scale
band. The limiting binary posterior is nonconstant; invariance under
an interval of shifts would force constancy and contradict the distinct
unit translates of an integrable density. The subsequence argument
justifies a full liminf, and disjoint bands force every negative-power
integral to diverge.

This strengthens the earlier Cauchy-prior diagnostic to compact phase
support and Shannon Dini control. It remains a static product prior.
No physical kinetic equation, actual all-time tag, full tagged support,
or sharp live-defect supermartingale is constructed. These dynamical
hypotheses remain possible sources of the missing estimate, and the
authoritative Holder problem is not resolved by this audit.
