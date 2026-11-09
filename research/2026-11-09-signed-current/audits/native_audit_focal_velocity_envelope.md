# Native audit of the one-sided focal velocity envelope

Date: 2026-11-09 UTC. Auditor: /root/native_regularization.

Source reviewed in full:
\`notes/focal_velocity_envelopes_preserve_one_sided_pucci.md\`,
Git blob \`822fc2352e80403f49c38a1b2f6f0076c3ea2be9\` (FVE).

Verdict: **NO_GAP_FOUND in the stated one-sided viscosity interface**.
This review independently reconstructs FVE3 from its displayed classical
hypotheses. No cited geometric/native theorem is needed for that proof.
The result does not supply envelope comparison or a target resolution.

## 1. Envelope and penalty

The minimizing velocity obeys
\(\epsilon\phi_p(v)\le\operatorname{osc}U\) by comparison with \(v=0\).
This is a compact velocity constraint for every fixed positive
\(\epsilon,p\), uniform on a compact time/position set. It gives attainment
and continuity of both envelopes. It is not a structural velocity bound
as the penalty parameters vanish.

The Hessian is
\[
D^2\phi_p=p(1+|v|^2)^{p/2-1}{\rm Id}
 +p(p-2)(1+|v|^2)^{p/2-2}v\otimes v,
\]
whose norm is at most \(3p\) for \(0<p\le1\).
For large marks the difference estimate follows because
\(a\mapsto(a+b)^p-a^p\) decreases for \(a\ge1\).
The displayed exponent-mean-value bound is uniform for
\(p\le p_0<\sigma\), and its stable tail integral converges.
Thus FVE5 has the claimed \(C\epsilon p\) full-tail error.

## 2. Contact and exact sign

At a lower envelope contact,
\(U(t,x,v)\ge\psi(t,x+(L-t)v)-\epsilon\phi_p(v)\).
The kinetic transport derivative of the right side at the source equals
\(\partial_t\psi\): the two terms involving \(v\cdot\nabla_a\psi\)
cancel exactly.

At every velocity receiver, the definition of the infimum gives
\(\delta_w^2U\ge\delta_{\tau w}^2g^- -
\epsilon\delta_w^2\phi_p\). The physical receiving position remains
\(x_0\). The shift in the focal position is precisely \(\tau w\).
The positive scalar substitution \(h=\tau w\) gives the factor
\(\tau^\sigma\), with no change of the ellipticity interval or
increment-evenness.

For a lower nonlocal test, replacing the envelope locally by the test
and retaining its true exterior values preserves the preceding
comparison at every mark. Its integrals are legitimate using the local
test Hessian and the bounded envelope plus the sub-\(\sigma\) penalty.

Finally,
\(f=TU-L_qU\le\partial_t\psi-\tau^\sigma M^-g^-_\psi+C\epsilon p\).
This yields the supersolution inequality with right side
\(-F_0-C\epsilon p\). Applying it to \(-U\) gives the asserted
upper-envelope inequality with \(M^+\). Both orientations were checked;
neither treats a supremum envelope as an infimum.

## 3. Scope retained

The pointwise original equation is used at the actual winning source
state. If only an almost-everywhere equation is known, the pointwise
Pucci repair remains a required input. Likewise a local equation only
supports contacts whose winning states remain inside that region.

The factor \(\tau^\sigma\) degenerates at the focal time. The proof does
not assert a uniform ellipticity bound there. The two envelopes can stay
far apart even for a velocity-independent spatial field, as FVE9
illustrates; its unpaid transport source is explicit. No actual-law
curvature or transport estimate is transferred to the new envelope
winners by this audit.

