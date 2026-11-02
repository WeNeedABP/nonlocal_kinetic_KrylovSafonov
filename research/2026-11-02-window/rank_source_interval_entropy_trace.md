# The mass interval traversed after a source retains the incoming entropy

Date: 2026-11-02. Author: /root/rank_source.
Status: new all-row auxiliary consequence of the actual Minty chart.
This is a mass-interval trace, not an endpoint receiving trace.

## SIE1. Scope and statement

Use the actual scalar bounded-jump whole-graph law in PPA/MEC, with
finite first position moment and E sup |V|^6 finite on a buffered
interval. Spatial marginals are nonatomic. The stable lower floor
and upper row are those of WCP/FTC; every 0<sigma<2 and every allowed
coefficient ratio are permitted. No proper CIE class, finite
unweighted crossing count, or finite first jump variation is used.

Take a genuine bounded-rate annular source category. Its marks are
bounded and bounded away from zero. Exhaust ordinary sources by
compact time and mass strips and bounded incoming velocity and
position. Write at an actual source tau

    m_0=R_tau, u_0=V_(tau-)=u(tau,m_0),
    w=Delta V_tau !=0, m_h=R_(tau+h), d_h=m_h-m_0.

For small h, d_h is nonzero and has the sign of w. Define a probability
measure using the ordinary law at the receiving time t=tau+h:

    N_(tau,h)(B)
       = E[1_(min(m_0,m_h)<R_t<max(m_0,m_h)) 1_(V_t in B)]
                                                    / |d_h|.   (SIE1)

The expectation in SIE1 is the deterministic ordinary-law kernel at
the displayed t and mass endpoints; an independent copy may be used
to realize it. The actual first source and its future rank endpoint
are retained. Nonatomic uniform rank makes SIE1 a probability measure.

At source-almost every birth,

    N_(tau,h) converges weakly to delta_(u_0)
                       through all sufficiently small ages h.  (SIE2)

In particular, for every delta>0,

    N_(tau,h)({v: |v-u_0|>=delta}) ->0.               (SIE3)

If q(tau,m_0)>0, then d_h/h ->w/q. If q(tau,m_0)=0, then
|d_h|/h ->infinity. The latter scale statement needs none of CSP's
additional CIE or sigma<1 hypotheses: those hypotheses enter CSP's
partner-count freezing, not its chart geometry.

For almost every receiving time, the graph identifies the kernel in
SIE1 with the mass average of delta_(u(t,m)). Thus SIE2 says that the
whole intervening mass interval mostly retains the incoming velocity,
while the actual particle has the distinct post-source velocity u_0+w.
The conditional-law formulation SIE1, which is defined at every time,
is intentional. A common all-age pointwise ordinary graph is not
being assumed.

## SIE2. Fixed-mass entropy slices have ordinary time derivatives

For eta in C_c^2(R), let

    C_eta(t,m)=E[eta(V_t) 1_(R_t<=m)],
    G_eta(t,m)=integral_0^m E[L eta(V_t)|R_t=r] dr.

The aggregate entropy-current identity gives

    D_t C_eta=G_eta dt dm - J_eta,
    |J_eta|<=Lip(eta) Pi.                             (SIE4)

Here Pi=-D_t A, with A(t,m)=E[V_t 1_(R_t<=m)]. The actual continuous
representative A is nonincreasing in t at every interior m: first
obtain this for almost every m by slicing, and then use its joint
continuity. For s<t, Pi restricted to (s,t) has mass projection

    [A(s,m)-A(t,m)] dm.                               (SIE5)

Consequently Pi and J_eta disintegrate with respect to dm, and for
almost every fixed m the continuous function C_eta(.,m) is BV in time.
Its classical ordinary derivative exists for almost every t. If p is
the ordinary density of Pi, then the derivative at such points is

    partial_t C_eta(t,m)=G_eta(t,m)-j_eta(t,m),
    |j_eta(t,m)|<=Lip(eta) p(t,m)<infinity.            (SIE6)

All these are deterministic dt dm almost-everywhere statements.
The pre-source rank R_tau is continuous and predictable, and genuine
source compensation has a bounded density with respect to dt dm.
Therefore almost every actual source lies in the simultaneous good
set for a fixed countable dense family of compact smooth eta.
This is a legitimate pre-source use of compensation; no future
source-Palm receiving density is asserted.

