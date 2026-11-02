# A velocity-separated cumulative entropy is an actual BV coordinate

Date: 2026-11-02. Author: `/root`.
Status: complete auxiliary proof; independent audit requested.
This is an all-row local UNWEIGHTED identity for partners separated in
velocity from the first particle. It does not assert BV of the full
rank or finite total crossing count.

## SEB1. The stopped partial-rank coordinate

Use AES's actual scalar bounded-jump law, H6 moment, bounded bracket,
finite first position moment and every-time nonatomic marginals on a
buffered interval. No whole graph is needed until SEB4. Let eta be a
nonnegative compact C2 velocity function, fix c and delta>0, and assume

                   supp eta is contained in [c,infinity).

Let tau be a first-path stopping time, and stop at a later stopping
time rho before the first velocity leaves (-infinity,c-delta]. One
may include the exit time itself: it has no conditional meeting atom,
and the cumulative primitive below is continuous. On [tau,rho] set

 A_eta^tau(t)=U_eta(t,X_t)-U_eta(tau,X_tau)
                                  -integral_tau^t G_eta(r,X_r)dr,

 U_eta(t,x)=E[eta(V_t)1_(X_t<=x)],
 G_eta(t,x)=E[(L_t eta)(V_t)1_(X_t<=x)].             (SEB1)

Then A_eta^tau is continuous, NONINCREASING, and of bounded variation.
With an independent actual partner, simultaneously at all t in the
stopped interval,

 -A_eta^tau(t)
   =E'[sum_(tau<r<=t, transverse meetings) eta(V'_r)
                                               | whole first path]. (SEB2)

There is NO speed weight on the right side. The separated velocity
support is what permits this conclusion without CIE.

The symmetric assertion holds if supp eta is contained below c and
the first velocity remains above c+delta: A_eta^tau is nondecreasing,
and its positive value equals the same unweighted partner sum.

## SEB2. Proof without a BV assumption on full rank

Use AES's smoothing of the PARTNER position only. Its exact identity is

 dP_eta,e(r)=E'[(V_r-V'_r)eta(V'_r)g_e(X_r-X'_r)]dr. (SEB3)

On the stopped interval every nonzero eta term has V_r-V'_r<=-delta.
Thus P_eta,e is nonincreasing there. AES's cumulative-source modulus
gives deterministic uniform convergence of the primitives P_eta,e to
P_eta, along every first path on the buffered interval. The limit is
therefore nonincreasing and continuous. This proves its BV property
before any stochastic or crossing limit is used.

Moreover, on this interval,

 0<=-(V-V')eta(V')g_e(D)
              <=delta^(-1)(V-V')^2 eta(V')g_e(D).  (SEB4)

