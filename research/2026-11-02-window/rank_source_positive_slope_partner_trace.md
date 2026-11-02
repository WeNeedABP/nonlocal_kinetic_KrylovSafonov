# A weighted partner-velocity trace immediately after a genuine source

Date: 2026-11-02. Author: /root/rank_source.
Status: new proper-class auxiliary candidate; independent audit requested.
The trace is the PRE-SOURCE ordinary velocity. It is not a receiving
ordinary graph trace at the later crossings.

## PSP1. Scope and conclusion

Use the bounded-jump actual scalar law of PPA, with E sup|V|^6 finite,
finite first position moment, a whole ordinary graph, and one fixed
proper CIE/PRC coefficient class. Use FRC's genuine finite annular
source category: its marks have bounded density and compact support
away from zero, and its intensity is bounded. All future continuations
remain those of the actual law.

Let q=Q_m be the ordinary quantile slope and define

    nu_t^(4)(dx)=E[(1+|V_t|^4) delta_(X_t)(dx)].

Localize sources tau on a buffered interval I by

    |V_(tau-)|<=B_0,      q(tau,R_tau)>=c_0>0,
    nu_tau^(4)([X_tau-r,X_tau+r])<=L r for all r>0. (PSP1)

These localizations, with increasing B_0,L and decreasing c_0, exhaust
source-almost every positive-q point, by FRC5 and the maximal-density
argument applied to the finite fourth-moment spatial measure.