At q>0, WCP/FDC or CPP complementarity gives p=0. Hence SIE6 yields

    [C_eta(tau+h,m_0)-C_eta(tau,m_0)]/h
                                          ->G_eta(tau,m_0). (SIE7)

At q=0, SIE6 only asserts that the same quotient has a finite limit.
That is enough below.

## SIE3. The actual source endpoint expansion

PPA14 makes c_eta=C_eta composed with z locally Lipschitz. MEC
identifies its chart with the actual physical convex Minty chart,
and ordinary sources lift to J dy. Such sources therefore avoid the
Rademacher exceptional sets of z, G and the countable c_eta family,
and MCC6 identifies the ordinary inverse matrix there. The actual
chart path

    Y_t=(t-A(t,R_t), X_t+R_t)

is continuous. The post-source physical increment is
h(1,u_0+w)+o(h), by right continuity of V.

On q>0 the physical inverse differential is invertible. PSP3--4's
local inverse calculation, which did not use the count estimates in
PSP2, gives

    d_h/h ->w/q,
    [C_eta(tau+h,m_h)-C_eta(tau,m_0)]/h
                       ->G_eta(tau,m_0)+eta(u_0)w/q. (SIE8)

On q=0, the ordinary physical differential has range span(1,u_0).
The post-source direction lies outside that range. CSP3--4's purely
geometric calculation therefore gives

    |d_h|/h ->infinity, sign(d_h)=sign(w) eventually,
    [C_eta(tau+h,m_h)-C_eta(tau,m_0)]/d_h
                                             ->eta(u_0). (SIE9)

For clarity, the sign uses firm nonexpansiveness of G. Differentiating
the invertible z first gives
Delta Y=(-u_0,1)d_h+o(|d_h|) when |d_h|/h diverges; then
Delta Y dot Delta G >= |Delta G|^2 forces w sign(d_h)>=0 in the limit.
These are all-age expansions of actual continuous paths. Neither
unweighted rank BV nor a receiving graph is used in SIE8--9.

## SIE4. Subtract the fixed-mass slice before taking the quotient

By the definition of C_eta and uniform rank,

    integral eta(v) dN_(tau,h)(v)
       =[C_eta(tau+h,m_h)-C_eta(tau+h,m_0)]/d_h.     (SIE10)

For q>0, subtract SIE7 from SIE8 and divide by d_h/h. For q=0,
the fixed-mass increment in SIE6 is O(h)=o(|d_h|), so subtract it
from SIE9. Both cases give

    integral eta dN_(tau,h) ->eta(u_0).              (SIE11)

Choose the countable family to include compact cutoffs equal to one
on every fixed bounded velocity interval. Since u_0 is finite, one
such cutoff equals one near u_0, and SIE11 makes its complement's
mass tend to zero. Thus there is no escaping velocity mass. A dense
family of compact smooth tests and this tightness prove weak
convergence SIE2. The closed-set bound for {|v-u_0|>=delta} proves
SIE3, with no second-moment convergence being claimed.

To translate this into the receiving graph for a fixed deterministic
age h, let N be the deterministic null set of times where the ordinary
graph fails. The event tau+h in N is a deterministic null set of
source times, so ordinary source compensation removes it. This is
valid separately for every h, and in age-integrated formulations by
Fubini. It does not manufacture one common all-age graph identity.

## SIE5. What this does and does not pay

SIE2 is stronger than a quantile secant response: every compact
velocity entropy averaged over the entire traversed mass interval
has the incoming trace. It holds in all stable orders and arbitrary
row ratios in the explicit bounded-jump finite-moment auxiliary scope.
The actual source endpoint has velocity tending to u_0+w instead.
Consequently any receiving set carrying those new velocities occupies
a vanishing fraction of this intervening interval.

This is not a contradiction. A recently born population has small
total mass and can occupy a correspondingly thin receiving subset.
SIE2 supplies neither bounded compression of the endpoint receiving
map nor a quantitative rate for that vanishing fraction. In particular
it does not pay the base-transport entropy commutator, replace the
receiving pressure trace by an ordinary graph value, or make TNC's
below-graph restriction a normal current.

## Supporting arguments

- PPA14, MEC, MCC6 and the aggregate entropy-current identity.
- PSP3--4 and CSP3--4 for the source chart expansions, with their
  purely geometric scopes separated from their later count estimates.
- WCP/FDC or CPP for the ordinary complementarity p q=0.
