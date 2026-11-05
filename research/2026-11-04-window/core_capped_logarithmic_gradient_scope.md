# The gradient coercivity actually retained by a capped native contact

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: CCG. Status: exact local refinement and scope clarification.

Inputs:
- MCB, core_large_power_capped_native_barrier.md, frozen
  c150a01ce3d432a1e09508da04ee05964069d077;
- its independent receipt, regularization_audit_large_power_capped_barrier.md,
  frozen 62d0216790fdb9a4de9e6c91c78a5764187365ad;
- RCGC, regularization_retained_cosh_contact_coercivity.md, frozen
  40eacd41743a1a115094eed0c5b3c0dfed832ebc.

The warning about combining RCGC with the unrestricted capped branch
was independently raised by /root/core_challenge. The calculation
below makes the retained term explicit.

## CCG1. A legitimate truncated cosh bound

Use the single-source notation of MCB. Suppose the logarithmic
contact has gradient \(p\) and quadratic allowance \(b|q|^2\).
Set
\[
 R=c_*V/M,\quad P=|p|R,\quad \beta=bR^2,
\]
with the same structural \(c_*\) as MCB. Define
\[
 {\cal J}_\beta(P)=
 \int_{|z|\le1}e^{-\beta|z|^2}
       [\cosh(Pz_1)-1]|z|^{-d-\sigma}\,dz.
\]
This integral is finite and nonnegative. The exact original-row
capped calculation gives
\[
 \frac{L_kW}{u}\ge
 \lambda R^{-\sigma}{\cal J}_\beta(P)
 -C\Lambda[b^{\sigma/2}+M^\sigma V^{-\sigma}].           \tag{CCG1}
\]
The corresponding time/source terms are exactly those in MCB2.

Indeed, on \(|q|\le R\),
\[
 \frac{\delta_q^2u}{u}
 \ge2e^{-b|q|^2}[\cosh(p\cdot q)-1]
                    -2[1-e^{-b|q|^2}].
\]
Use the lower row bound only on the first, nonnegative term, and
the upper row bound on the second. Subtract the actual local
barrier difference using MCB11. On \(|q|>R\), retain the original
range cap MCB13. This is exactly CCG1 after scaling; no positive
receiving term outside the justified local radius has been added.

For fixed structural constants,
\[
 {\cal J}_\beta(P)\ge c e^{-\beta}P^2,\qquad 0\le P\le1,
\]
and
\[
 {\cal J}_\beta(P)\ge
 c e^{-\beta}[\cosh(P/2)-1],\qquad P\ge0.                \tag{CCG2}
\]
The first follows by integrating the quadratic lower bound for
\(\cosh-1\) on a fixed ball. The second follows on a fixed cone
inside \(\{1/2\le |z|\le1,\ z_1\ge1/2\}\), which has positive
structural measure. Thus a genuine exponential gain survives when
the dimensionless LOCAL gradient \(|p|V/M\) is large.

The pair-sum version is obtained coordinate by coordinate with
the same denominator \(Z=u_0+u_1\), exactly as in MCB3.

## CCG2. Why the full RCGC term does not follow

RCGC's full Gaussian integral uses all receiving marks and a literal
equation/source bound for \(u\), including its full generator.
For the unrestricted MCB choice
\(\Psi_M=Y^MV^{\sigma-M}+V^\sigma\), this generator need not exist:
the \(V^\sigma\) tail already has borderline divergent absolute
stable integral. MCB bounds \(L_kW/u\) by a minimum of the contact
and the ORIGINAL range estimate. It does not prove
\[
 L_ku/u-CM^\sigma V^{-\sigma}
\]
is a meaningful lower expression on all marks.

Consequently one cannot append the full RCGC term
\(b^{\sigma/2}{\cal H}(|p|/\sqrt b)\) to MCB merely by subtracting
\(CM^\sigma V^{-\sigma}\). The large marks used by the exponential
saddle may lie outside \(V/M\), where the proof has switched to the
original range cap. That cap need not retain their positive cosh
contribution.

For the proposed large-power contact regime
\[
 V\asymp A,\qquad M\asymp L,\qquad
 b\asymp L/A^2,\qquad |p|\asymp Lf/A,\quad 0\le f\le1,
\]
one has
\[
 P=|p|R\asymp f,\qquad \beta=bR^2\asymp L^{-1}.
\]
The local gain CCG1 is then at most of the scale allowed by
\({\cal J}_\beta(P)\) on a bounded \(P\)-interval. It supplies no
exponential amplification in \(L\). The full formal saddle scale
\(|p|/b\asymp fA\) is much larger than the justified receiving radius
\(A/L\) when \(fL\) is large.

This is separate from RSC's exact cancellation of the TOTAL contact
gradient. Both issues must be addressed before using a large-\(M\)
capped barrier to obtain a temporal maximum contradiction. Neither
MCB nor CCG claims to address them.
