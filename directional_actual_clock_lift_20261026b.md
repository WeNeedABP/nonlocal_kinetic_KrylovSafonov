# An exact directional clock lift of an existing kinetic jump law

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: complete auxiliary proof; author checked, separate review requested.
This extends GCL to every velocity dimension. Each inserted interval has
rank-one diffusion. No uniformly elliptic operational matrix, new rough
SDE existence theorem, or target Holder estimate is claimed.

Sources read completely: `actual_graph_completed_clock_lift_20261026.md`
(GCL), `tail_transport_all_dimensions_20261025b.md` (TAD), and
`global_solution_color_clock_20261026.md` (GSC). The actual input is an
already constructed original SCI approximating law with its fixed cutoff.

## DAC1. Input and exact polar normalization

Fix d>=1, sigma in (0,2), alpha=sigma/2. Start with an EXISTING adapted
kinetic jump process (X_r,V_r), X_r=X_0-int_0^r V_u du, whose velocity
jump measure has predictable compensator

    dr K_r(w)dw,
    K_r(w)=K_r(-w),
    lambda |w|^(-d-sigma)<=K_r(w)<=Lambda |w|^(-d-sigma). (DAC1.1)

K_r may depend predictably on the actual prestate. Assume V-V_0 consists
of its symmetrically compensated jumps, with no additional continuous
martingale or velocity drift. The SCI stable-baseline plus finite-residual
construction has these properties at every fixed cutoff. No limit in that
cutoff is taken here.

Let m(dtheta)=dtheta/2, with ordinary surface measure on S^(d-1) and
counting measure on S^0. Put k_(r,theta)(y)=|y|^(d-1)K_r(y theta).
Increment evenness gives k_(r,-theta)=k_(r,theta), both even in y, and

    int F(w)K_r(w)dw
      =int_S m(dtheta)int_R F(y theta)k_(r,theta)(y)dy.   (DAC1.2)

This 1/2 removes the two orientations of each nonzero vector; in d=1
the two sphere atoms restore exactly the scalar normalization.

Define the odd increasing tail map by

    int_(T_(r,theta)(z))^infinity k_(r,theta)(y)dy
                                            =z^(-sigma)/sigma, z>0.

TAD1 proves its joint measurability, its exact pushforward of
j(z)dz=|z|^(-1-sigma)dz to k_(r,theta)(y)dy, and

    l<=T_(r,theta)'<=L almost everywhere,
    l=lambda^((1+sigma)/sigma)/Lambda,
    L=Lambda^((1+sigma)/sigma)/lambda.                    (DAC1.3)

In particular T_(r,-theta)=T_(r,theta). No angular or prestate derivative
is taken. Use precisely

    nu(dq)=c_sigma q^(-1-alpha)dq,
    c_sigma=sqrt(pi)/(2^(sigma/2)Gamma((1+sigma)/2)),
    int_0^infinity phi_q(z)nu(dq)=j(z),                   (DAC1.4)

where phi_q is the centered Gaussian density of variance q.

## DAC2. Mark actual jumps with a state-independent directional clock

At an actual nonzero vector jump w, attach an independent fair sign eps
and set theta=eps w/|w|, y=eps |w|, so w=y theta. The compensator of
these marks is exactly dr m(dtheta)k_(r,theta)(y)dy. To verify this for
a nonnegative test, average its two values at (w/|w|,|w|) and
(-w/|w|,-|w|), then apply positive-radius polar coordinates to each
term. Increment evenness identifies the negative-radius term.

Set z=T_(r,theta)^(-1)(y), attach q independently with conditional law

    Q_z(dq)=phi_q(z)nu(dq)/j(z),                          (DAC2.1)

and put G=z/sqrt(q). Equation (DAC1.4) makes this a probability kernel.
Countable jump enumeration by bounded physical intervals and size annuli
and independent auxiliary uniforms give measurable marks, revealed at
their own jumps. Predictable changes of variables give the deterministic
compensator

    dr m(dtheta)nu(dq)phi_1(G)dG.                        (DAC2.2)

The transformed measure P is a PRM in the enlarged causal physical
filtration, not merely a point measure of the right first intensity.
Indeed, for deterministic nonnegative F of finite-intensity support,

    exp[-int_(s,t] F dP
       +int_s^t int(1-exp(-F))m(dtheta)nu(dq)phi_1(G)dG dr]

is a local martingale by its jump compensator and is bounded above on a
fixed such window. Its conditional expectation is one. This is the
Poisson Laplace functional of increments independent of physical history
at s. Finite step tests and exhaustion establish the assertion, including
independence of the initial sigma-field. Bounded stopping and localization
give its stopping-time version.

The directional clock is the (r,theta,q) projection of P. Its total q
mass S_T is finite almost surely on bounded physical horizons because
int(1 wedge q)nu(dq)<infinity. Given this entire clock, G marks are
standard Gaussian innovations, independent of actual pre-event physical
information: past clock marks belong to that information; current G has
the product mark law; future clock increments are independent of history
through the current event. Verify on finite clock cylinders and extend
by monotone class. Original silent-proposal information revealed in the
physical past is allowed in this statement.

## DAC3. Identify the original velocity and insert Brownian paths

The original jump is exactly

    Delta V_r=theta_r T_(r,theta_r)(sqrt(q_r)G_r).         (DAC3.1)