Write u_0=u(tau,R_tau)=V_(tau-), w=V_tau-V_(tau-), and v_+=u_0+w.
For the actual independent partner define the positive velocity-label
measure

    Z_(tau,h)(dv')
      =E'[sum_(tau<r<=tau+h, meetings)
             |V_r-V'_r| delta_(V'_r)(dv') | full first path].

Then for every bounded continuous phi and every finite r>=1,

    E sum_(localized sources tau)
      | h^(-1) integral phi(v') dZ_(tau,h)
                    -[w^2/q(tau,R_tau)] phi(u_0) |^r ->0. (PSP2)

The limit is through all sufficiently small deterministic ages. No
receiving-time graph identity has been substituted at a meeting.
The scalar mass assertion is

    h^(-1) Z_(tau,h)(R) -> w^2/q(tau,R_tau).         (PSP3)

Thus the weighted partners met just after a source have a strong
one-sided trace at the source's incoming ordinary velocity.

## PSP2. The two source clocks have linear-age moments

Let K_N(tau,h) be FRC's full conditional UNWEIGHTED crossing count.
The stronger density condition PSP1 implies FRC's second-moment one,
so for every finite integer p,

    E sum_(localized tau) [K_N(tau,h)/h]^p <=C_p.    (PSP4)

The weighted clock K_W=Z_(tau,h)(R) has the same bound:

    E sum_(localized tau) [K_W(tau,h)/h]^p <=C_p.    (PSP5)

Here is the small addition to WSC needed for PSP5. Its conditional
Tanaka estimate gives moments of the pair weighted clock bounded by
C(1+|V_tau-V'_tau|)^p. Repeat WSC4's replicated-partner and future
increment-bin argument. The initial cone then carries weight
1+|v'| per partner. On a dyadic velocity bin 1+|v'| comparable to 2^j,
PSP1 bounds its spatial integral by

    C L h 2^(-3j)(2^j+2^k).

Summing j gives C L h 2^k. The arbitrarily high conditional future
increment tail pays the sum over k, exactly as in WSC/FRC. This proves
PSP5 with a linear h factor per partner. No first-source mark density
is required for this weighted-clock estimate itself; the unweighted
bound PSP4 retains FRC's mark-density and proper-class hypotheses.

The conditional bounded-jump/bracket estimates also give, for every
finite p>=1,

    E sum_(localized tau)
         sup_(0<=s<=h)|V_(tau+s)-v_+|^p ->0.        (PSP6)

It follows from PSP4 and Holder that the product of this supremum
with K_N/h tends to zero in every finite source-Palm Lr space. All
future estimates are under the actual post-source law.

## PSP3. The actual source chart has a first-order expansion

Let U be the physical convex potential and define the actual continuous
chart path

    Y_t=(t+U_t(t,X_t), X_t+U_x(t,X_t))
       =(t-A(t,R_t), X_t+R_t).                      (PSP7)

The finite-moment law and nonatomic spatial marginals make U C1;
deterministic-time L2 continuity of V gives the joint continuity of
its time derivative. Hence Y is continuous even at a velocity source
jump. The physical inverse satisfies G(Y_t)=(t,X_t) at every time.

At positive-q ordinary source points, the spatial source belongs to
the absolutely continuous component and has density rho=1/q. The
convex potential's ordinary Hessian there is

    rho [[u_0^2,-u_0],[-u_0,1]].                    (PSP8)

Convex second differentiability holds at Lebesgue-almost every physical
point. At such a point its gradient is Frechet differentiable as well:
convex coordinate difference quotients, applied to the uniform
second-order remainder on a ball, bound the gradient remainder by
o(radius). The absolutely continuous source part avoids the exceptional
physical set. Equivalently, the physical inverse G is differentiable
at the corresponding source chart point with invertible DG; ordinary
source measure in the chart has density J dy and hence avoids its
Rademacher exceptional set.

Since X_(tau+h)-X_tau=h v_++o(h) by right continuity of the actual
post-source velocity, PSP7--8 give, source-almost surely,

    [Y_(tau+h)-Y_tau]/h
           ->(1-u_0 w/q, v_++w/q),

    [R_(tau+h)-R_tau]/h ->w/q,
    [A(tau+h,R_(tau+h))-A(tau,R_tau)]/h ->u_0 w/q. (PSP9)

These are genuine local inverse expansions. Continuity of Y supplies
the small chart increment needed before using the inverse differential;
invertibility is used only on the retained q>0 source part. No inverse
differential at a collapsed point is invoked.

## PSP4. Compact entropy potentials can also be expanded at the source

PPA14 proves that C_eta circ z is locally Lipschitz for every eta in
C_c^2(R). Its key estimate is the global bound

    |L_eta(v,v';0)|<=||eta||_infinity+B Lip(eta)

when eta is supported in [-B,B]. Thus no high-moment Sobolev embedding
is needed here. Rademacher gives a common full-measure set of chart
differentiability points for a countable dense family of such tests.
Ordinary source compensation and S_#(dt dm)=Jdy show that almost every
retained source belongs to this set.

At q>0, graph complementarity gives sigma=0. MEC/PPA's ordinary
derivatives, combined with PSP9, therefore yield

    [C_eta(tau+h,R_(tau+h))-C_eta(tau,R_tau)]/h
          ->G_eta(tau,R_tau)+eta(u_0) w/q.           (PSP10)

The source integral along the actual rank has the corresponding limit

    h^(-1) integral_tau^(tau+h) G_eta(t,R_t)dt
                                   ->G_eta(tau,R_tau). (PSP11)

Indeed G_eta is uniformly Lipschitz in mass. Continuity of R pays its
mass displacement, and ordinary one-sided time differentiation of
G_eta(t,m) holds for dt dm almost every pre-source point. Predictable
source compensation removes that exceptional set. This is a
pre-source time differentiation, not a receiving Palm domination.

## PSP5. Exact conditional partner Ito identity

For a fixed first path, apply the partner's Ito formula to
eta(V'_t)1_(X'_t<=X_t). PRC/CIE gives finitely many transverse pair
meetings on the buffered interval; velocities do not jump there.
Taking the independent-partner expectation gives the exact identity

    Delta C_eta
      =integral_tau^(tau+h) G_eta(t,R_t)dt
          +E'[sum_(tau<r<=tau+h)
                  sign(V_r-V'_r) eta(V'_r) | first path]. (PSP12)

The indicator is predictable in the partner filtration after the
first path is fixed. Thus its bounded martingale integral has mean
zero under the original independent partner law. The true first
source time and mark are not resampled. The identity for eta(v)=v
is obtained by localization; CIE's exponential count together with
the ordinary velocity moments pays the weighted crossing tail.
Its source is zero, and C_v=A. The eta=1 identity is Delta R.

Combining PSP10--12 gives, for compact smooth eta,

    h^(-1) E' sum sign(V_r-V'_r) eta(V'_r)
                            ->eta(u_0) w/q.         (PSP13)

This convergence is source-almost sure at the differentiability points
and becomes convergence in every finite source-Palm Lr by PSP4.

## PSP6. Positivity converts the signed identity to the weighted trace

For compact smooth phi, apply PSP13 to eta=phi and eta(v)=v phi(v).
The source value v_+ is bounded on the retained source set. Taking
their linear combination gives

    h^(-1) E' sum sign(V_r-V'_r)(v_+-V'_r)phi(V'_r)
                             ->(w^2/q)phi(u_0).     (PSP14)

Replacing v_+ by V_r changes the expression by at most

    ||phi||_infinity
       sup_(0<=s<=h)|V_(tau+s)-v_+| K_N(tau,h)/h.

This tends to zero in every finite Palm Lr by PSP4--6. The replaced
summand is the positive-weight expression |V_r-V'_r|phi(V'_r).
This proves PSP2 for compact smooth phi without dividing by a small
relative crossing speed or assuming that the partner velocity has
an ordinary receiving trace.

For total mass, PSP12 with eta=1 and eta(v)=v gives

    K_W(tau,h)
       =integral_tau^(tau+h) V_t dR_t - Delta A.

Freeze V_t at v_+ with the same PSP4--6 error and use PSP9. This
proves PSP3 in probability, and PSP5 upgrades it to every finite
Palm Lr. Finally choose a compact cutoff equal to one near the bounded
incoming source velocities. The compact-test limit and the total-mass
limit make the remaining positive velocity tail vanish. Uniform
approximation on the cutoff support proves PSP2 for every bounded
continuous phi.

## PSP7. The remaining chronology and critical-set gate

PSP2 identifies the partner label relative to the incoming source
velocity u(tau,R_tau). The first particle retains the distinct
post-source velocity u(tau,R_tau)+w over these short ages. This is
the expected transverse crossing geometry and is not a contradiction.

The proof does NOT replace the partner label by u(r,R_r) at the later
meeting. It also does not force the meeting base to remain in q>0:
FDC puts rank-motion current on the exact critical set q=0, which
may be dense. Its scaled recent-source measures can converge weakly
back to the positive-q birth set. CCV gives a concrete warning that
finite normality and a fixed current cone do not exclude such leakage.

The positive-q birth restriction is material. When q=0 the physical
Minty inverse differential is singular; the first-order source direction
(1,v_+) is transverse to its ordinary rank-one range. The source chart
displacement can then be much larger than h. No linear-age crossing
trace is asserted there. The next actual obligation is a receiving
pressure trace, or a source-sensitive exclusion of this critical-set
transfer, rather than another pre-source Taylor expansion.

## Supporting arguments

- PPA14 and MEC in this window: compact entropy Lipschitz lift and
  identification of the physical Minty chart.
- FRC1--5: proper-class full unweighted source clock and positive-q
  source localization.
- WSC2--4: actual conditional weighted-clock moments and replication.
- PRC7: exact actual pair crossings and conditional rank measure.
- QHI/MAP: finite-moment C1 convex potential and actual rank identities.
- CCV: fixed-cone current/source locality is insufficient.
