# Audit of the same-prior zero-ridge pressure-current transfer

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Verdict: **NO_GAP_FOUND at the stated ordinary-law, same-prior scope.**

Target: ZPT26 v1,
`notes/native_same_prior_zero_ridge_pressure_current_transfer.md`,
exact blob `d7b01cbb23d3d2be6f34e36cc6ac8a5c58ab4a4f`.

I read the full frozen proof and independently reconstructed every
exponent and the complete bilinear current difference. The earlier
HPG8 pressure-norm mechanism and ARS score identity were already
read and checked. The author and parent discussed this interface
before the freeze; my related identification of the HPG8 antecedent
is disclosed in the note.

## 1. Same current projection and full weighted residual

At one unchanged output prior, the affine projection P and residual
1-P are linear in the target. Their base moments, covariance and
observation do not depend on whether the target is U, I, or D=U-I.
Thus F_D=F_U-F_I and e_D=e_U-e_I exactly.

The covariance lower bound gives

    |b_D|^2<=kappa^(-1)d_y,
    d_y=E_y D^2,

by conditional Schur. The expansion of
e_D=D-E_yD-b_D dot A gives ZPT4 with its three terms, and retains
the full centered fourth moment in the last one.

For the first term, Holder uses D bounded by one and gives
delta^(1-2/p)(E|A|^p)^(2/p). For the second and third, d_y<=1
and output Holder give the respective exponents 1-2/p and 1-4/p.
Conditional centering costs only a p-dependent constant in
E|A|^p<=C_p E|V|^p.

Because kappa<=1 and delta<=1, the weaker exponent 1-4/p absorbs
all three terms. This verifies ZPT6 exactly for every p>4.
The seminorm triangle inequality then proves ZPT7. The same
argument for the bounded bit and the zero target proves ZPT8.

No instantaneous fresh receiver energy, output-density maximum
or rare-color normalization is introduced.

## 2. Complete current difference

ARS gives the risk-weighted output gradient bound for D as well
as U. In particular

    E|grad F_D|^2<=C epsilon^(-2)delta.

The identity

    T_U-T_I
      =2E[e_D A dot grad F_U]
          +2E[e_I A dot grad F_D]

is the full difference of the two quadratic transport functionals.
It includes the change of the residual and of the current predictor.
No mixed refit is omitted.

Cauchy--Schwarz on the first term gives
C epsilon^(-1)kappa^(-1/2)delta^((1-4/p)/2).
The second gives the stronger delta^(1/2) power with the same
structural factors. Since delta<=1, the displayed ZPT11 follows.
The result is an absolute estimate of the actual scalar pressure
current, not merely weak convergence of its value functional.

## 3. Time and original-birth integration

For a fixed strip, Holder gives

    int_J delta_t^a dt
       <=|J|^(1-a)(int_J delta_t dt)^a,

where a=(1-4/p)/2. This verifies ZPT12. The same argument applies
over a prescribed finite mixture of normalized original birth fibers,
provided the declared covariance floor, elapsed-time buffer and
moment constants are uniform there. The mixture's actual positive
weights and total mass remain in the bound.

The native L1 fidelity controls the L2 fidelity because |U-I|<=1.
This does not license replacing the original prior by a recent,
count-reweighted or future-event-conditioned law. The note explicitly
retains those restrictions.

## 4. Noise schedules

MAL supplies kappa>=c epsilon^beta, with
beta=min(1,2/(1+sigma)), and the additional logarithmic gain at
sigma=1. Thus the polynomial observation loss in ZPT13 is exactly
epsilon^(-1-beta/2).

Setting epsilon=delta_nat^b gives the remaining power
a-b(1+beta/2), positive precisely under the stated strict condition.
The improved critical-order factor is
[log(1/epsilon)]^(-1/2), with the correct sign.

This schedule pays ONLY this particular current-transfer error.
It does not establish a native fine face for raw-position noise,
identify a TBC observation with raw position, or supply an
incoming-source fidelity bound. These limitations are explicit
and essential.

## 5. Complete ledger and source

The physical collision in ZPT14 keeps b_U, the actual row, the
actual full work W_U, and the favorable feature square. Only the
pressure term is replaced by T_I plus the checked absolute
same-prior error. There is still no sign for T_I.

For an external recent source, the own-value/refit term remains

    [R_nu-R_B-E_B(F_nu-F_B)^2]/h.

The same-prior error delta is not used to pay an integral against B.
The true eta reset remains inside the original physical generator
and is not counted twice.

## 6. Verdict and exact remaining obligation

The complete ZPT estimate is accepted. It quantitatively reduces
the live pressure current to the immutable one on the SAME
ordinary law and compatible buffered observation, with full tails
and the stated finite-moment premise.

It does not control the immutable pressure, the old-parent source,
or the required fine observation face. Those are the exact remaining
obligations; no native communication or target theorem is asserted.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
