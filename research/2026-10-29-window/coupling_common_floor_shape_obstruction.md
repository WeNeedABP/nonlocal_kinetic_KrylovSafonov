# The shape obstructions hold for every bounded common-floor pairing

Date: 2026-10-29. Author: /root/coupling.
Status: written proof, awaiting separate review. This is an obstruction to
specified safe residual/common-floor generator criteria, not to all joint
couplings or to the exact PDE.

Dependencies: `coupling_fixed_shape_full_obstruction.md` (FSO) and
`coupling_normalized_shape_compactness_obstruction.md` (NCO). This note proves
the only changed ingredient needed to extend both statements. It does not
alter their frozen source files.

## CFO. A larger action family

Fix sigma in (0,2), lambda>0, p=1+sigma and beta=1/p. At the normalized
positive spatial difference Y=1 let

    H(z)=log S(z)+psi(theta(z)),
    q_H(z,w)=[H(z+w)+H(z-w)-2H(z)]/2.

For each finite z allow ANY nonnegative joint Levy measure Pi on pairs
(w1,w0), possibly with one coordinate zero, whose two nonzero coordinate
marginals are each dominated by lambda |w|^(-1-sigma)dw. Central symmetry
is not assumed. Use the original coordinate compensators:

    J_Pi H(z)=integral [H(z+w1-w0)-H(z)
              -H'(z)(w1 1_(|w1|<=1)-w0 1_(|w0|<=1))] dPi.

Consider the safe generator

    G_H(z,Pi)=beta z[1-z H'(z)]
       +(Lambda-lambda) integral (q_H(z,w))_+ |w|^(-1-sigma)dw
       +J_Pi H(z).                                    (CFO1)

This unscaled generator differs from the radial-clock normalization by
the positive factor S(z)^sigma, so its sign is the same. The action family
contains every pairing of a common lower stable floor followed by
synchronization of unused common intensity. Its independently evolving
unmatched part is still estimated by the displayed positive-part envelope.
It includes PCS/PSR and common-floor cycle or layer rearrangements. It does
not include every possible coupling of the full unequal original rows.

FSO and NCO remain true with this enlarged action family: amplitude scaling
of any one fixed periodic C2 angular shape cannot reach arbitrary contrast;
and any successful sequence with fixed sigma,lambda and contrast tending to
infinity must have normalized angular curvature tending to infinity.

## 1. Uniform lower bound for all common-floor actions at a fixed ratio

Fix a finite z0 and write H_A=H0+A g, H0=log S, g=psi0 composed with theta,
where g is bounded C2 and A>=0. Split the joint mark space into

    E_small={max(|w1|,|w0|)<=1},
    E_large={max(|w1|,|w0|)>1}.

On E_small the compensator is H_A'(z0)(w1-w0), and Taylor's theorem gives

    integrand >= -C(1+A)(|w1|^2+|w0|^2).

Here C depends on the second derivatives of H0 and g on [z0-2,z0+2].
The marginal bound gives

    integral_(E_small)(|w1|^2+|w0|^2)dPi
                   <= 4 lambda/(2-sigma).

On E_large, the mass of Pi is at most the sum of the two marginal masses
outside [-1,1], hence at most 4 lambda/sigma. Because H0>=0 and g is bounded,

    H_A(z0+w1-w0)-H_A(z0) >= -H0(z0)-A osc(g).

The absolute value of the coordinate-compensator expression on E_large is
at most 2|H_A'(z0)| <= C(1+A). Therefore

    J_Pi H_A(z0) >= -C lambda(1+A)                    (CFO2)

uniformly over ALL admitted Pi. The integral is also well-defined: its
positive large-mark part grows at most logarithmically plus a bounded
multiple of A, which is integrable under the stable marginal tails.

The estimate remains uniform for any family of normalized g with bounded
C2 norms on [z0-2,z0+2] and bounded global oscillation. This is the family
used in NCO's compactness proof.

## 2. Fixed shapes

For a bounded nonconstant g, the FSO midpoint-concavity argument gives a
fixed z0 with

    P=integral (q_g(z0,w))_+ |w|^(-1-sigma)dw >0.

The baseline absolute integral J0 of q_(H0) is finite, and the deterministic
term in (CFO1) is bounded below by -C(1+A). Thus (CFO2) gives

    G_(H_A)(z0,Pi)
           >= (Lambda-lambda)(A P-J0)-C(1+A)           (CFO3)

for every action. This excludes all sufficiently large amplitudes at a
finite contrast depending on the fixed shape, just as in FSO.

For the remaining bounded amplitudes, take a global minimum z* of H_A.
There H_A'=0, and

    J_Pi H_A(z*)>=0

for every Pi, without symmetry or evenness assumptions. The same global
minimum tail lower bound used in FSO therefore applies. It excludes the
remaining amplitudes at a finite contrast. The constant-shape case fails
at z=0, where drift is zero and every jump increment is nonnegative.

## 3. Normalized shape compactness

Suppose successful profiles existed at contrasts tending to infinity with
||psi_n''||/osc(psi_n) bounded. As in NCO, the oscillations M_n tend to
infinity by the global-minimum bound; the normalized profiles have a C1
convergent subsequence with nonconstant limit. A positive centered increment
of that limit gives one fixed finite ratio and one fixed mark interval with
positive increment for all sufficiently large n.

At that ratio the uniform version of (CFO2) makes the total favorable control
only O(1+M_n), whereas the safe positive residual is at least

    (Lambda_n-lambda)(P M_n-J0)

with fixed P>0. The deterministic term is also O(1+M_n). The resulting
positive lower bound contradicts strict safe negativity. This proves the
same normalized-curvature divergence for the enlarged family.

## Limitation

This theorem retains the worst-case positive-part estimate for an unmatched
residual. A pairing that uses the FULL unequal rows and avoids that
decomposition is outside the statement. So are finite-duration couplings
and noncoadapted endpoint couplings. No target counterexample is obtained.
