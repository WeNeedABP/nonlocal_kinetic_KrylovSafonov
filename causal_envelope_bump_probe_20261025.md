# Incoming contacts of a causal kinetic concave envelope

Version CEB1, 2026-10-25. **Complete explicit auxiliary probe,
author checked.** This does not prove a projected ABP estimate or the
target Holder estimate. It tests the slow-time narrow spatial bump used
against ordinary joint-convex contacts in KABP5. The causal constraint
retains a substantial incoming contact set for that bump.

## CEB1 — Reward and admissible majorants

Let

\[
 \phi(z)=\begin{cases}
 \exp[-z^2/(1-z^2)],&|z|<1,\\0,&|z|\ge1,
 \end{cases}
 \qquad \psi(v)=(1-v^2)_+.
\]

The function phi is smooth, even, equals one at zero, and is strictly
decreasing on(0,1). The velocity function is smooth on(-1,1), continuous
on all velocities, zero outside[-1,1], and concave on[-1,1]. Fix T=1/4
and eta(t)=t/T on[0,T]. For integer n>=6 set

\[
 u_n(t,x,v)=\eta(t)\phi(nx)\psi(v).
                                                        \tag{CEB1.1}
\]

Consider majorants Gamma>=u_n on[0,T] times[-1,1]^2 that are concave in
v and nondecreasing along forward free characteristics, i.e. T Gamma>=0
in the characteristic/viscosity sense. Require zero initial values and
zero spatial and velocity boundary values. The pointwise infimum of
such majorants lies between u_n and each explicitly constructed member
of this class. This elementary sandwich suffices to identify the
contacts below; no smoothness or obstacle theorem for that infimum is
used in this probe.

## CEB2 — An explicit stationary causal concave profile

For x>=0 write a=phi(nx). Define G_n(x,v) for |v|<=1 as follows. For
v>=0 set G_n=1-v^2. For v<0:

* if 0<=a<=1/2, set G_n=1+v;
* if 1/2<a<=1, put b=sqrt(1/a-1), p=2sqrt(a(1-a)), and set

\[
 G_n(x,v)=\begin{cases}
 a(1-v^2),&-1\le v\le-b,\\
 1+pv,&-b\le v\le0.
 \end{cases}                                           \tag{CEB2.1}
\]

At a=1 the second interval has length zero. For x<0 impose the symmetry
G_n(x,v)=G_n(-x,-v). Set G_n=0 at |v|=1 and outside that interval when
an exterior value is needed.

For each x this is a concave majorant of phi(nx)psi(v). At v=-b the
value of the affine piece equals a(1-b^2), and its slope is
p=2ab, the derivative of the quadratic there. At v=0 its left slope
p>=0 drops to the right slope0 of1-v^2, as concavity requires. The
line is the tangent to the concave quadratic at-b and hence lies
above it. When a<=1/2,

    a(1-v^2)<=1+v  for -1<=v<=0,

because a(1-v)<=1. These facts prove the majorization and concavity
including the transitions a=1/2 and a=1.

Moreover, for each fixed v<0, G_n(x,v) is nonincreasing as x increases
on x>0. On the quadratic branch its x derivative is a_x(1-v^2)<=0.
On the affine branch, a>=1/2 and

\[
 p_a={1-2a\over\sqrt{a(1-a)}}\le0,
 \quad a_x\le0,
 \quad (G_n)_x=p_xv\le0.
\]

On the remaining branches the derivative is zero. The pieces match
continuously, so this monotonicity holds across their interfaces. For
v>0 the function is constant on x>0; reflection gives the corresponding
properties on x<0. It follows globally that

\[
 v\partial_xG_n\ge0                                \tag{CEB2.2}
\]

in the characteristic sense. Thus G_n is a stationary causal concave
majorant, bounded between zero and one.

On the entire spatial line, G_n is in fact the least *stationary*
majorant with these properties. For x>0 and v>0, causal monotonicity
forces any such majorant to dominate its value at x=0, hence to be at
least psi(v). For negative v it must dominate a psi(v). Concavity then
forces the chords in CEB2.1 and, when a<=1/2, the chord from(-1,0)
to(0,1). The constructed G_n attains these bounds. This stationary
description is explanatory only; the finite-time contact conclusion
uses the localized majorant constructed next.

## CEB3 — Localization preserves the exact incoming contacts

Let delta=1/n and rho_delta(x)=sqrt(x^2+delta^2). Choose a smooth
nondecreasing zeta with zeta=0 on(-infinity,0] and zeta=1 on[1,infinity).
Put

