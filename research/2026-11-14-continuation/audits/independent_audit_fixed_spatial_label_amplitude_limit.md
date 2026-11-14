# Independent audit of the fixed spatial-label limit

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the stated fixed-prior and fixed-label scope.**

Audited source: `../notes/fixed_spatial_labels_have_vanishing_small_age_amplitude_gap.md`,
SPL version 1, exact blob
`bcd676c0787b9bf5ce89a4df08213dc8c90b268b`.

For every fixed velocity probability law, hV tends to zero in
probability by tightness, with no moment hypothesis. The full
stable noise also tends to zero by scaling. Thus the actual
observation tends to X in probability. Approximating a fixed
spatial L2 label by bounded uniformly continuous spatial functions
and using the least-squares projection property proves that its
conditional prediction error tends to zero. Both amplitude
potentials approach the SAME full input L2 norm, so their
nonnegative difference tends to zero and has sublinear logarithmic
Cesaro integral. No changing-prior or changing-label rate follows.

The general residual statement is justified on that same input
probability: the amplitude gap is at most the coarser observation's
prediction error; testing it against g(Y_h), then letting h decrease
and g approach E[c|X] in L2, gives the bound E Var(c|X). The cross
term with an unbounded L2 label is paid by Cauchy--Schwarz and the
bounded-function displacement convergence. This proves SPL5
without replacing one amplitude's prior or denominator by another.

The quantitative Holder-label claim retains the correct dependence
on the spatial modulus and a positive velocity p moment. For
p<min(2 eta,sigma), the bounded squared modulus is at most a
constant times the pth displacement power; full stable scaling
then gives the two powers displayed in the source. Their dh/h
integrals are finite with the stated 1/p dependence.

For CGL's designated graph color, the conditional law of the bit
given X is exactly fair. Its linear spatial-decoder error is 1/2
and its squared error is at least 1/4. The finite-annulus native
energy check is also valid: both sender velocities have uniformly
positive jump density to the same fixed receiving interval, so
the sum of their square energies controls their value difference
squared. The average difference is exactly 1-2e; Jensen gives
SPL7, up to the harmless structural constant already denoted c.
Every other physical mark remains in the full energy.

No correction is required. The source explicitly keeps distinct
the auxiliary coefficient label in the amplitude criterion and
the immutable bit in the native fine budget. It does not infer
small native work for a changing spatial decoder from the fact
that its pure velocity square is zero.
