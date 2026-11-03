# Moving radial scales and centers: same-time control and the actual kinetic time bridge

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete application of audited OSP/TSB and the inherited
STF2 temporal bridge; independent audit requested. Abbreviation: MRH.

The scalar argument survives arbitrary time dependence of the radial
regularization. It also survives moving position and velocity centers:
two opposite actual spatial sources cancel the center-transport term.
No bound on any center speed, acceleration, or scale derivative is
needed. A common phase patch is retained explicitly for the final
temporal estimate; a scalar time modulus at fixed radial coordinate
is not substituted for the time modulus of the kinetic profile.

## MRH1. Moving-profile class and geometry

Fix d>=1, 0<sigma<2, q=1+sigma, and 0<lambda<=Lambda. Let
R_0>0 be a fixed small core radius, rho_*=R_0/4, and
Y_0=rho_*^(2q). Let X(t),V(t) be C1 center curves and let
0<=r(t)<=rho_* be any Borel function. No structural bound on
X',V' or time regularity of r is imposed.
Put

    Y(t,x,v)=|x-X(t)|^2+J_(r(t))(v-V(t)),
    J_r(u)=(r^2+|u|^2)^q-r^(2q).                       (MRH1)

Suppose a bounded classical solution of the exact original equation
satisfies

    f(t,x,v)=G(t,Y(t,x,v))                             (MRH2)

whenever

    [|x-X(t)|^2+(|v-V(t)|^2+r(t)^2)^q]^(1/(2q))<=R_0.

The scalar trace G is continuous, and is C1 in t and y on compact
positive-y intervals. This follows directly from its actual trace
`G(t,y)=f(t,X(t)+sqrt(y)e_1,V(t))` for y>0 and the classical
regularity of f and the centers. Its individual derivative bounds
are not structural. No y derivative at zero is assumed: OSP6's
positive-start version and continuity supply that endpoint. The
complete actual f is bounded and classical as before, and its
exterior need not have any radial form.

Write M=||f||_(L^infty(D)), H=||h||_(L^infty(Q)). All source norms
below are these actual essential norms. For the source and same-time
claims it suffices that |X|,|V|<=1/4 and R_0 is small enough that
all explicitly used sources remain interior.

Let beta be exactly the scalar exponent in TRH2/OSP5, namely

    a0=sigma/(2q),  a1=sigma/2,
    c0=2^(-a1)[1-(3/2)^(-a0)],
    C0=1/(1-a1)+2/a0,
    beta=min(a0/2,lambda c0/(4 Lambda C0)).              (MRH3)

Then G has a structural spatial C^beta estimate in y on a fixed
inner scalar interval, for t>=1/4. Consequently f has a uniform
SAME-TIME Euclidean C^beta estimate on every corresponding moving
inner phase box, with constant C(M+H), independent of X',V' and
the time variation of r.

For a full spacetime conclusion require one fixed outer phase patch
to lie inside these moving inner boxes for the whole comparison
time interval. A concrete sufficient condition is given in MRH5.
On a fixed smaller patch and t>=1/2, the actual kinetic equation
then gives a Euclidean C^alpha estimate, where

    alpha=beta/max(1,sigma)>0.                         (MRH4)

All constants depend only on the structural tuple and the fixed
core/common-patch geometry. Fixed centers and an arbitrarily fast
moving r(t) satisfy the common-patch condition automatically.

## MRH2. Two opposite actual sources remove every center velocity

At a scalar radius y>=0, choose the two actual phase points

    x_+(t,y)=X(t)+sqrt(y)e_1,
    x_-(t,y)=X(t)-sqrt(y)e_1,
    v_+(t,y)=v_-(t,y)=V(t).                            (MRH5)

They both have Y=y. At fixed physical time the velocity dependence
is even about V(t), so the classical velocity gradient of f vanishes
there. At a positive-y source the spatial gradient is
`2(x-X)G_y`. Differentiate the ACTUAL trace
`G(t,y)=f(t,X(t)+sqrt(y)e_1,V(t))` with y fixed. Since the velocity
gradient vanishes, this gives

    G_t=f_t+X'.grad_x f                              at x_+. (MRH6)

