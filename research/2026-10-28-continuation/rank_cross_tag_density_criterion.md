# A cross-tag CDF criterion using mass densities alone

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: complete auxiliary candidate, awaiting a separate audit. The unrestricted
target remains unresolved; no density hypothesis below is inferred from it.

This sharpens CBL/CDI in
`../2026-10-28-window/label_rigidity_cdf_binary_label_exclusion.md` and
`../2026-10-28-window/label_rigidity_cdf_dual_integrability.md`.
The new mechanism uses the CDF of the OTHER tag and localizes reference paths
before differentiating. It does not require the full current density to belong
to any space dual to the full mass density.

## RCD1. Statement

Let J0=(a,b) be a bounded open interval. Let X be a real continuous adapted
process, V a cadlag square-integrable martingale, and X'=V. Let I in {0,1}
be measurable at the initial time, with both probabilities positive. Assume

    I=chi(t,X_t),  dt tensor P-a.e. on J0,

for one Borel binary chi. Write the unnormalized tagged spatial occupations

    P(I=i, X_t in dx) dt = rho_i(t,x) dt dx.

Suppose that, locally on J0 times R, the two mass densities obey dual bounds

    rho_0 in L^q_loc,   rho_1 in L^p_loc,
    1<=p,q<=infinity,   1/p+1/q=1.                  (RCD1.1)

It suffices to choose dual exponents separately on compact buffers.
Suppose the tag-1 spatial law has full support in R at almost every time.
Then V is constant on J0 almost surely conditional on I=0. If both tags have
full spatial support, the argument with the tags interchanged gives constancy
on both tags.

Consequently an actual bounded-jump stable-comparable kinetic martingale
with positive tag masses and full tagged support cannot have an immutable
spatial tag and satisfy (RCD1.1). In particular it is enough that the WHOLE
spatial occupation have a density rho in L2_loc. No current-density premise
and no moments beyond the stated martingale integrability are needed for
this implication. Another sufficient case is one tag density locally bounded
and the other merely locally integrable.

## RCD2. Fixed path localization of the reference CDF

Fix a compact time interval J inside J0. For each positive integer B define

    W_B = 1_{I=1} 1_{sup_(t in J)|V_t|<=B}.

This is a single random variable, fixed as t varies in J. It need NOT be
adapted or initially measurable. We use it only to form a reference position
measure, never to claim that V remains a martingale under the weighted law.
Let

    mu_B(t,dx)=E[W_B delta_(X_t)(dx)],
    eta_B(t,dx)=E[W_B V_t delta_(X_t)(dx)].

These measures have densities r_B,j_B on J times R, with

    0<=r_B<=rho_1,    |j_B|<=B r_B.                  (RCD2.1)

The weighted pathwise chain rule gives

    partial_t mu_B + partial_x eta_B = 0

in the interior of J. This uses no stochastic conditional-expectation identity:
multiply the ordinary absolutely continuous path identity for X by W_B, then
take expectations. Its cumulative distribution is

    H_B(t,x)=E[W_B 1_{X_t<=x}].

Choose a nonnegative smooth compactly supported even probability density phi,
write phi_r(x)=r^(-1)phi(x/r), and let h_r be the convolution of 1_[0,infinity)
with phi_r. Define

    H_(B,r)(t,x)=E[W_B h_r(x-X_t)].

This function is smooth in x and Lipschitz in t, since the weighted reference
velocities are bounded by B. For almost every t,

    partial_x H_(B,r)=r_B *_x phi_r,
    partial_t H_(B,r)=-j_B *_x phi_r.                (RCD2.2)

The reference copy is independent of the actual path at which the function
will be evaluated; equivalently, H_(B,r) is simply a deterministic function.
The ordinary chain rule therefore yields along the actual path

    d/dt H_(B,r)(t,X_t)
        =-(j_B *_x phi_r)(t,X_t)
          +V_t(r_B *_x phi_r)(t,X_t).               (RCD2.3)

