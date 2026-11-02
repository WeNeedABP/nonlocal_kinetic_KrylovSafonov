# An actual normal source-cohort current in a separated partial-rank coordinate

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: proved auxiliary construction from SEB, with the remaining
identification to the full threshold current stated explicitly. This
uses arbitrary admissible rows in the scalar bounded-jump auxiliary
scope; it is not a proof of the full Holder target.

## SSC1. Actual cohort and velocity separation

Use AES/SEB's scalar actual law, bounded jumps and bracket, H6 velocity
moment, finite first position moment and every-time nonatomic spatial
marginals on a buffered finite strip. Let eta>=0 be compact C2,
with support below c. Retain a genuine bounded-rate source category
whose ONE actual post-source velocity is above c+2 delta. Exhaust the
sources by a bounded incoming velocity range and compact buffered
source positions, as in USP. For each retained birth tau stop its
original continuation at

    rho_tau=min(tau+H, first exit from V>c+delta, buffer exit).

No fresh continuation is chosen. Multiple retained births on one path
are allowed; all assertions below sum their actual cohorts linearly.
The first-exit time may be included because SEB's conditional meeting
clock has no atom there.

Set the deterministic physical cumulative functions

    U(t,x)=E[eta(V_t)1_(X_t<=x)],
    G(t,x)=E[(L_t eta)(V_t)1_(X_t<=x)],
    Y_t=U(t,X_t).

The compact entropy and bounded bracket give |G|<=C_eta. SEB gives,
on every stopped source interval, the simultaneous exact BV identity

    dY_t=G(t,X_t)dt+dN_tau(t),                       (SSC1)

where N_tau is the nonnegative, continuous, conditional UNWEIGHTED
eta-partner meeting clock. Its total mass is at most delta^(-1) times
the corresponding eta-weighted speed clock. This uses separation,
not a general inverse-speed estimate or BV of the full rank.

For a downward source with eta supported above the post-source band,
the same construction has dY=Gdt-dN. All signs below reverse in the
second coordinate in that case.

## SSC2. A genuine finite normal current and its actual boundary

Define locally finite measures on the (t,y) plane by

    mu=E sum_tau integral_(tau,rho_tau) delta_(t,Y_t) dt,
    f=E sum_tau integral_(tau,rho_tau)
                              G(t,X_t) delta_(t,Y_t) dt,
    n=E sum_tau integral_(tau,rho_tau) delta_(t,Y_t) dN_tau(t).

Here mu,n are nonnegative and |f|<=C_eta mu. Put

    J_cohort=(mu,f+n).                              (SSC2)

The source count has finite expectation. Its retained incoming and
mark bounds, together with WSC's conditional weighted-clock moments,
pay E sum N_tau(rho_tau)<infinity on a compact strip. Thus SSC2 has
finite mass there. These are actual pathwise-cohort measures, not a
Borel restriction assigned to an unrelated aggregate current.

For every compact smooth test phi, the continuous-BV chain rule gives

 integral phi_t dmu+integral phi_y d(f+n)
    =E sum_tau[phi(rho_tau,Y_(rho_tau))-phi(tau,Y_tau)].

Consequently

    div J_cohort=B_birth-B_exit,                    (SSC3)

where the two finite positive boundary measures are exactly the
actual birth and stopping endpoint laws. No count near zero relative
velocity has been introduced; the only counted partners have the
fixed eta separation. Hence J_cohort is a finite normal 1-current.

The affine shear z=y+C_eta t puts its two components in the positive
quadrant:

    (mu, n+(G+C_eta)mu).                            (SSC4)

It has a definite cone and a proved boundary. The construction does
not rely on normality of the full TNC current restricted by a history
flag. The physical source mark, all exits, and every birth remain in
SSC3.

## SSC3. Births have a bounded density in this partial coordinate

Now impose the whole ordinary graph and retain only incoming sources
satisfying

                  eta(u(tau,R_tau))>=eta_*>0.

Write C_eta(t,m)=U(t,Q(t,m)). For almost every ordinary time it is an
absolutely continuous nondecreasing function of m, with derivative
eta(u(t,m)). Pre-source compensation expresses the birth law as

    B_birth=pushforward of b(t,m)dt dm
             under (t,m)->(t,C_eta(t,m)),            (SSC5)

where 0<=b<=Gamma and b is supported where eta(u)>=eta_*. Conditional
history dependence and the true mark selection are already averaged
in this actual predictable b; no independent source law is substituted.

The one-dimensional area formula for a monotone absolutely continuous
map gives, for any nonnegative Borel test psi,

 integral psi(t,C_eta(t,m)) b(t,m)dt dm
   <=Gamma/eta_* integral psi(t,C_eta(t,m))
                              partial_m C_eta(t,m)dt dm
   <=Gamma/eta_* integral psi(t,y)dt dy.

