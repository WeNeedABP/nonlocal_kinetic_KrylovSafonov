# Critical-slope source crossings retain the incoming velocity trace

Date: 2026-11-02. Author: /root/rank_source.
Status: new proper-class, sigma<1 auxiliary candidate; audit requested.
The normalization is the actual rank displacement, not the elapsed age.

## CSP1. Scope and statement

Use PPA's actual scalar bounded-jump martingale law, finite first
position moment and E sup|V|^6<infinity, with the whole ordinary graph.
Assume 0<sigma<1 and a proper CIE/PRC coefficient class admitting a
negative exponent a_0 with

    0<a_0<1-sigma,       a_0/(1+sigma)<beta,         (CSP1)

together with CIE's other profile restrictions. The extra upper bound
in CSP1 is used in the finite-variation commutator below. It is not an
arbitrary-row or sigma>=1 theorem.

Use a genuine bounded-rate annular velocity-source category with
bounded marks, bounded away from zero. Retain buffered source births
tau with |X_tau|<=B_X, |V_(tau-)|<=B_0, and ordinary q(tau,R_tau)=0.
Write u_0=V_(tau-)=u(tau,R_tau), w=Delta V_tau!=0, v_+=u_0+w, and
Delta R_h=R_(tau+h)-R_tau. No spatial-density assumption is imposed
on this critical source part.

At source-almost every such birth, through ALL small ages,

    |Delta R_h|/h ->infinity,
    sign(Delta R_h)=sign(w) eventually.              (CSP2)