The right side is the already paid positive weighted tube. At each
transverse meeting its limiting contribution is |W|eta(V'), whereas
the left side contributes eta(V'). The coefficient 1/|W| is bounded
by 1/delta wherever eta is nonzero. Hence WCP's same transverse
change of variables and small-speed removal identify the limit of
the left tube with the right side of SEB2. Equivalently use the
bounded continuous joint-velocity multiplier eta(v')/(v'-v) on the
separated region, extended boundedly outside it. No limit samples
1/|W| near zero.

The inherited H6 tube bound gives Lp convergence for p<6; the
conditional partner expectation contracts these norms. One first
identifies deterministic-time cumulative versions, or uses weak
convergence of the stopped nonnegative measures. The total conditional
weighted clock has no time atoms by AES, so the stopped boundary
adds no atom. The uniform primitive limit and a dense set of endpoints
then prove SEB2 simultaneously at all times. In particular this works
for a genuine random source tau and its random first exit rho under
the ORIGINAL continuation, without a future-conditioned compensator.

Pathwise total variation is exactly the unweighted partial count in
SEB2 and is at most delta^(-1) times its weighted partner clock. On
the whole buffered strip this supplies finite p moments for p<6.

## SEB3. The uncompensated coordinate also has a finite variation trace

The actual physical cumulative entropy along the stopped path is

             Y_eta(t)=U_eta(t,X_t).

Its source term G_eta is bounded by the compact-eta generator bound.
Consequently it is continuous BV, with the exact signed measure

 dY_eta=G_eta(t,X_t)dt-dN_eta                       (SEB5)

in the lower-first-velocity case. Here N_eta is the positive measure
in SEB2. Its total variation is bounded by

 C_eta(rho-tau)+delta^(-1) Z_eta((tau,rho]).         (SEB6)

This is a legal actual path coordinate for a source-cohort current:
the curve t -> (t,Y_eta(t)) is continuous BV. It can be weighted by
an actual finite-variation first-birth flag and stopped before loss
of the displayed velocity separation. Boundary terms then follow
from the ordinary BV product rule. This assertion concerns the
partial-entropy coordinate itself; it is not a lift through the full
inverse Minty or full-rank map.

## SEB4. An all-age almost-sure partial source trace

Now impose USP's whole ordinary graph and its actual source geometry.
Take a genuine downward annular source with prevelocity u_0 and
postvelocity v_+=u_0+w, w<0. Retain births satisfying

  v_+<=c-2delta,       supp eta contained in [c,infinity).

Right continuity gives a positive random interval after each retained
source throughout which V<=c-delta. For source-almost every birth,
SIE/USP's purely geometric cumulative-entropy expansion gives

 A_eta^tau(tau+h)/d_h -> eta(u_0),
 d_h=R_(tau+h)-R_tau<0,

through ALL sufficiently small ages h. The bounded cumulative source
has been subtracted; its positive-q derivative or its negligible
critical-scale size is exactly the one checked in USP3.

Combining with SEB2 yields the stronger pathwise conclusion

 E'[sum_(tau<r<=tau+h) eta(V'_r)]/|d_h|
                                  -> eta(u_0)       (SEB7)

source-almost surely through all small ages. If q_0>0, its h-normalized
limit is |w| eta(u_0)/q_0. If q_0=0 and eta(u_0)>0, the same partial
unweighted count divided by h tends to infinity source-almost surely.
These assertions do not require CIE, and the velocity is still the
PRE-source value.

The corresponding upward-source statement has the opposite velocity
separation and the same positive normalization. For a compact eta on
the other side of the post-source velocity, the geometric source
trace is zero; its opposite-orientation partial count divided by
|d_h| tends to zero in the same all-age almost-sure sense.

A countable collection of smooth cutoffs on rational separated
intervals is enough to state these conclusions on one source-full
set. Signed compact tests supported on a separated side follow by
linear combinations of nonnegative cutoffs. Accordingly the partner
velocity measure AWAY FROM the post-source velocity has the expected
vague incoming trace. No assertion about a shrinking neighborhood
of the post-source velocity is made.

On USP6's positive-q finite-density cohorts, the partial count is
bounded by delta^(-1) times the weighted clock. USP11 therefore gives
all finite higher moments after division by h and upgrades SEB7 to
every finite source-Palm Lr on these explicit cohorts. The all-age
almost-sure limit itself does not require that density localization.

## SEB5. What the coordinate does not remove

Under a whole graph, at each ordinary graph time the mass derivative
of C_eta(t,m) is eta(u(t,m)). Thus the receiving low-velocity population
lies where that derivative is zero. Since C_eta is absolutely
continuous in m, its image of that mass set has one-dimensional
Lebesgue measure zero. This follows from the one-dimensional area
formula, or directly from the absolute continuity of a monotone
cumulative function. The statement holds at the ordinary times and
with the actual deterministic conditional law.

This useful singular-image statement is NOT by itself a contradiction.
The BV part dN_eta can move a continuous path on a set of physical
times of Lebesgue measure zero. A normal current can also carry a
nonzero source through a singular mass component; ordinary divergence
locality on a zero-field set is unavailable, as CCV already shows.

The new paid input is therefore a velocity-separated actual BV
coordinate, with its exact source, count orientation and pathwise
initial trace. To close the source argument one still needs a legal
current/entropy estimate in this coordinate or a comparison retaining
its singular BV part. It does not identify the later ordinary graph
velocity along the full pressure measure, remove small-gap chatter,
or prove the original Holder estimate.

Frozen supporting versions: AES bd8d836d137b6a4711e26ef4ac6fa45b6b5ee3b8;
USP 42a8c441e5b8e73feb33b6a87755a346c0851abc;
WCP 5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca;
SIE 62bed3f9016c99bb7e6039e192c28b6a04026380.
