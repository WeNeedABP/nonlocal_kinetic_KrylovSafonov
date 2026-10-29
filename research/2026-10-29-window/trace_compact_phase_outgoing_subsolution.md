# Compact phase support through an outgoing velocity layer

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: analytic candidate, independent audit requested.

This strengthens BCV by making the initial phase density compactly
supported also in x. It is a direct subsolution construction, not a
conditioning or truncation of the paths of a previously built law.

Input: NTP1's homogeneous stationary stable pair (mu,a), with
1<sigma<2, p=1+sigma, 2<gamma<p, F=a mu, and the two profile derivative
bounds. For the concrete NSA input gamma=11/4 and sigma is sufficiently
close to two. Let L^j=v partial_x+a I^j, with jumps |h|<=4 as in BCV.
The same proof works with the full stable operator L.

## CPS1. Statement and weight

For every R>0 there is a compactly supported probability density q_R
on [-R,R] x [-1,1] such that

    (L^j)*q_R is in L1,
    (L^j)*q_R>=-C_R q_R,
    integral (L^j)*q_R=0.                          (CPS1.1)

The positive source C_R q_R+(L^j)*q_R is supported in
[-R,R] x [-5,5] and has every polynomial phase moment. For the full
stable operator it is still in L1, but has an unbounded velocity tail.
Both versions retain

    integral q_R(x,v)dv>=c_R |x|^((1-gamma)/p)

near x=0. The initial density itself has every polynomial moment.

Choose eta=eta_R even and C-infinity, equal to one on |x|<=R/2,
strictly positive on |x|<R, zero on |x|>=R, and nonincreasing for x>0.
Choose chi even and C-infinity, equal to one on |v|<=1/2, positive on
|v|<1, zero for |v|>=1, and nonincreasing on v>0. Finally choose a
nonnegative C-infinity bump omega_+ supported on one closed interval
[a,b] strictly inside (1/4,1/2), positive on (a,b), with omega_+<=1,
and put omega_-(v)=omega_+(-v).

Let omega(x,v) agree with omega_+ for x>=R/3 and with omega_- for
x<=-R/3, using a smooth interpolation between them. Define

    W(x,v)=eta(x)^2 chi(v)
                +eta(x)(1-eta(x))omega(x,v),
    q_R=Z_R^(-1)W mu.                             (CPS1.2)

The interpolation region lies where eta=1, so its derivative never
contributes to W. The factor W is smooth, compactly supported and
equals chi near the phase origin. Moreover W>=eta^2 chi and
omega<=chi. Thus Z_R is finite and positive, and the claimed initial
moments and spatial singularity follow immediately.

## CPS2. A cutoff fact away from the phase origin

Let x range in a compact interval bounded away from zero, and let
zeta be a fixed nonnegative C-infinity velocity bump supported on
one closed bounded interval, positive in its interior, with the
interval's length strictly less than four. Then

    [I^j,zeta]F(x,v)>=-C zeta(v)F(x,v).            (CPS2.1)

The same fact holds for the full stable operator. On a compact
velocity interval the positive F and its first two derivatives are
uniformly bounded relative to one another, by the profile bounds
and |x|>=c>0. Away from the boundary of the bump, Taylor's theorem
and the finite far-mark rate give the desired bound. At a boundary
point the bump and its first two derivatives vanish. A fixed interior
receiving interval where zeta>0 gives a uniformly positive contribution
cF(v), while the small-mark negative part tends to zero by the
vanishing derivatives and the remaining negative part is at most
C_epsilon zeta(v)F(v). Thus the commutator is nonnegative sufficiently
close to the bump boundary. Outside the support it is simply
I^j(zeta F)>=0. These estimates are uniform in the stated x interval.

This proof applies to omega_+ and omega_-; their support is short
enough that the fixed receiving marks have lengths below four. For
chi, BCV3 proves the stronger global-in-x version, including the
singular phase origin.

## CPS3. Interior and outgoing velocities

The distributional product formula is

    (L^j)*(W mu)=[I^j,W]F-W I^far F-v W_x mu,
    [I^j,W]F=eta^2[I^j,chi]F
                     +eta(1-eta)[I^j,omega]F.     (CPS3.1)

