# The complete signed passive obstruction persists along an actual full-clock law

Date: 2026-10-26. Author:
`/root/clock_hessian/general_prior_passive`.
Status: auxiliary actual-time construction proved below; independent audit
requested. The initial color is NONCONSTANT and the permitted physical
duration shrinks with the constructed multiscale family. No initial entropy
edge is paid, and no target counterexample is asserted.

Inputs: PMS `periodic_multiscale_signed_passive_obstruction_20261026b.md`
(4d94a4a2f1ec40cecd62c046b9c170425386baba), PBR
`periodic_passive_baseline_and_real_prior_20261026b.md`
(9ec408e297be41a75769e77d522464d5cfe0f234), ACT
`all_current_sizes_canonical_transfer_20261026b.md`
(96a09052429b31d7728bf2a2615fd8f106c8db1d), ATC
`actual_time_cost_of_periodic_coding_20261026b.md`
(cc0a1f3164caed02c63269cd11d33bc0167f63cc), and FHP
`many_scale_full_horizon_passive_obstruction_20261026b.md`
(653720384456ed3692ba3bc63b8c25e5154eb595).

## ASP1. Precise actual-time statement

For any R>0 there are:

- a globally defined increment-even kernel K_y(w) with the SAME fixed
  stable ellipticity bounds for every R;
- a smooth bounded periodic g with 0<=g<=1 and a nonconstant initial color;
- a genuine compactly supported probability prior P_0 for (Y_0,V_0),
  with V_0=0;
- an explicit actual full infinite-activity kinetic jump process Z_r with
  this kernel and that prior;
- fixed 0<h_0<H<infinity and 0<a_0<a_1<infinity;

such that, with F(r,y,v)=g(y-rv), the unconditional passive first variation
T_q evaluated at the ACTUAL prior P_r=Law(Z_r) and its prestate color F(r,.)
satisfies

    Phi(r):=E_copy integral_(h_0)^H dh integral_(a_0)^(a_1) da/a
                           integral_0^infinity nu(dq) T_q(P_r,F_r)
                  >=R,      0<=r<=T_R,                  (ASP1.1)

for some T_R>0. EVERY actual and current-clock size is included. All-q
representation invariance means that the same Phi is obtained from the
canonical q-independent tail maps of K_y.

The smooth observable solves the exact backward equation

    (partial_r+v partial_y+L_K)F=-h,   h=-L_KF,

and for every 0<T<=T_R,

    E_T:=E integral_0^T Gamma_K(F)(r,Z_r)dr<=C_R T^(1+sigma),
    S_T:=E integral_0^T |h(r,Z_r)|dr<=C_R T^(1+sigma),
    ||h||_(L-infinity([0,T] x R^2))<=C_R T^sigma,          (ASP1.2)

where sigma=2alpha. The constants C_R and T_R may depend on the example;
they are NOT uniform in R. In particular the time-normalized signed current
can be arbitrarily large while its original energy and integrated source
have higher-order small-time decay. Its total time-integrated value still
has the small factor T.

## ASP2. Smooth a strict frozen example before constructing the dynamics

PMS and PBR provide a periodic full signed budget exceeding, say, 4R+4.
ATC1 permits taking its color to be smooth without losing that strict
lower bound, after choosing sufficiently separated finite scales. Its
maps have the form

    T_(q,y)(b)=c_q(y)b,
    c_q(y)=1 outside a finite union Q of compact positive q intervals,
    1/sqrt(2)<=c_q(y)<=sqrt(3/2).                          (ASP2.1)

Each member has full absolute q/h integrability in the periodic experiment.
First truncate only h to a fixed interval [h_0,H] while keeping ALL q,
then apply ACT3's all-q transfer to a sufficiently long real uniform interval
prior. Retain a strict all-q finite-h frozen budget exceeding 3R+3.

The finitely many spatial coefficient functions in (ASP2.1) may now be
smoothed periodically. For example convolve each squared coefficient with
a positive smooth mollifier and take the positive square root. The same
bounds [1/2,3/2] on c_q^2 remain valid. At almost every y the smoothed
coefficients converge to the original ones. For the absolutely continuous
real interval prior, fixed q,h,a and positive copy covariance, the endpoint
observations converge almost surely and their bounded first-variation
expectations converge. The PRE posterior is unchanged by this coefficient
smoothing. FHP's uniform all-q finite-h majorant permits dominated
convergence through q,h,a and copied covariance. Fix one smoothing fine
enough to keep the frozen budget above 2R+2.

Thus g and the finitely many spatial c_q are smooth and bounded. There
is q_*>0 such that c_q=1 for ALL q<q_*. Stable Gaussian-envelope bounds
from MPF6 give fixed ellipticity independent of this smoothing and of R.
The initial real uniform interval is compact. Optional kinetic scaling as
in CPR places it in (-1/4,1/4) x {0}, without changing the frozen budget,
map bounds, or the additive-small-q property.

## ASP3. Explicit full-clock construction, without deleting small jumps

Use a Poisson random measure of physical age r, clock size q, and Brownian
mark B, with intensity dr nu(dq) times Wiener measure. For q<q_* the
velocity increments are the additive marks B_q. Their compensated sum is
a well-defined square-integrable pure-jump Levy process because

    integral_0^(q_*) E B_q^2 nu(dq)=integral_0^(q_*)q nu(dq)<infinity.

Between all marks, position is the time integral of velocity. Marks with
q>=q_* have finite rate, since integral_(q_*)^infinity nu(dq)<infinity.
Interlace them recursively with the additive small-jump process, using
at such a mark the finite update

    V_r=V_(r-)+c_q(Y_(r-))B_q.