At fixed theta,q it has conditional mean zero and second moment at most
L^2 q. Omitting q<a thus has physical-time quadratic variation at most

    L^2 T m(S)int_0^a q nu(dq)<=C L^2 T a^(1-alpha).     (DAC3.2)

Both symmetric physical-size and q truncations have zero compensating
drift, so their difference is this vanishing L2 martingale. Localize the
finitely many large-q events if unconditional moments are infinite. This
identifies the limit with the EXISTING process; no prestate is recomputed
on a modified trajectory. Given the clock, vector martingale orthogonality
and Doob also give

    E[sup_(r<=T)|sum_(u<=r,q_u<a)Delta V_u|^2 | clock]
                              <=4L^2 sum_(u<=T,q_u<a)q_u. (DAC3.3)

The sums are conditional L2 limits, and the right side tends to zero for
almost every clock. This conditional martingale statement is not a claim
about first-order physical-time compensation after fixing the clock.

Attach independent standard Brownian bridges beta to all atoms and set

    B_s=(s/q)sqrt(q)G+sqrt(q)beta_(s/q), 0<=s<=q,
    M_s=P_(q-s)T_(r,theta)(B_s).

Conditionally on the clock and physical prehistory B is standard Brownian.
Oddness gives M_0=0, the endpoint is the scalar increment in (DAC3.1), and

    dM_s=A_s dB_s,
    A_s=P_(q-s)T_(r,theta)'(B_s), l<=A_s<=L.             (DAC3.4)

The vector segment is theta M_s. Its direction and its tail map remain
frozen at the original actual prestate throughout the interval.

## DAC4. Graph completion, filtration, and precise diffusion rank

Let C_t=t+S_t and insert [C_(r-),C_r] at every jump. Given the directional
clock, construct an operational filtration revealing physical history
strictly before r, all completed bridge paths, and current B only through
its current age. Withhold the physical endpoint and the original event's
channel/proposal information until C_r. Off inserted intervals reveal
the corresponding physical past. This is an increasing filtration, and
DAC2's innovation property keeps each B Brownian. Revealing event
information at its interval's end cannot predict future Gaussian marks.

For a>0 add V_0 to the finitely many continuous segments with q>=a, keeping
each segment zero before its interval and equal to its terminal jump
afterward. Always use its EXISTING actual prestate. For b<a, conditional
vector Doob gives

    E[sup_(u<=C_T)|Vhat^a_u-Vhat^b_u|^2 | clock]
                           <=4L^2 sum_(r<=T,b<=q_r<a)q_r. (DAC4.1)

After subtracting V_0 these converge uniformly in conditional L2 and along
a subsequence almost surely uniformly to a continuous square-integrable
martingale. Adding V_0 defines Vhat without any moment assumption on V_0.
DAC3 identifies its endpoints:

    Vhat_(C_t)=V_t,
    Vhat_u=V_(r-)+theta_r M_(u-C_(r-)) on [C_(r-),C_r].  (DAC4.2)

There is no chronological enumeration requiring a first small jump.
Let t(u) be the continuous graph inverse, b(u)=t'(u), a(u)=1-b(u), and
theta(u)=theta_r on each inserted interval. Then b=1 off the intervals,
b=0 inside, almost everywhere, and

    d[Vhat]_u=a(u) A_u^2 theta(u)theta(u)^T du,
    Xhat_u=X_(t(u)), dXhat_u=-b(u)Vhat_u du.              (DAC4.3)

Varying directions over intervals does NOT make this pointwise matrix
full rank. Conditionally on the clock, let mu_u be the phase law and
kappa(u,x,v)=E[A_u^2/2 | clock,Xhat_u=x,Vhat_u=v]. It lies between
l^2/2 and L^2/2 almost everywhere. Conditional Ito yields weakly

    partial_u mu=b(u) div_x(v mu)
              +a(u) partial_(theta(u),theta(u))(kappa mu), (DAC4.4)

the last derivative acting in velocity only. Theta is fixed by the clock.
There is no angular derivative, rough-coefficient derivative, or claim
of ordinary local kinetic ellipticity in this equation.

## DAC5. Actual color energy and the conditioning restriction

At a frozen actual prestate put f_-=f(t,x,v),
F=f(t,x,v+theta T_(theta)(B_q)), and

    zeta_s=E[F | prestate,theta,q,B_s],
    J_(theta,q)=E[F | prestate,theta,q]-f_-.

If dzeta_s=beta_s dB_s, Brownian isometry with its seam separated gives

    J_(theta,q)^2+E int_0^q beta_s^2ds=E|F-f_-|^2.

Exact polar and Gaussian disintegration then give

    int_S m(dtheta)int nu(dq) E|F-f_-|^2
                 =int_Rd |f(t,x,v+w)-f_-|^2 K(w)dw.    (DAC5.1)

Thus seam plus Brownian energy is exactly the ORIGINAL Gamma_K(f).
For bounded classical f with symmetric integrability, integrating J
rather than J^2 gives L_K f.

Original physical-time compensation of the seams uses the CAUSAL clock
filtration, revealing atoms only on arrival. Conditioning on the entire
directional clock is legitimate for DAC3--4 and nonnegative quadratic
accounting, but does not preserve first-order physical-time Poisson
compensation. A future-clock test requires separate Palm justification.

The result supplies exact directional-clock laws at every existing SCI
cutoff. It does not construct shared-clock iid copies of independently
given original paths, prove a limiting rough martingale problem, control
spatial occupation, or resolve the target estimate.
