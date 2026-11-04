# Audit of the variable-well source geometry

Date: 2026-11-04. Auditor: /root/core_response.
Audited source: `challenge_variable_well_source_geometry.md`,
Git blob `15f78a35581ffa72d5fdcb5153173ce6ed1be332`.
Disposition: **NO_GAP_FOUND in the stated finite-dimensional profile class.**

The initial source version was read in full and the revised first-derivative
premise was checked. The revision is material for the local-tail extension:
uniform height and smoothness only at the off-corner tests would not
control the derivative at an actual center winner. The final version
explicitly supplies the required uniform first-derivative bound.

## 1. Complete-profile collision and transport calculations

The selected off-corner stable operators are uniformly bounded by
\(C A L^{-\sigma}\). After \(w=Lz\), the small marks remain in a fixed
smooth profile neighborhood; marks reaching the rounded center have
a uniformly positive scaled size; the tail sees the bounded profile.
No uniform second derivative at the corner is used.

For \(z=(v-S)/L\) and \(D_S=\partial_t+S\partial_x\), independent
differentiation gives
\[
TF=D_Sh+zLh_x-(D_SA+zLA_x)\phi
 +(A/L)\phi'D_SS+A z\phi'S_x
 +(A/L)z\phi'D_SL+A z^2\phi'L_x.
\]
Thus both even and odd formulas in VWS6 and VWS8 have the correct
signs and powers of \(L\).

The even matrix has rows
\((1,r,r)\) at \(r=1/2,1\) and \((1,P_0,0)\) at the cap.
Its determinant is nonzero. It separately controls \(D_Sh\),
\(D_SA\), and \(A(S_x+D_S\log L)\); this separation would fail using
only a pure-power portion of the profile.

The odd matrix has rows \((1,r,1/r,r)\) at the three distinct linear
radii and \((1,P_0,0,0)\) at the cap. A linear combination vanishing
on the first three rows must have zero constant and inverse-radius
coefficients, and opposite second/fourth coefficients. The cap then
forces both remaining coefficients to vanish. The claimed
\(L/A\), \(L\), and \(1/L\) normalizations in VWS9 follow.

## 2. Flow and effective pinning-width relations

Along the classical flow \(x'=S\),
\[
(\log J)'=S_x,\qquad
(\log A)'=D_S\log A,\qquad
(\log(JL))'=S_x+D_S\log L.
\]
Integration gives VWS11. Since
\(P_{\rm pin}=A/(2B_{\rm env}L)\),
\[
(\log(P_{\rm pin}/J))'
=D_S\log A-(S_x+D_S\log L),
\]
which gives VWS12 with the stated doubled constant.

The distinction between profile width \(L\) and center pinning width
\(A/(B_{\rm env}L)\) is correct. The bounded cap supplies an additional
height restriction and cannot enlarge the actual pinning interval.
When \(A=B_{\rm well}L^2\) with fixed \(B_{\rm well}\), the even
relations control \(D_S\log L\) and then \(S_x\) separately, giving
the stated fan estimate.

The transport-invariant independent-depth/width example is also
correct: \(S=(x-x_k)/\tau\), \(L=K_0/\tau\), constant \(A\), makes
the profile argument \((\tau v-(x-x_k))/K_0\) invariant under free
transport. The calculation retains its zero-width pinning startup
instead of declaring that cancellation impossible.

## 3. Local well and actual native exterior

At the actual envelope contact, NWC's compensated first-difference
estimate gives
\(\int|q|\,d\nu\le C(N_*+B_{\rm env}+D)\).
The revised uniform first-derivative bound at the center, together
with stationarity and the smooth remainder, gives
\[
|q(u-v_*)|\le C(A+B_{\rm env}L^2).
\]
The local test curvature is
\(C(A/L^2+B_{\rm env})|w|^2\).
The small marks and the center subtraction therefore cost
\(C(A L^{-\sigma}+B_{\rm env}L^{2-\sigma})\).
The translated far \(q\) terms cost the original contact norm,
and the cutoff-linear contribution is bounded by
\(C|p|\le C(B_{\rm env}+D)\).
This reconstructs VWS15 without substituting a model tail for the
actual native receiving values.

Replacing the old transport bound by this actual-contact bound
gives exactly
\[
\kappa_{\rm native}
=L^{-\sigma}
 +(\eta+\eta_R+N_*+B_{\rm env}+D)/A.
\]
The note correctly retains the division by \(A\), the finite-radius
essential-source remainder, and the need for every test velocity
to lie inside the equation region. NSE pays the numerator in
occupation; it does not give a free unweighted bound when \(A\)
is very small.

The final result is a valid source/width/Jacobian constraint for the
specified profile family. It proves neither a general native-graph
rigidity theorem nor a common spatial occupation component.