For the positive actual partner measure Z_(tau,h) in PSP1, every
bounded continuous phi satisfies, in the finite source-Palm measure,

    [integral phi(v') dZ_(tau,h)]/|Delta R_h|
                              ->|w| phi(u_0)         (CSP3)

in probability. In particular

    K_W(tau,h)/|Delta R_h| ->|w|,
    K_W(tau,h)/h ->infinity                          (CSP4)

in source-Palm probability. No L1 claim for these quotients is made.
The velocity in the limit is the PRE-source ordinary graph value.
The ordinary receiving graph at the later pressure points is not
identified by this theorem.

## CSP2. A linear finite-variation/count commutator

This step does not need the graph or q=0. Let N_(tau,h) be the actual
pair meeting count and K_N=E'[N_(tau,h)|first path]. Under the retained
bounded incoming-source localization,

    E sum_tau TV(V;[tau,tau+h]) K_N(tau,h) <=C h.    (CSP5)

All constants retain the source intensity and interval length.
For sigma<1 the actual velocity has pure-jump finite variation, and

    TV(V;[tau,tau+h])=sum_(tau<s<=tau+h) |Delta V_s|,

with uniformly bounded predictable first-variation rate. By Tonelli,
the left side of CSP5 is the two-copy expectation of this sum times
the pair count. At each future first-particle jump s split that count
into meetings before s and meetings after s. There is no meeting at
s, by the actual compensator and partner spatial nonatomicity.

For the before part, the past count is predictable. Compensating the
first-particle jump pays its absolute mark by the bounded first jump
moment. The result is at most

    C h E sum_tau N_(tau,H) <=C h.                  (CSP6)

The final bound follows from CIE's conditional count estimate at the
true post-source state. Buffered partner PTC pays the initial inverse
phase weight uniformly in the first position, and the bounded first
incoming phase plus the partner's ordinary sub-stable moments pay the
positive phase terms. Thus this expectation is finite uniformly over
the retained sources. Source compensation is applied only to the
actual bounded-rate birth category.

For the after part, first condition at the true post-jump state s.
CIE bounds the remaining expected count by

    C [1+s(D_s,W_(s-)+z)^(-a_0)
                  +|W_(s-)+z|^q+|D_s|^(q/(1+sigma))],

where z is this ONE actual velocity increment, and q is CIE's fixed
positive exponent. Now compensate z with its absolute variation
weight. The only delicate integral is bounded by

    C integral_(|z|<=M) |z|^(-sigma)
                             |W_(s-)+z|^(-a_0) dz <=C. (CSP7)

The bound is uniform in W_(s-). Near coincident singularities it is
exactly the integrability condition sigma+a_0<1; away from them split
at half their separation. The bounded mark support pays the tails.
The remaining positive powers are bounded by
C[1+|W_(s-)|^q+|D_s|^(q/(1+sigma))]. Their expectations during each
active source interval are uniformly finite by the bounded-jump
conditional increment moments, bounded first source phase and the
partner's ordinary position/velocity moments. Integration over an
interval of length h gives another C h bound.

Both compensations keep their chronology: a future count is first
replaced by its conditional CIE potential AFTER the actual jump;
only that predictable-state-and-mark expression is compensated.
No martingale identity is used under a future-conditioned law. Infinite
small-jump sums are exhausted by nonnegative finite annuli and Tonelli.
Combining the two parts proves CSP5.

## CSP3. Critical source geometry in the physical Minty chart

Use the actual continuous path Y_t from PSP7. Ordinary sources lift
to Jdy, so they avoid the Rademacher exceptional sets of z, G and all
the compact entropy potentials from PPA14. They also avoid the base
exceptional sets in MCC6. At such a source, the ordinary inverse matrix
is the inverse of

    [[1+p,-u_0],[u_0,1+q]],

where p is the finite ordinary density of Pi. Here q=0. Thus J>0,
Dz is invertible, alpha=J, beta=u_0 J, and

    DG=J [[1,u_0],[u_0,u_0^2]].                     (CSP8)

MEC identifies this chart with the physical convex Minty inverse;
the ordinary-density identification is MCC6, applied to that same
completed chart. No value of p, q or u on collapsed J=0 pressure is
used.

The physical increment after the genuine source is

    G(Y_(tau+h))-G(Y_tau)=h(1,v_+)+o(h).

Since w!=0, (1,v_+) is outside the rank-one range of CSP8. If
|Delta Y_h|/h had a bounded subsequence, differentiation of G would
put (1,v_+) in that range. Hence |Delta Y_h|/h ->infinity. On the
other hand differentiation of the invertible z, and continuity of Y,
give

    Delta Y_h
      =((1+p)h-u_0 Delta R_h, u_0 h+Delta R_h)
                               +o(h+|Delta R_h|).   (CSP9)

The inverse differential first bounds |Delta Y_h| by
C(h+|Delta R_h|), which justifies the error normalization in CSP9.
It follows that |Delta R_h|/h ->infinity and

    Delta Y_h=(-u_0,1)Delta R_h+o(|Delta R_h|).

Finally the physical resolvent is firmly nonexpansive:

    Delta Y_h dot Delta G_h >= |Delta G_h|^2.

Divide this by h|Delta R_h| and use CSP9. It says
w sign(Delta R_h)+o(1)>=0, which forces the eventual sign in CSP2.
This proves the all-age geometric response without a receiving graph
substitution.

## CSP4. Compact entropy values differentiate along the large rank motion

For eta in C_c^2, PPA14 makes c_eta=C_eta circ z locally Lipschitz.
At the ordinary critical source, PPA17 and alpha=J, beta=u_0 J give

    (c_eta)_b-u_0(c_eta)_a=eta(u_0).                 (CSP10)

Its Frechet expansion and CSP9 therefore imply

    Delta C_eta/Delta R_h ->eta(u_0).                (CSP11)

The exact conditional partner identity PSP12 remains valid here.
Its bounded source integral is O(h), negligible relative to Delta R_h.
Consequently

    [E' sum_(tau<r<=tau+h)
         sign(V_r-V'_r) eta(V'_r)]/Delta R_h
                                      ->eta(u_0)    (CSP12)

source-almost surely, through all small ages, for a common countable
dense family of compact tests. For eta=1 the identity is exact; for
eta(v)=v, the Lipschitz chart identity A=t-a gives the same expansion
with limit u_0. The partner localization needed for its unbounded
linear test is paid by CIE and the ordinary moments, as in PSP5.

## CSP5. The new commutator pays velocity freezing at the critical scale

Set E_h=TV(V;[tau,tau+h]) K_N(tau,h). CSP5 says that E_h/h is tight
in the finite source-Palm measure. CSP2 says |Delta R_h|/h tends to
infinity there. Therefore

    E_h/|Delta R_h| ->0 in source-Palm probability.  (CSP13)

This is a tightness/divergent-denominator argument: first cut E_h/h
at a large fixed level using its uniform first-moment bound, then
use CSP2. It is not an unsupported pathwise product limit.

Apply CSP12 to eta=phi and eta(v)=v phi(v), for compact smooth phi,
and combine them with v_+=u_0+w. The resulting frozen expression,
normalized by |Delta R_h|, tends to |w|phi(u_0). Replacing v_+ by
V_r costs at most ||phi||_infinity E_h/|Delta R_h|. This is negligible
by CSP13 and turns the signed coefficient into |V_r-V'_r|.

The same argument with eta=1 and eta(v)=v proves the total-mass
limit K_W/|Delta R_h| ->|w|. Positivity then removes a compact
velocity cutoff equal to one around the bounded incoming u_0, and
uniform approximation proves CSP3 for every bounded continuous phi.
CSP4 follows from CSP2 and the source mark being bounded away from zero.

## CSP6. Exact remaining obligation

Together with PSP, this identifies an incoming ordinary partner trace
on BOTH source components, with different normalizations: h on q>0,
and |Delta R_h|>>h on q=0. The critical statement has the additional
sigma<1 and CSP1 restrictions.

It does not identify u(r,R_r) at the later meetings. The actual first
particle has post-source velocity u_0+w, while its weighted partners
have limiting velocity u_0. Either endpoint may interact with a later
singular/critical receiving set. The all-row target, the arbitrary
source component problem and the later receiving-pressure trace
therefore remain unresolved.

The concrete next question is whether this normalized two-endpoint
source trace, combined with the tagged Sobolev identities in TSL,
makes a specified off-graph pressure restriction normal. That step
cannot be replaced by the fact that the unrestricted phase current
is normal or that the physical Minty map is injective.

## Supporting arguments

- PPA14, MEC, MCC6, TSL and PSP in this window.
- CIE1--10 and PRC7 in the inherited 2026-11-01 window.
- The estimate CSP5 is new here and retains the additional
  finite-first-variation/inverse-exponent restriction explicitly.
