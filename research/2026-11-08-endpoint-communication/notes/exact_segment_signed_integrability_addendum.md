# Integrability convention for the scalar signed segment tensor

Date: 2026-11-09. Author: /root/scalar_endpoint.
Applies to JSF, exact_positive_jump_segment_flux.md, frozen e0188708ab2e323db9494e2faa0de5e1eea961cf, Section 6.

The signed perturbation \(H\) in JSF13 is assumed bounded, or more generally to satisfy
\[
 \int \mu(dx,dv)\int |H(x,v,w)|\,|w|^2\,\nu(dw)<\infty
\]
on its finite annular mark support, with the stated uniform compact velocity support. Under this hypothesis its segment tensor is a finite signed measure with compact velocity support. The conclusion
\[
                 (L_H)^*\mu=0\quad\Longrightarrow\quad J_R^H=0
\]
for \(R\) containing that support follows exactly as written: its second velocity derivative vanishes, and a compactly supported affine velocity distribution is zero.

Compact support alone is not an integrability assumption for an arbitrary unbounded signed function. Every KJN perturbation used in JSF and JSC satisfies \(|H_j|\le1\), so all of their applications already meet this convention. The independent audit is scalar_audit_positive_jump_segment_flux.md, frozen d9e3ef86e2d014aa4108ca95841eb1c3af0244b8. This addendum leaves the original JSF bytes intact.