One direct justification avoiding any exceptional-time chain-rule issue is
to write H_(B,r)(t,X_t)=E'[W'_B h_r(X_t-X'_t)] and differentiate the bounded
smooth function of the two absolutely continuous position paths. Fubini is
valid after localizing the actual path velocity as in the next section.

## RCD3. Segregation pays the cross-CDF variation

The immutable-label condition implies that rho_0 and rho_1 have disjoint
supports up to dt dx-null sets. More precisely, for a Borel chi version,

    rho_i=1_{chi=i}(rho_0+rho_1),   dt dx-a.e.

Together with (RCD2.1), this gives

    rho_0 r_B=0,     rho_0 j_B=0,  dt dx-a.e.         (RCD3.1)

For positive integers C,k put

    A_(C,k)={I=0, sup_J |V|<=C, sup_J |X|<=k}.

By (RCD2.3),

    E[1_A TV_J H_(B,r)(t,X_t)]
       <= integral_(J times [-k,k]) rho_0
            [ |j_B *_x phi_r-j_B|
              +C |r_B *_x phi_r-r_B| ] dt dx
       ->0.                                         (RCD3.2)

For finite p,q this is local Holder duality and strong spatial-mollification
convergence of r_B,j_B in Lp. Spatial convolution only requires a slightly
larger compact spatial buffer. At p=infinity,q=1, boundedness of the two
reference densities and their a.e. convergence give dominated convergence
with weight rho_0. At p=1,q=infinity, boundedness of rho_0 and strong L1
convergence give the limit. Thus both endpoints are included.

For almost every t, mu_B(t) is nonatomic, because its occupation density is
r_B. Hence H_(B,r)(t,x) tends to H_B(t,x) at EVERY x for such t. Boundedness
by one gives

    H_(B,r)(t,X_t) -> H_B(t,X_t) in L1(dt tensor P on J).

For any absolutely continuous function g on J,

    integral_J integral_J |g(t)-g(s)|dt ds <= |J|^2 TV_J(g).

Apply this inequality on A_(C,k), pass to the limit using the L1 convergence
and (RCD3.2), and exhaust C,k. We obtain, conditional on I=0, that

    H_B(t,X_t)=M_B,  for dt-a.e. t in J, almost surely, (RCD3.3)

for one random constant M_B. The constants may be selected using the time
average. They then increase with B because W_B increases with B.

Cadlag paths are bounded on J, so W_B increases to 1_{I=1}. Monotone
convergence and the countable intersection of the good path/time sets give

    H_1(t,X_t)=M,  dt-a.e. t in J, conditional on I=0, (RCD3.4)

where H_1(t,x)=P(I=1,X_t<=x) is the full unnormalized tag-1 CDF and
M=lim_B M_B. No current of the full tag-1 law has been estimated.

## RCD4. An opposite-tag quantile reconstructs the future

At almost every deterministic t in J, the tag-1 law is nonatomic and has
full support. Thus H_1(t,.) is continuous and strictly increasing from 0 to
p_1=P(I=1). For those t it has a deterministic Borel inverse Q_1(t,.) on
(0,p_1). Intersect these times with the full-measure set where (RCD3.4)
holds almost surely conditional on I=0.

Choose one such t0. On I=0,

    M=H_1(t0,X_t0)

is measurable at t0, and for every later good deterministic t,

    X_t=Q_1(t,M) almost surely conditional on I=0.    (RCD4.1)

Select a countable dense set of these times. Continuity makes the whole
future X path measurable at t0, and its right derivatives recover V_s for
each s before the right endpoint of J. Since I=0 is initially measurable,
V remains a martingale under P(.|I=0). Therefore

    V_s=E[V_s | F_t0,I=0]=V_t0

on this interval. Let good t0 approach the left endpoint, and then use a
countable exhaustion by overlapping J. This proves the RCD1 conclusion.

For a bounded-jump stable-comparable velocity martingale, its predictable
quadratic-variation rate is at least

    integral_(|w|<=R) w^2 lambda |w|^(-1-sigma)dw
       =2lambda R^(2-sigma)/(2-sigma)>0.

The martingale isometry conditional on the initial tag contradicts constancy
on any positive interval. That is the final use of the actual stable source.

## RCD5. Relation to the unrestricted problem and next test

The inherited LSP reduction provides the immutable tag, and the inherited
actual-law support construction supplies full tagged support. The remaining
premise is now a mass-density assertion alone: locally L2 for the whole law,
or the more general dual cross-tag condition (RCD1.1). The old requirement
that j belong to L2 is unnecessary for this route.

This does NOT establish that the arbitrary LSP law has any ordinary-coordinate
spatial density. It does not convert endpoint atomlessness, time-erased spatial
domination, Fourier decay, or finite pair crossing mass into such a density.
The next executable question is whether actual stable production supplies a
dual cross-tag density bound after the legitimate fixed finite-channel change
of law. A failure of that bound would not refute the original Holder target.