Therefore

              B_birth <=(Gamma/eta_*) Lebesgue_(t,y). (SSC6)

Flat intervals do not contribute on the retained source set. The
monotonicity gives multiplicity at most one away from those flat
values, so no hidden inverse-map multiplicity is used.

This is a bounded-density source statement in the partial coordinate,
obtained from the original pre-source law. It is not a statement that
the later cohort law has a bounded density.

## SSC4. The ordinary-time cohort is singular in the same coordinate

For an ordinary graph time t put

    E_t={m:eta(u(t,m))=0},
    S_t=C_eta(t,E_t).

Absolute continuity and the one-dimensional area formula imply
Lebesgue(S_t)=0. During the stopped upper-velocity cohort the actual
velocity lies outside supp eta. The whole graph therefore gives
Y_t in S_t for dt times original probability almost every point of
that cohort. Summing actual birth histories preserves this statement:
its density with respect to the old law is a nonnegative conditional
history count, finite almost surely and integrable on the strip.

Thus the time component mu, and also f, are singular with respect to
two-dimensional Lebesgue measure. Measurability can be expressed via
the analytic image of the Borel set {(t,m):eta(u)=0}; its time slices
are null, so a measurable null carrier suffices by completion/Fubini.

Equations SSC3 and SSC6 therefore exhibit a real phenomenon requiring
care: a normal current can have an absolutely continuous birth boundary
while its ordinary-time component is singular. The remaining positive
flux n is the actual separated meeting measure. It can transport mass
through the singular BV part of Y, so the displayed facts alone are
not a contradiction or a divergence-locality theorem.

## SSC5. A precise one-dimensional crossing-occupation identity

The BV chain rule gives more than existence of SSC2. For every bounded
continuous test h on the partial-coordinate range, on one upper-source
interval [tau,rho],

 integral_(tau,rho) h(Y_t)dN_tau(t)
     = integral_(Y_tau)^(Y_rho) h(y)dy
                       -integral_tau^rho h(Y_t)G(t,X_t)dt. (SSC7)

The oriented Lebesgue integral on the right is defined by a primitive
of h; it remains correct even if Y is not monotone. Hence as finite
signed measures on the y line,

  || (Y)_#dN_tau - oriented_Lebesgue_[Y_tau,Y_rho] ||_TV
                                      <=C_eta(rho-tau).    (SSC8)

At a CRITICAL upward source q_0=0 with eta(u_0)>0, SEB's all-age
trace implies that Y_(tau+h)-Y_tau is eventually positive and
comparable to eta(u_0)|R_(tau+h)-R_tau|. This displacement is much
larger than h. At q_0>0 the uncompensated derivative instead includes
G(tau,X_tau)+eta(u_0)w/q_0, whose sign is not controlled; no positive
uncompensated interval assertion is made there. After dividing SSC8 by that displacement, the
actual separated count pushed to the receiving partial coordinate is
therefore asymptotic in total variation to the normalized Lebesgue
measure of the traversed partial-coordinate interval.

This last assertion is an age-dependent interval statement. It does
not give joint absolute continuity in (t,y), a density at each receiving
time, or an ordinary receiving velocity trace. The count can still
charge singular physical times. Keeping that distinction is necessary
before comparing it with TEC's full Minty-chart pressure.

## SSC6. The remaining coupling to TEC/TTC

SSC constructs a positive source-cohort normal current, but in the
partial coordinate U_eta(t,X), not in the old full Minty chart. Its
second-component positive measure is exactly the separated actual
partner count. Multiplication by the relative speed recovers the
corresponding actual weighted pressure on this separated band.

To use it as TEC's lower--lower subcurrent one must still identify its
pushforward/lift to the full chart, including the missing tag-base
flux, or derive a receiving estimate directly in this partial
coordinate. A bounded-density birth law and SSC8 do not by themselves
pay that change of coordinates. General first-birth flags retain the
outside-both-endpoints inverse-gap tag term isolated by TTC.

In particular a single one-way separated cohort is insufficient for a
whole-graph contradiction; nonmartingale one-way emission models can
have exactly such singular receiving images. Any closing argument must
retain the actual two-sided even source and its martingale structure,
or another specifically paid property beyond SSC's one-cohort cone.

Supporting versions: SEB root_separated_entropy_rank_bv.md,
3bb950ff8e3d1420af8cdbbfda60522615c84cc2; AES
bd8d836d137b6a4711e26ef4ac6fa45b6b5ee3b8; USP
42a8c441e5b8e73feb33b6a87755a346c0851abc; WSC
root_weighted_source_clock_power.md; TTC
d3ae4f066b42e0685241e517115ae99ffbe1fb5f.
