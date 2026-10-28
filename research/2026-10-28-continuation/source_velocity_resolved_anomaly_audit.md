# Independent audit of the velocity-resolved source anomaly

Date: 2026-10-28. Auditor: `/root/source_geometry/anomaly_audit`.

**Verdict: NO_GAP_FOUND**, for the conditional conclusions VRA2--VRA4 of
`source_velocity_resolved_anomaly.md` under the actual-law assumptions in
VRA1, including the whole-occupation Borel graph hypothesis and finite
integrated third velocity moments. The exact Git blob reviewed is
`1c1074ccb05c9b24736a8fd283602551414c3578`.

This is an independent mathematical reconstruction, not formal proof
certification. QSA and CEV were read as context only. The verdict does not
establish a whole graph from an all-time label, does not establish the
additional anomaly bounds proposed in VRA5, and does not resolve the
unrestricted Holder target.

## 1. Actual-law hypotheses and versions

The phrase "predictable jump density K" is read in its standard actual-law
sense: the full jump measure of V has predictable compensator
`K_t(w) dt dw`, with no omitted jump component. Together with the martingale
assumption and absence of a continuous martingale part, this yields the
compensated jump generator

    L_K eta(v) = integral [eta(v+w)-eta(v)-eta'(v)w] K_t(w) dw.

This compensation is essential when the first absolute jump moment is
infinite. No uncompensated integral of w K is used. The bound on the
second jump moment is uniform:

    integral w^2 K_t(w) dw <= 2 Lambda R^(2-sigma)/(2-sigma).

For the entropies actually used to test velocity, eta'' is smooth and
compactly supported, so eta' is bounded, eta has at most linear growth,
and the compensated integrand is bounded in absolute value by
`(1/2)||eta''||_infinity w^2`. These bounds justify the source and the
martingale expectation in the entropy moment equation. Mass, momentum,
and their spatial fluxes require only the corresponding finite velocity
moments; the assumed integrated third moment suffices for all subsequent
estimates. The graph hypothesis for V_t is also valid for V_(t-), since
cadlag paths have at most countably many jump times and those times have
zero dt measure pathwise.

Conditional averaging of the jump density can be made rigorous by first
weighting its kernel by w^2, which gives a finite kernel on each compact
time interval, and disintegrating over `(t,X_t)`. Dividing by w^2 off zero
gives a jointly Borel k, up to the relevant null sets. Conditional
expectation preserves the stable bounds and evenness. Since
`V_t=b(t,X_t)` holds for the entire occupation, the entropy remainder
depends on the conditioning variables through b; it can therefore be
factored out of this conditional expectation. This verifies the weak
source representation without any Markov or density assertion.

## 2. Jump-segment density and its normalization

For a positive jump a, Taylor's exact remainder is

    eta(b+a)-eta(b)-a eta'(b)
      = integral_0^a (a-s) eta''(b+s) ds.

For a negative jump -a, the corresponding formula has eta''(b-s).
Changing the order of integration therefore gives, for s>0,

    m_z(b+s) = integral_s^R (a-s) k(z,a) da,
    m_z(b-s) = integral_s^R (a-s) k(z,-a) da.

These are exactly VRA2.1. In particular,

    integral m_z(xi) dxi
      = integral_0^R [k(z,a)+k(z,-a)]
                         [integral_0^a (a-s) ds] da
      = (1/2) integral w^2 k(z,w) dw.

This checks the factor one-half in VRA2.2. The upper bound and sigma<2
give finite mass; the lower bound gives strict positivity for
`0<|xi-b|<R`. Any divergence at xi=b is an integrable density singularity,
not an atom. Thus

    L_k eta(b) = integral eta''(xi) m_z(xi) dxi

is exact, and Tonelli gives

    M{(z,xi): xi=b(z)} = 0.

The graph is Borel, so this last assertion is well defined even when b
has no continuity or differentiability.

## 3. Reconstruction of the conservative entropy identity

Fix r and suppress its subscript. Write

    j=p u,       P=p u^2+pi,
    p_t+j_y=0,   j_t+P_y=0.

Subtracting u times the mass equation from the momentum equation yields

    p(u_t+u u_y) = -pi_y.

Consequently

    [p eta(u)]_t + [p u eta(u)]_y = -eta'(u) pi_y,

and hence

    [p eta(u)]_t + [p u eta(u)+eta'(u)pi]_y
       = eta''(u) pi u_y.

The actual eta moment equation is `e_t+q_y=S_eta *_x phi_r`. Subtracting
the displayed observed-mean equation gives

    S_eta *_x phi_r = D_t+F_y+eta''(u)pi u_y.

Thus the sign in VRA3.1 is positive and the coefficient is exactly one
in front of eta''; for eta(v)=v^2 it is exactly two. Quadratic eta is
outside the compact-eta'' test class but the same calculation is valid
for it under the separately assumed third moment. That consistency
check is not needed to obtain the compact velocity tests.

The chain and product rules do not require time smoothing. The spatially
smoothed mass and momentum are locally absolutely continuous in time:
their time derivatives are the spatial derivatives of the first and
second smoothed moments. The bounded logarithmic derivative of phi
controls these spatial derivatives by integrable moment expressions.
Positivity and continuity of p give a positive lower bound on each
compact `(t,y)` set for fixed r, justifying the quotient chain rule there.

## 4. Vanishing errors and the signed distributional limit

On a compact time interval I, let `Y=X+rG`, with the independent
observation noise specified in the note. Approximate the graph variable
`b(t,X)=V` in L3 of `dt dP` by a bounded continuous function g(t,X).
The competitor g(t,Y) is measurable in the observation. Conditional
Jensen and the triangle inequality give

    integral_I E|V-E[V|t,Y]|^3 dt
      <= C integral_I E|V-g(t,Y)|^3 dt.

For a fixed approximant g, `g(t,X+rG)->g(t,X)` almost surely; bounded
convergence applies. Taking the approximation error to zero proves
VRA3.2. No spatial density of the law is used. The same reasoning, or
Holder on the finite time interval, gives the second-error convergence.

Let `Z=V-u(t,Y)` and write

    eta(u+Z)=eta(u)+eta'(u)Z+R_eta(u,Z),
    |R_eta(u,Z)| <= (1/2)||eta''||_infinity |Z|^2.

Since `E[Z|t,Y]=0`, the definitions yield exactly

    D = p E[R_eta(u,Z)|t,Y],
    F = p {u E[R_eta(u,Z)|t,Y]
                         +E[Z R_eta(u,Z)|t,Y]}.

This reconstructs VRA3.3, including the subtraction of eta'(u)pi in F.
If `E_r=integral_I E|Z|^3 dt` and
`C_I=integral_I E|V|^3 dt`, then

    integral_I integral pi dy dt <= |I|^(1/3) E_r^(2/3),
    integral_I integral p |u| E[|Z|^2|t,Y] dy dt
                                  <= C_I^(1/3) E_r^(2/3).

Here Jensen gives `integral p|u|^3 <= integral E|V|^3`.
Therefore D and F tend to zero in L1, globally in y on I. The source
convolution converges distributionally to S_eta. Choosing a twice
integrated eta with eta'' equal to an arbitrary smooth compact velocity
test q proves VRA3.4.

This is convergence against smooth product tests, not an unproved
unconditional weak convergence of finite signed measures with uniformly
bounded total variation. The distinction is correctly maintained in
the note.

For fixed r, direct differentiation gives

    u_y = E[(V-u) (phi_r'/phi_r)(Y-X)|t,Y],
    |u_y| <= (C/r) E[|Z||t,Y].

Conditional Holder gives

    E[|Z|^2|t,Y] E[|Z||t,Y] <= E[|Z|^3|t,Y],

which proves VRA3.5 after multiplication by p and integration. It gives
finite total variation on compact time intervals for each fixed r, but
supplies no uniform control as r tends to zero.

## 5. Reconstruction of the relative-entropy contradiction

Take both cutoffs nonnegative: `psi>=0` and `chi>=0`. This is the
interpretation of "nonnegative psi ... and chi" required by the finite
positive measure definitions. The lower stable bound ensures nonzero
M mass over every positive-mass interior occupation region, so some
such compact cutoffs have `integral psi chi dM>0`.

All of nu_r, A_r and B_r are supported in the fixed compact product
`supp(psi) times supp(chi)`. Moreover

    sup_r nu_r(total) <= ||psi||_infinity ||chi||_infinity |I|,
    A_r=f_r nu_r,       |B_r|<=A_r,
    f_r=(pi_r/p_r)|u_(r,y)|>=0.

For a bounded continuous test h, integration against nu_r is

    integral_I E[psi(t,Y) chi(u_r(t,Y))
                                  h(t,Y,u_r(t,Y))] dt.

The prediction-error convergence allows u_r(t,Y) to be replaced by V;
`Y->X` then permits replacing Y by X. The cutoffs make the relevant
continuous test bounded and uniformly continuous. This proves the
claimed weak convergence to

    nu_* = psi(z)chi(b(z)) mu(dz) delta_b(z)(dxi).

Suppose H_r is bounded along r_n tending to zero. The pointwise entropy
duality inequality with the constant test g=1 yields

    A_r(total) <= H_r+(e-1)nu_r(total).

Thus A_r has bounded total mass on a common compact support, and the
same holds for the total variation of B_r. Subsequence extraction gives
weak finite-measure limits A and B. For every continuous g on this
compact support, passage to the limit in the entropy dual inequality
gives

    integral g dA - integral (exp(g)-1) dnu_*
                                       <= liminf_n H_(r_n).

The supremum of its left side is the generalized relative entropy of
A with respect to nu_*. A nonzero part of A singular to nu_* makes this
supremum infinite: continuous tests can be made large on a compact
subset of that singular part while their neighborhoods have arbitrarily
small nu_* measure. Thus the bounded supremum implies `A<<nu_*`.
This verifies precisely the absolute-continuity consequence required
in the note, including when nu_*=0. Also, passing to limits in

    |integral h dB_r| <= integral |h| dA_r

for continuous h gives `|B|<=A`.

To identify B, use a smooth compact spacetime test h and a smooth compact
velocity test q. VRA3.4, with spacetime test psi h and velocity test chi q,
gives

    integral h(z)q(xi) B(dz,dxi)
      = integral h(z)q(xi) psi(z)chi(xi) M(dz,dxi).

Smooth product tests determine finite measures on the common compact
support. Hence B is exactly the nonzero positive measure `psi chi M`.
It gives zero mass to the Borel graph `Gamma={xi=b(z)}`, while nu_* is
carried by Gamma. Therefore

    B << A << nu_*,       B(Gamma)=0,       B(total)>0

is a contradiction. This does not pass a Borel indicator through weak
convergence; absolute continuity is supplied by the entropy argument.

Every bounded-entropy subsequence is excluded, so H_r tends to positive
infinity, as asserted in VRA4.2. For any fixed p>1 there is a finite C_p
with `ell(a)<=C_p(1+a^p)` for a>=0. The uniform bound on nu_r(total)
then excludes a bounded subsequence of `integral f_r^p dnu_r`, proving
VRA4.3 with the stated full-limit meaning.

## 6. Scope of this verdict

The audit finds no gap in the all-entropy identity, the smooth-product
signed anomaly convergence, or the conditional relative-entropy and Lp
divergence. All of these remain whole-population statements. Applying
them to a selected singular carrier would require an additional
localization theorem, and obtaining a uniform entropy or Lp bound from
the stable kernel assumptions would require an additional estimate.
Neither is established here. The BGD consistency discussion is not used
as a proof premise and was not independently reconstructed in this audit.

The only conventional readings made explicit above are that K is the
full predictable jump compensator density and that both cutoffs in the
positive-measure construction are nonnegative. No additional regularity
of b, phase density, Markov property, sign of the prelimit anomaly, or
uniform prelimit total-variation bound was inserted.
