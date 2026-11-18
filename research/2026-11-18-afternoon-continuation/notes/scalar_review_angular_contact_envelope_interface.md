# SC-ACI30-A1 — Audit of the angular contact and envelope interface

Date: 2026-11-18. Auditor: /root/repository_identity.

**Verdict: NO_GAP_FOUND in the stated auxiliary identities and diagnostic.**

Audited ACI30: \`24e659d24516e5728b6b85f8c781940508091718\`, \`forecast_angular_contact_envelope_source_interface.md\`.

## Angular replacement

For each direction, the full-row directional integral lies in
\[
 [\lambda P-\Lambda N,\ \Lambda P-\lambda N].
\]
If \(J=P-N\ge0\), the distance from this interval to \([\lambda J,\Lambda J]\) is at most \((\Lambda-\lambda)N\) on either side. If \(J\le0\), the same argument gives \((\Lambda-\lambda)P\). The \(J=0\) case is included because \(|\ell|\le(\Lambda-\lambda)P\). Thus clipping \(\ell/J\) gives the exact displayed residual bound. Measurability and increment evenness are preserved. The identity is for the tested equation, not a transfer of path laws.

## Envelope derivatives and small marks

For the velocity-only envelope, fixing an active representation and differentiating in time and position at an assumed differentiability point gives the barycentric derivatives. Its kinetic material derivative consequently retains exactly the displayed term \(\sum\theta_j(v-v_j)\cdot\nabla_xu(z_j)\). Velocity contact does not remove it.

For the full phase envelope, every interior smooth active contact has the same full supporting gradient. In particular \(\nabla_xu(z_j)=p_x\), and the barycenter identity for velocity removes the transport commutator. This proves the exact material derivative formula under the stated attainment and differentiability assumptions.

Convexity at each shifted barycenter gives
\(\delta_w^2\Gamma(z)\le\sum\theta_j\delta_w^2\Gamma(z_j)\).
At each active contact, \(0\le\delta_w^2\Gamma(z_j)\le\delta_w^2u(z_j)\). The latter has a classical \(O(|w|^2)\) bound on the prescribed interior receivers, so all small stable integrals used in the argument are finite. Multiplication by the true \(q_j\ge\lambda\), followed by the original bounded large-receiver estimate, gives precisely the stated constant-row small-mark inequality with the barycentric source \(\sum\theta_jF(z_j)\).

The source does not assert a classical global envelope or omit the later regularization and boundary obligations.

## Off-contact source diagnostic

For \(u(t,x,v)=-t\phi(x)\), the full stable operator is exactly zero because the function is velocity independent. On a product phase box its phase convex envelope is also velocity independent: convexification in \(x\) already provides an admissible full-phase minorant, and restriction to every fixed \(v\) gives the reverse bound.

The two equal minima at the maxima of \(\phi\) force this envelope to equal \(-t\) between them. On the central noncontact strip, \(u=Tu=0\) but \(T\Gamma=-1\), while a velocity-independent extension has \(L_\sigma\Gamma=0\). Thus the current-point contact-indicator source cannot replace the barycentric contact source. All true velocity tails are zero in this exact example. Even if one retains only the coarser tail bound proportional to \(\|u\|_\infty=t\), a sufficiently short positive time interval gives the same contradiction.

This rejects the proposed pointwise localization, not an integral ABP argument that retains a contact correspondence and its geometric Jacobian. No unrestricted regularity consequence is claimed.