Every finite time interval contains only finitely many of these large-clock
marks, each of finite realized size; no global large-jump moment is needed.
The construction is therefore nonexplosive, has cadlag V and continuous Y,
and is right-continuous at r=0. Its velocity generator is exactly

    L_K phi(y,v)=integral_0^infinity nu(dq)
                        E[phi(y,v+c_q(y)B_q)-phi(y,v)].   (ASP3.1)

Centering makes the small-q generator integral finite on smooth bounded
tests with bounded second velocity derivative. Gaussian subordination with
the bounded coefficients gives precisely the original K_y; all small and
large clock sizes are present. This construction requires no limiting
existence theorem for arbitrary rough spatial coefficients.

## ASP4. Continuity of the complete passive functional at the actual initial law

We record the needed continuity rather than relying on a no-jump event,
which would be false for the full small clock. Fix q>0 away from the finitely
many coding-band boundaries, a>0, and a positive definite copied covariance.
Suppose r_j->0 and P_j weakly tends to P_0. The maps c_q(y) are continuous,
and g(y-r_jv) tends locally uniformly to g(y). Fresh Gaussian marks therefore
give weak convergence of the joint prestate/color and endpoint/color laws.

Convolving the prestate/color measures with the fixed positive Gaussian
gives locally uniform convergence of the observation densities p_j and
q_j. One may justify local uniformity by bounded Gaussian derivatives and
tightness, or by equicontinuity and pointwise weak convergence. The limiting
p is positive, so m_j=q_j/p_j converges uniformly on every compact
observation set. The m_j are all in [0,1]. The joint pre/post observations
are tight, hence the expectation form

    E[2F(m_j(O_post)-m_j(O_pre))
                            -(m_j(O_post)^2-m_j(O_pre)^2)]

converges by compact truncation and boundedness. This proves continuity of
the fixed-q copied functional without a moment assumption on P_j.

Copy averaging and integration on compact q/h/a ranges follow by bounded
dominated convergence. To include every q, use the PRIOR-UNIFORM majorant

    E_copy|T_q|<=C min(1,q h^(-1/alpha)).                  (ASP4.1)

On h in [h_0,H], its small-q tail is at most C epsilon^(1-alpha), and
its large-q tail is at most C Q^(-alpha), with constants depending only
on the fixed h interval and structural map bounds. Thus all-q integration
preserves continuity, uniformly over the varying priors. The finitely many
q-boundary values have zero nu measure.

Actual right continuity gives Z_r->Z_0 almost surely, hence P_r weakly tends
to P_0. Consequently Phi(r)->Phi(0)>2R+2. Choose T_R>0 so that Phi(r)>=R
on [0,T_R]. This proves (ASP1.1). ACT1 identifies the same all-q Phi with
its canonical-map representation at every r,h,a; no chosen q band is
asserted to remain individually invariant.

## ASP5. Original source/energy and the actual short-time obstruction

The transport derivative of F(r,y,v)=g(y-rv) is exactly zero. By stable
ellipticity, the change of variables u=rw and the bounded first two
derivatives of the fixed smooth periodic g give

    Gamma_K(F)(r,y,v)<=C_g r^sigma,
    |L_KF(r,y,v)|<=C_g r^sigma.                           (ASP5.1)

For the generator bound use increment evenness and its symmetric second
difference, so no nonintegrable first-order term is introduced when
sigma>=1. The constants are finite for this fixed example. They are of
order M_H^sigma for the ATC smoothing, which explains their deterioration
with the number of hidden scales. Integrating (ASP5.1) proves (ASP1.2)
along the actual full process, without any prior or velocity moments.

Combining the genuine signed-current lower bound and these original costs,

    integral_0^T Phi(r)dr>=R T,
    E_T+S_T+sqrt(T E_T)=O_R(T^(1+sigma/2))=o(T).            (ASP5.2)

Therefore no estimate paying this complete signed passive current ONLY by
C[E_T+S_T+sqrt(T E_T)] can hold with C independent of T, even for one fixed
positive-current example and its fixed copied-horizon interval. The same
failure holds for the absolute or positive-part version. This strengthens
the earlier FSH isolated-early-Hessian obstruction to the complete passive
first variation after the favorable mixture defect is retained.

The L-infinity source and integrated source are distinct: the former is
O_R(T^sigma), whereas S_T is O_R(T^(1+sigma)). Nothing here claims a
contradiction for a bound containing an unintegrated source term of a
different scale. Nor is an initial entropy edge or a later physical-time
compensation included in (ASP5.2).

## ASP6. Local stopping and the exact remaining scope

After the optional compact-support scaling, stop at exit from a fixed
interior phase cylinder. Right continuity and the interior initial support
make the survival mass tend to one as r decreases to zero. Its alive
subprobability prior tends to P_0; degree-one homogeneity and ASP4 give
the same initial continuity and positive short-time current. Original
energy/source occupation only decreases on stopping. Actual triggering
exit entropy is NOT thereby paid or removed from a complete balance.

The initial color of P_0 is nonconstant and has an unpaid entropy budget.
ATC/HCL show that this high-frequency pattern has a short physical lifetime
under controlled source/energy. Thus (ASP5.2) is compatible with bounds
that retain initial entropy, local exits, or appropriate whole-time
cancellation. It does not refute the repository's Holder estimate.
For the target's forward notation the genuine backward observable is
F(r,y,v)=f(t_*-r,-y,v); the source sign used here is the corresponding
backward sign. The transported example itself also satisfies the forward
source equation because its transport derivative vanishes.
