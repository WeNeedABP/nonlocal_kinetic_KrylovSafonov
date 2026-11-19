# Audit of the projected two-clock rectangle and its retained covariance debt

Date: 2026-11-19 UTC. Auditor: /root.

Candidate read completely:
../notes/challenge_projected_two_clock_entropy_rectangle.md,
blob 2e9a6c758a531cf68273799bb1c338f41026ac1b.

Verdict: **NO_GAP_FOUND in the stated identities and conditional spatial
entropy implication.** The current/covariance estimate needed on the
right side is explicitly unproved. This is not an unrestricted
occupation-density theorem.

## Characteristic and physical face

For D=partial_u-b partial_r, the terminal physical time t(u)+r
is constant. Differentiation of the integral formula P7 gives
D Hc=-c a r^2; its terminal moving-boundary contribution is zero
because the squared lever arm vanishes. The current atom must be
represented by its unspent length, as it is in P6. This also verifies
continuity across its graph-completed endpoints.

Testing the actual weak equation by phi(X+rV) gives P3. Combining
with the characteristic heat derivative gives the EXACT coefficient
B-cI in P9. Taking c<=ell/2 leaves positive ellipticity. Integrating
D over the rectangle gives the fine physical face with b du=dt
and the sign displayed in P10. Neither an operational-time occupation
nor a new phase density is substituted there.

For eta(p)=(1+p)log(1+p)-p, its second derivative is 1/(1+p).
The coefficient cross term is controlled by Young and
p^2/(1+p)<=p, giving P4. A uniform bound on the ACTUAL right-hand
rectangle, together with the retained initial and coarse faces,
therefore gives uniform integrability of the spatial observations.
Their narrow limit is the original spatial occupation: rV->0
pointwise and Hc->0 on each finite clock path. No velocity moment
is needed for that narrow limit. The stated conditional conclusion
is spatial only.

## Changing projection and exact scale cost

At fixed u the coefficient label and prior are fixed. Differentiating
both their projected means and the common Gaussian variance gives
P12. Differentiating int |n|^2/p gives the current
2 int p Cov(A,V|Y):grad B, while the heat part is
-2(Hc)_r int p|grad B|^2. This reconstructs P13, including the
signed covariance term. Replacing it by the passive-heat formula
would be incorrect.

Young gives P14 with precisely the displayed weight
W=r^2/(Hc)_r. Ordinary integration by parts gives both boundary
terms and int W_r Vcal in P15. Since
(Hc)_r<=r(Hc)_(rr), one has W_r<=W/r, not a fixed sign.

Finally, writing (Hc)_r=2cr(rho+Rtilde_r), the current-atom Palm
integral of W is proportional to
r int rho^(-alpha)/(rho+Rtilde_r) drho =C r Rtilde_r^(-alpha).
Stable scaling makes its expectation of order one. The analogous
integral for r^2/(Hc)_r^2 is proportional to
Rtilde_r^(-1-alpha), with expectation of order
r^(-1-1/alpha). These verify the two distinct debts in P6 and
exclude dropping the fine face solely because W tends pointwise
to zero inside each fixed noise interval.

The note retains its smooth/current-integrable initial scope for
P12--P15 and does not assert a source-compatible extension without
proof. Its matrix-amplitude identity P17 follows from the same
passive heat calculation and keeps the literal Gramian leverage.
The missing nonlinear covariance payment is a real remaining
obligation; the candidate does not claim otherwise.
