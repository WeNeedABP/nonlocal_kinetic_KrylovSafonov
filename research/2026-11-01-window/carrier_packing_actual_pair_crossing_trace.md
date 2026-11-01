# A finite measure-level pair crossing trace for the actual kinetic law

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete candidate; independent audit requested. This proves
bounded mass of localized high-power pair traces. It does not prove
their absolute continuity or vanishing on monokinetic occupation.

## PCT1. Actual-law statement

Let (X,V) be a one-dimensional actual kinetic law on [0,T], with
X'=V, cadlag V, no continuous velocity martingale, zero symmetric-
truncation drift, and increment-even jump density satisfying the
stable upper bound Lambda |w|^(-1-sigma), 0<sigma<2. A lower bound
is not needed in this note. Take two independent copies, with

    D_t=X_t-X'_t,       W_t=V_t-V'_t.

For every B>=1 and p>2 there is a finite C_(B,p,T,Lambda,sigma) such
that, for every real a and delta>0,

    delta^(-1) E integral_0^T
      1_(a<D_t<a+delta) 1_(|V_t|,|V'_t|<=B) (W_t)_+^p dt
                                                        <= C. (PCT1)

The initial distribution is arbitrary. In terms of the one-particle
phase laws f_t, independence expresses the left side as the
corresponding two-copy pair integral against f_t tensor f_t.
The same result holds for the opposite orientation.
When 0<sigma<1 the improved range p>1+sigma also holds, by PCT4a.

Consequently the measures

    nu_delta(dt)=delta^(-1) E[
       1_(0<D_t<delta)1_(|V_t|,|V'_t|<=B)(W_t)_+^p]dt

have uniformly bounded mass and admit weakly convergent subsequences
on the compact time interval. Their limits can initially only be
asserted to be finite Radon measures, not L1 time densities.

## PCT2. A bounded monotone velocity transform

Choose a smooth strictly increasing bounded function psi_B on R which
equals the identity on [-B,B], and has bounded first and second
derivatives. Such a function is obtained by integrating a smooth
positive integrable derivative equal to one on that interval.

Evenness and the standard small/large mark split give a uniform bound
on the actual generator applied to psi_B:

    |L_t psi_B(v)|
       <= C Lambda [||psi_B''|| infinity
                         + ||psi_B|| infinity] =: C_B.

Indeed the small-mark symmetric second difference is O(w^2), and
the large-mark difference is bounded. Both kernel integrals converge
for 0<sigma<2. The squared jump increments of psi_B are also uniformly
integrable, using its Lipschitz bound at small marks and boundedness
at large marks.

Thus Ito's formula supplies

    psi_B(V_t)=psi_B(V_0)+M_t+A_t,
    |dA_t/dt|<=C_B,

where M is a square-integrable martingale. No first or second moment
of V itself has been assumed. In the product filtration of the
independent copies,

    Y_t=psi_B(V_t)-psi_B(V'_t)=Y_0+N_t+Q_t

is a bounded semimartingale with N a martingale,

    |Y_t|<=M_B:=2||psi_B|| infinity,
    Var_(0,T)(Q)<=2C_B T.                            (PCT2)

Strict increase preserves the sign of W globally. On the bounded
velocity patch in PCT1, Y=W exactly.

## PCT3. Expected upcrossing bound

Let U_c(Y) count completed upcrossings of Y from at most zero to
at least c, using the usual successive hitting-time definition.
The bounded predictable buy-low/sell-high strategy has gain at least

    c U_c(Y)-M_B.

Its martingale gain has expectation zero, while its Q-gain is at
most Var(Q). Stopping after finitely many crossings and then taking
monotone limits proves

    E U_c(Y) <= (M_B+2C_B T)/c.                      (PCT3)

Overshoots improve the gain of a completed crossing and cause no
problem. The estimate is valid with arbitrary initial Y_0; if it
starts above zero, the first later crossing of the geometric level
will simply be counted separately below.

## PCT4. Coarea and transverse crossings of a fixed spatial level

Almost surely D is Lipschitz on [0,T], because both velocity paths
are cadlag and hence bounded on that compact interval. For a level z
let N_z(c) count its positive transverse crossings at which the
ordinary derivative D'=W exists, both velocities are bounded by B,
and W>c. Between any two such crossings of the same level, D must
decrease somewhere. Hence W<0 somewhere between them, so also Y<0
there. At each counted crossing Y=W>c. Thus, by comparing any finite
ordered collection of crossings and then taking its supremum,

    N_z(c)<=1+U_c(Y).                                (PCT4)

This is a deterministic pathwise assertion. It does not condition on
a future crossing or insert its indicator into a jump compensator.

The one-dimensional area formula, with the weight used in PCT1,
gives the level density

    F(z)=sum_(t:D_t=z, D'(t)=W_t>0)
            1_(|V_t|,|V'_t|<=B) W_t^(p-1)

for almost every z. Contributions at times where D' does not exist
are irrelevant to the formula. Set c_n=B 2^(-n), n>=0; the intervals
(c_n,2c_n] cover every possible positive W on the patch. Then

    F(z)<=sum_(n>=0)(2c_n)^(p-1)[1+U_(c_n)(Y)].      (PCT5)

The right side is independent of z, and its expectation is finite
by PCT3, since

    sum_n c_n^(p-1)<infinity,
    sum_n c_n^(p-2)<infinity   when p>2.

Integrating PCT5 over (a,a+delta), dividing by delta, and using the
area formula proves PCT1. In fact the time-erased weighted crossing
measure has a level density bounded in expectation uniformly in
the level; this strengthens a mere absolute-continuity assertion in
that time-erased variable.

## PCT4a. The finite-variation improvement when sigma<1

For 0<sigma<1, the actual velocity has pure-jump finite-variation
paths. The continuous drift is zero: the small-jump compensation is
absolutely convergent and its odd integral vanishes by evenness.
Composition with the smooth Lipschitz psi_B preserves the absence
of continuous variation. Thus Y is pure-jump BV pathwise.

Fix sigma<q<=1. Boundedness and Lipschitz continuity of psi_B give

    E sum_(t in I)|Delta Y_t|^q <= C_(B,q) |I|       (PCT7)

on every deterministic interval I. At small marks the compensator
integrand is bounded by C|w|^q, integrable because q>sigma; at large
marks it is bounded. Simultaneous jumps of independent copies cause
no difficulty, since |a+b|^q<=|a|^q+|b|^q.

Fix a level z and list any finite collection of its positive crossings
in I, with bounded-patch crossing speeds u_i>0. Between every two
successive crossings there is a time with Y<=0. Choose the resulting
rise intervals ending at the subsequent crossings; they are disjoint.
Pure-jump variation and q<=1 imply

    sum_(i>=2) u_i^q <= sum_(t in I)|Delta Y_t|^q.

If p>1+sigma, choose q in (sigma,min(1,p-1)]. Since u_i<=2B,

    sum_i u_i^(p-1)
      <=(2B)^(p-1)
         +(2B)^(p-1-q) sum_(t in I)|Delta Y_t|^q.     (PCT8)

This controls all finite collections and hence the full nonnegative
sum. Expectation and coarea prove PCT1 in the wider range p>1+sigma.
It also shows that all crossings after the first within an interval
of length h cost O(h) in expected weighted mass. A separate estimate
on the first crossing can therefore yield time concentration bounds;
it still does not yield occupation domination for arbitrary source
sets.

## PCT5. The exact missing weighted-source estimate

For a deterministic Borel subset F of one-particle time-phase space,
one may insert 1_F(t,X_t,V_t) into PCT1 and retain the same finite
bound. This does not yield a bound tending to zero with

    rho(F)=E integral_0^T 1_F(t,X_t,V_t)dt.

The upcrossing argument counts the values of F at random crossing
times, whereas rho measures ordinary occupation. The values at those
times cannot be replaced by an arbitrary dt dP representative, and
the crossing event is not an admissible future weight in a jump
compensation identity.

A bound of the form

    limsup_(delta->0) nu_delta(F)<=C rho(F)^theta,
    theta>0,                                        (PCT6)

uniformly over Borel F on a bounded patch, would be a substantial
additional result. It would permit Lusin exclusions of bad source
sets in a monokinetic argument. Neither PCT1 nor the terminal
projection Frostman estimate proves PCT6. In particular, bounded
mass of the measure-level traces does not justify interchanging a
pointwise limsup in time with its integral; PTE4 gives the elementary
free-crossing diagnostic for that distinction.