For the full stable operator omit the I^far term and replace I^j by I.
On |v|<=1, |I^far F|<=CF by BCV2. The first commutator is bounded
below by -C eta^2 chi F globally. The second appears only where
|x|>=R/2 and is bounded below by -C eta(1-eta)omega F by CPS2.
Together, these terms are bounded below by -C W mu.

On every compact subinterval |x|<=R-delta, eta is bounded below.
Since |W_x|<=C_R chi and W>=eta^2 chi, the transport weight term
is also bounded below by -C_{R,delta}W mu there. The only remaining
issue is the spatial boundary.

Near x=R the interpolation is constant, omega=omega_+, eta'<0 and
eta<1/4. Therefore

    W_x=eta'[2eta chi+(1-2eta)omega_+].             (CPS3.2)

The bracket is nonnegative. Hence -v W_x mu>=0 for all outgoing
velocities v>=0. The previous commutator bound handles that entire
half of velocity space. Near x=-R the identical argument applies to
outgoing velocities v<=0.

## CPS4. Incoming velocities are paid by a fixed receiver interval

Near x=R and for -1<=v<0, omega_+(v)=0, so W=eta^2 chi and

    -v W_x mu>=-2 eta |eta'| |v|chi mu.             (CPS4.1)

The omega_+ commutator, however, is now exactly I^j(omega_+ F)(v).
Its fixed receiving support lies in (1/4,1/2), at a uniformly
positive distance from this source half-interval, with all marks
shorter than four. Since x remains in a compact interval away from
zero, the profile comparison gives

    [I^j,omega_+]F(x,v)>=c_R F(x,v),
                                      -1<=v<0.    (CPS4.2)

The same estimate is valid for I. Its contribution to (CPS3.1) is
at least c_R eta(1-eta)F. The potentially negative chi commutator
and far-mark correction are O(eta^2 chi F), while (CPS4.1) is
O(eta |eta'|chi F). As x approaches R, both eta and eta' tend to
zero. Thus on one fixed sufficiently small boundary layer the
positive term c_R eta F dominates all of them. The full residual is
nonnegative there on incoming velocities. The left boundary uses
omega_- and incoming v>0 in the same manner.

Outside |v|<1 the weight and its x derivative vanish, and the
remaining adjoint jump term is nonnegative. Outside |x|<R all terms
vanish. Consequently (CPS1.1)'s lower bound holds globally.

## CPS5. L1, mass and initial product domination

Near x=0 one has W=chi, so the exact L1 commutator proof BCV4
applies: gamma<p pays the velocity derivative after x integration.
Away from x=0, all coefficient-product derivatives used in the
commutators are locally bounded, the weights have compact support,
and F has integrable velocity tails. Standard small-mark Taylor
bounds and the finite far-mark rate therefore give absolute L1
integrability. The spatial transport weight term is also L1. These
same bounds justify the distributional product rule and prevent any
unpaid point-supported residual.

Testing by expanding smooth cutoffs gives zero total mass, exactly
as in BCV4. For I^j the source remains in the compact velocity set
[-5,5]. For I it has an integrable stable tail. All statements about
the truncated source's moments follow from compact support.

A useful additional property is

    q_R(x,v)<=A_R |x|^(-gamma/p)
                 1_{|x|<R}1_{|v|<=1}.            (CPS5.1)

Because gamma<p, the spatial envelope on the right is integrable.
Thus q_R is dominated by a finite multiple of a PRODUCT probability
g_R(x)dx tensor nu(dv), where g_R is supported in [-R,R] and nu
is uniform on [-1,1]. More generally any fixed velocity density
bounded below on [-1,1] works. After a Galilean shift by c, the same
statement holds if nu is bounded below on [c-1,c+1].

This product domination is a measure inequality at time zero. It
does not itself transfer the later singularity to one spatial
anchor. That separate disintegration and gliding-hump argument must
be supplied before making an anchor-law claim.

## Scope

The result is an exact compact-initial-density subsolution for both
the full stable and fixed-truncated stable operators. Finite-source
realization is still a distinct interface. No nearbinary field,
small original jump-energy budget, or immutable spatial tag has
been constructed. Those additional LSP structures remain available
to a genuine communication proof.