The identical identity holds using x_-; its fixed-y derivative is
also X'. Thus the two actual material derivatives are

    G_t(t,y)+A(t,y),       G_t(t,y)-A(t,y),
    A=2sqrt(y)(V-X').e_1 G_y(t,y).                     (MRH7)

The trace derivative and the material derivative have been kept
distinct and their difference computed explicitly. This proof never
differentiates the Borel scale r(t). If r happens to be C1, direct
differentiation of J_(r(t))(v-V(t)) gives the same result: at v=V,
the r' terms cancel and the V' term is multiplied by v-V=0. We use
the identities at y>0 and reach y=0 only by continuity, so a
singular scalar derivative at zero is not silently evaluated.

At either source a receiving velocity v=V+w changes the scalar
coordinate by the SAME amount J_(r(t))(w), independent of the
source sign, y, X, and V. Thus both full radial auxiliary extremal
intervals are identical. This is the cancellation that permits
arbitrary center speeds without assuming X'=V.

## MRH3. True exterior and original essential source

Use the same fixed scalar cutoff as TRH: it equals one on
[0,2Y_0], vanishes on [3Y_0,infinity), and takes values in [0,1].
For y<=3Y_0, the scalar value G(t,y) is attained at the source
MRH5 inside the true radial core, because
`y+r(t)^(2q)<=4Y_0`. Hence |G(t,y)|<=M. Denote the bounded
cutoff extension by U(t,y); its supremum is at most M.

At either source with y<=Y_0, disagreement between the complete
actual receiving profile and U(t,y+J_(r(t))(w)) can occur only
when J_(r(t))(w)>Y_0. Uniformly for r(t)<=rho_*, this forces

    |w|>rho_*sqrt(2^(1/q)-1).

Thus every admissible row has a full exterior discrepancy at most

    E_tail=C_(d,sigma,R_0)Lambda M.                    (MRH8)

This is exactly the actual receiving-state estimate TRH9--10,
unchanged by the moving centers because marks are increments from
the actual velocity V(t). No exterior symmetry or radial identity
is assumed beyond the stated core.

Let M^-(t,y),M^+(t,y) be the scalar extremals of the complete U
with the exact current-time pushforward base nu_(r(t)). The
localized essential-source argument below gives, at the TWO actual
sources,

    M^--H_* <= U_t+A <= M^++H_*,
    M^--H_* <= U_t-A <= M^++H_*,
    H_*=H+C_(d,sigma,R_0)Lambda M.                    (MRH9)

The source-continuity extension is performed in full original
spacetime before these points are selected. Fix
0<delta_0<min(rho_*sqrt(2^(1/q)-1),1/4), small enough that all
receiving points with |w|<=delta_0 near the selected sources remain
inside the original classical region. Discard the TRUE far tail
first, at absolute cost C Lambda M delta_0^(-sigma). The resulting
inner extremals and the original material derivative are continuous
by local classical regularity and the local Hessian domination.
Their a.e. inequalities therefore extend to the actual sources.
At either source the retained receiving values agree with U's
radial lift. Restoring this bounded auxiliary lift's tail costs
another C Lambda M delta_0^(-sigma), giving MRH9. This uses no
continuity of the true far exterior and no time continuity of
r(t): all continuity used before restriction belongs to the
original classical f. No value of an arbitrary h representative
is sampled on a null moving curve.

Average the two upper bounds and the two lower bounds. The large
center-transport term A cancels EXACTLY, leaving

    M^--H_*<=U_t<=M^++H_*                              (MRH10)

at every scalar base 0<y<=Y_0. The original rows at the two
sources need not be equal; only their common full extremal interval
is used. The same observation works in d=1 and requires no
transverse direction perpendicular to V-X'.

## MRH4. Common time-dependent scalar base and same-time phase control

The current pushforward measure is exactly

    N_(r(t))(z)=(|S^(d-1)|/sigma)
              [(r(t)^(2q)+z)^(1/q)-r(t)^2]^(-sigma/2).

Its density is the decreasing derivative given in TRH6. TSB4 and
TRH7--8 prove its global weak scaling with the fixed orders a0,a1,
and N_(r(t))(1) has uniform positive upper/lower bounds. No time
modulus or derivative of this base is required.

Project U_t onto the interval [M^-,M^+] and use the exact endpoint
row interpolation from TRH4. This supplies one Borel row k_*(t,y,z)
in [lambda,Lambda] and a pointwise source bounded by H_* such that

    U_t=integral[U(t,y+z)-U(t,y)]
                                  k_*(t,y,z)nu_(r(t))(z)dz+h_*.
                                                                  (MRH11)

Only the base's common physical-time dependence is used. It has
not become a different base for each of the two coupled scalar
states. TSB constructs its finite-cutoff clocks with one fixed
deterministic dominating measure, so the speed of r(t) is immaterial.

Restrict physical time first to [1/8,1] and apply a fixed affine
time rescaling in TSB/OSP. The output at t>=1/4 gives

    |U(t,y)-U(t,y')|<=C(M+H)|y-y'|^beta
                                      for y,y'<=Y_0/2. (MRH12)

For two strictly positive scalar starts, the individual derivatives
are finite on the compact bounded below by their minimum, since
every scalar jump is positive. OSP6's positive-start proof therefore
applies with the same constants. Its estimates extend to y=0 by
continuity of the actual trace. Each cutoff is removed on its fixed
positive-start compact before this endpoint passage. No uniform
derivative bound at or near zero is assumed.

At a fixed time, Y(t,x,v) is uniformly Lipschitz on phase boxes
whose distances from X(t),V(t) are fixed and small, because

    grad_x Y=2(x-X),
    grad_v Y=2q(|v-V|^2+r^2)^(q-1)(v-V).

With the constant c from TRH14, the moving box

    |x-X(t)|<=c rho_*^q,       |v-V(t)|<=c rho_*

has Y<=Y_0/64. Combining this fact with MRH12 proves the stated
uniform same-time Euclidean C^beta estimate there. This estimate
alone is valid for arbitrary interior center excursions.

## MRH5. Retain one common phase patch for the time bridge

A concrete sufficient condition for a fixed common outer patch is

    |X(t)|<=c rho_*^q/8,
    |V(t)|<=c rho_*/8,                  1/8<=t<=1.     (MRH13)

Then the fixed box

    P_out=B_(c rho_*^q/2) x B_(c rho_*/2)

lies in every moving inner box, since the corresponding relative
coordinates are bounded by 5c/8 times the respective radius scale.
The same-time Euclidean estimate consequently holds on P_out for
every t>=1/4, with the same structural constant. No rate of change
of the centers or scale is involved in MRH13.

More generally, MRH13 may be replaced by the explicit requirement
that one fixed outer phase patch, with a fixed interior margin,
be contained in all the moving inner boxes over the comparison
time interval. If that common-patch condition is absent, this note
asserts only the same-time result of MRH4 on the moving boxes; it
does not infer a spacetime modulus from their moving geometry alone.

## MRH6. The actual kinetic equation supplies temporal regularity

Use the inherited STF2 temporal bridge at its exact frozen version
listed below. Its hypotheses are met by the ACTUAL original kinetic
solution, source, and true exterior: beta<min(1,sigma), the
same-time estimate is uniform on P_out for t>=1/4, and f is globally
bounded on the whole receiving strip by M.

The same-time Euclidean C^beta bound also bounds STF's kinetic
same-time seminorm of exponent beta, since on a fixed small patch

    |(dx,dv)|<=C(|dv|+|dx|^(1/q)).

STF2's phase-envelope proof therefore gives, on a fixed smaller
phase patch and for sufficiently short h with t,t+h>=1/2,

    |f(t+h,x+h v,v)-f(t,x,v)|
                          <=C(M+H)h^(beta/sigma).      (MRH14)

The characteristic remains in the outer patch for a fixed positive
short-time threshold determined by the phase margin and bounded
velocity. Larger h are handled by boundedness. This bridge uses
the original kinetic material derivative, its genuine receiving
tail, and the actual source; it does not use the scalar time modulus
at fixed y.

At the later common time, the stronger Euclidean phase estimate
gives

    |f(t+h,x+h v,v)-f(t+h,x,v)|<=C(M+H)h^beta,

because the velocities in the comparison patch are bounded.
Combining with MRH14 proves

    |f(t+h,x,v)-f(t,x,v)|
                         <=C(M+H)h^[beta/max(1,sigma)]. (MRH15)

Finally combine this temporal estimate with the same-time phase
estimate and use beta>=beta/max(1,sigma). This proves the full
Euclidean C^alpha bound MRH4 on a fixed smaller phase box, for
example one with each displayed outer radius reduced again by
a fixed factor, and physical times in [1/2,1].

At no step was partial_t Y(t,x,v) assumed to exist or bounded for
general v. The scale may be only Borel, and center derivatives may
be arbitrarily large. The actual classical kinetic equation is
exactly what pays that missing temporal piece.

## MRH7. Scope and relation to prior obstructions

This excludes fixed-parameter low-regularity families formed from
arbitrarily changing smooth scalar radial shapes, arbitrarily rapid
changes of the regularization scale, and arbitrarily fast center
motion within a common observed core, as long as they satisfy the
complete original equation with bounded data. The phase exponent
and final spacetime exponent are structural multiples of
lambda/Lambda for fixed sigma. At lambda=1, FPL's stationary radial
subfamily still gives the matching inverse-contrast upper order.

The result extends TRH's fixed-r time-dependent class. It does not
cover a general nonradial velocity shape, arbitrary sums of packets,
or an arbitrary kinetic solution without the scalar representation.
Without a fixed common phase patch, only its same-time moving-core
conclusion has been asserted here. The full unrestricted target
remains unresolved.

Exact dependencies:

- OSP, `root_one_sided_weak_scaling_parabolic_holder.md`, frozen
  `f5ea4f2955ae9186970bf4deb3f6071b56526c0d`.
- TSB, `root_time_dependent_one_sided_base.md`, frozen
  `26f13fefb22cee6a9b62e8dc942ba805bcd6de1a`, independently audited
  in `counter_audit_time_dependent_one_sided_base.md`, frozen
  `a7aee824de9ef0a406561e43694f3c6c15d25bb7`.
- TRH's exact scalar/exterior construction, frozen
  `64fc86a471ebadfeeaabc377191220a9f3c6277b`.
- STF2, `same_time_sharp_failure_profiles_20261027a.md`, frozen
  `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`. The complete source
  and the separate STE source were read in this run and imported
  byte-exactly. Only STF2's bounded-cylinder, nonsharp temporal
  bridge is used here; no sharp-failure normalization is assumed.

The new opposite-source cancellation, moving-geometry restriction,
and final use of the stronger same-time Euclidean modulus are
proved explicitly above.