\[
 P_n(t,x)=\zeta\!\left({t+3\delta-\rho_\delta(x)\over\delta}\right).
\]

For |x|<=delta one has P_n=1 throughout[0,T]. Also P_n=0 when
|x|>=t+3delta, so for n>=6 its support stays strictly inside(-1,1).
For |v|<=1,

\[
 T P_n={\zeta'\over\delta}
                     (1-v\rho_\delta'(x))\ge0.
\]

Define

\[
 \overline\Gamma_n(t,x,v)
              =\min\{\eta(t)G_n(x,v),P_n(t,x)\}.
                                                        \tag{CEB3.1}
\]

Both entries are nondecreasing along each free characteristic, so their
minimum is as well. Both are concave in v (the second is constant in
v), and the pointwise minimum of concave functions is concave, as is
seen by intersecting their convex hypographs. Each dominates u_n:
for P_n this uses P_n=1 on the spatial support of u_n. The minimum is
zero initially because eta(0)=0; it vanishes at the spatial boundary
and at |v|=1. Hence it belongs to the stated majorant class.

Whenever x>0, phi(nx)>1/2, and

\[
 v\le-\sqrt{1/\phi(nx)-1},                       \tag{CEB3.2}
\]

one has G_n=phi(nx)psi(v). Thus
overlineGamma_n=u_n at every such point. Any pointwise least causal
concave majorant Gamma_n^* therefore satisfies

    u_n<=Gamma_n^*<=overlineGamma_n=u_n

there. These are exact contact points, for every0<t<=T. No numerical
grid or asymptotic envelope identification is involved.

## CEB4 — The projected contact source grows on a fixed incoming band

Choose the fixed interval I=[z_-,z_+] contained in(0,1) on which
3/4<=phi(z)<=4/5. Its length is positive, and

    m_phi=min_(z in I)(-phi'(z))>0.

Take the fixed velocity band J=[-9/10,-4/5]. Since
sqrt(1/a-1)<=1/sqrt(3)<4/5 for a>=3/4, CEB3.2 holds throughout

    [T/2,T] times (I/n) times J.

Every point in this box is consequently a contact of the least causal
concave majorant. On it,

\[
 T u_n
 =\eta'\phi(nx)\psi(v)+\eta n v\phi'(nx)\psi(v)
 \ge {1\over2}\,{4\over5}\,{19\over100}\,m_\phi n.
                                                        \tag{CEB4.1}
\]

Fix any admissible increment-even kernel, including the constant stable
kernel. Its value on psi is uniformly bounded for v in J by a constant
C(d=1,sigma,Lambda,J): small increments stay away from the velocity
boundary and use the quadratic second difference, while larger
increments have finite stable mass and bounded integrand. Since the
time-position factor is constant in velocity,

\[
 |L_Ku_n(t,x,v)|\le C\eta(t)\phi(nx)\le C,
                       \qquad v\in J.             \tag{CEB4.2}
\]

For all sufficiently large n,

    T u_n-L_Ku_n >= c n

on the displayed contact box. Therefore any nonnegative projected
source g_n(t,x) satisfying

    T u_n-L_Ku_n<=g_n(t,x)

at every causal contact must obey

\[
 \|g_n\|_\infty\ge c n,\qquad
 \int_{T/2}^T\int_{I/n}g_n(t,x)\,dx\,dt\ge c'>0.
                                                        \tag{CEB4.3}
\]

The same conclusion holds for the local collision operator a0 partial_vv,
whose value on psi is-2a0 on J. No assertion about a uniform source norm
near |v|=1 is needed for this diagnostic.

## Exact conclusion and limitation

KABP5's ordinary joint(x,v) affine contacts can hide all large transport
derivatives of a narrow spatial bump and admit a bounded projected
contact source with vanishing projected integral. The slow-time bump
above cannot do that for the causal kinetic concave contact class:
the entire fixed incoming band CEB3.2 remains in contact, and its
projected contact-source integral is bounded below independently of n.

This only verifies that this particular obstruction does not carry over.
It proves no geometric maximum principle for the causal envelope.
In particular flat continuation faces can have positive T Gamma and
negative nonlocal L_K Gamma without being contacts; their contribution
must still be analyzed. A separate fast-time-burst probe by
`kinetic_abp` tests the different claim based solely on the integral of
(T Gamma)(-Gamma_vv); no bound of that form is asserted here.
