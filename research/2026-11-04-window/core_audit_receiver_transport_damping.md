# Independent audit of receiver transport damping

Date: 2026-11-04. Auditor: /root/core_response.
Source: challenge_receiver_transport_damping.md, frozen Git blob
6b718381b30b4df004498e1ee05b8ea7f5f74e85.
Result: **NO_GAP_FOUND in RTD1--3 as stated.**
The essential-source neighborhood-positivity condition was made
explicit during this audit. No endpoint-coverage conclusion is audited.

## 1. The receiving-ball comparison

From \(Th\ge a_*+M\) and the original source inequality,
\(L_kh\le-M\) throughout the receiving ball. A fixed compact bump
\(\phi((v-c)/r)\) has absolute stable generator at most
\(C_\phi r^{-\sigma}\), uniformly over the allowed rows.
For \(A=Mr^\sigma/(2C_\phi)\), a negative minimum of \(h-A\phi\)
is attained inside the ball: outside it \(\phi=0\) and \(h\ge0\).
At that source every actual second difference of \(h\) dominates
the corresponding second difference of \(A\phi\). Thus
\(L_kh\ge A L_k\phi\ge-M/2\), a contradiction. This proves
\(h\ge cMr^\sigma\) on the half ball without differentiating the
unknown row or the receiving profile.

Equivalently, \(M^-h\le L_kh\le-M\), whereas monotonicity at the
negative minimum gives \(M^-h\ge A M^-\phi\ge-M/2\).
This confirms the direction needed for the essential-source version.

## 2. Payment at the actual quadratic contact

At \(h(v_*)=D\), the global quadratic lower support and nonnegativity
give separately
\(\delta_w^2h\ge-2b|w|^2\) and
\(\delta_w^2h\ge-2D\). Therefore
\[
 \int(\delta_w^2h)_-\,\nu(dw)
 \le Cb^{\sigma/2}D^{1-\sigma/2}.
\]
The scaling follows by splitting at \(\sqrt{D/b}\); for \(D=0\)
the negative part vanishes identically.

The mark set \(v_*+w\in B_{r/2}(c)\) has measure at least
\(c r^d(R+r)^{-d-\sigma}\), where \(R=|c-v_*|\ge2r\).
On it the first comparison and the nonnegative opposite receiver
give
\(\delta_w^2h\ge cMr^\sigma-2D\).
Splitting the original row into positive and negative curvature,
and using \(L_kh(v_*)\le S_*\), yields RTD5. Replacing \(S_*\) by
its positive part only weakens the resulting upper bound.

Solving that positive-part inequality gives
\[
 M\le CD r^{-\sigma}
 +C(R+r)^{d+\sigma}r^{-d-\sigma}
       [(S_*)_++b^{\sigma/2}D^{1-\sigma/2}],
\]
including the case in which the positive bracket was initially zero.
The radius and power factors in RTD6 are correct.

## 3. Essential-source scope

The amended source explicitly requires full receiving nonnegativity
on nearby source spacetime fibers for the essential-source passage.
That hypothesis is supplied in the native LPB/NPL application.
Positivity only at one frozen fiber would not have bounded the
negative far tail while approaching it through equation points.

With the stated neighborhood positivity and locally uniform source
cap, the omitted adverse outer tail is at most
\(C h(\text{source})R_{\rm outer}^{-\sigma}\).
Finite receiving annuli are classical; the Pucci expression and
transport pass to the contact before the outer-radius limit.
The receiving transport lower bound is stable under this local
classical passage, with an arbitrarily small slack. No Borel source
row is assigned a favorable value on a null exceptional set.

## 4. Affine branching calibration and its limit

For the local affine interpolation
\(h(t,x,v)=Mt-Mxv+\psi(v)\), the exact transport jet at \(x=0\) is
\(M(1-v^2)\). On \(|v|<1/2\) it is at least \(3M/4\), and at the
contact velocity \(v_*=1\) it is zero. If \(M\) exceeds a fixed
multiple of the upper source cap, the receiving transport gap in
RTD1 is a fixed positive fraction of \(M\). Using \(r=1/2\), \(R=1\)
therefore gives RTD8. The arbitrary receiving profile and
nonnegative exterior remain in the proof.

The supported conclusion is that this particular smooth affine
interpolation cannot realize an arbitrarily large expansion rate
with bounded source and one bounded quadratic-contact budget.
RTD does not prove that every large spatial Jacobian creates a
receiving ball with this transport sign, and it does not constrain
arbitrary intermediate-velocity transport jets by assumption.
That missing geometric/source implication remains explicit.
