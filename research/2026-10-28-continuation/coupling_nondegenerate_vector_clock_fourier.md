# Nondegenerate vector clocks: actual killed Fourier contraction

Date: 2026-10-28. Author: `/root/coupling`.
Status: auxiliary extension of NDF/NMC, independent audit requested.
This does not assert a new unrestricted kinetic Holder theorem.

## VCF1. Exact theorem

Let D=B_R(v_*) be a ball in R^d and let 1<=m<=d. Let V_y be a consistent
strong Markov velocity family killed at its first exit from D, with
increment-even stable jump density between lambda_0 |w|^(-d-sigma) and
Lambda_0 |w|^(-d-sigma), zero symmetric-truncation drift, and no continuous
martingale part. Let F:D->R^m be C2 and satisfy

    |DF(v)^T e|>=d0>0 for every unit e in R^m,
    ||DF(v)||<=D1,       ||D2F(v)||<=D2.                    (VCF1.1)

The last norm is the bilinear operator norm. The complex killed
terminal-velocity measures

    R^xi_(a,b)(v,A)=E_(a,v)[exp(-i xi dot integral_a^b F(V_y)dy)
                                 1_(V_b in A,tau_D>b)]

obey, for |xi|>=xi0,

    sup_(v in D)||R^xi_(a,b)(v,.)||_TV
           <=C exp[-c(b-a)|xi|^(sigma/(1+sigma))].        (VCF1.2)

Here c,C,xi0 depend only on d,m,sigma,lambda_0,Lambda_0,R,d0,D1,D2,
not on v_* or an additive constant in F. Thus the killed additive
functional has a C-infinity density in R^m at every positive elapsed
time, uniformly over initial mixtures as in NMC1.

## VCF2. Boundary and interior block estimates

The proof below records every change from the audited NDF argument and
the scalar NMC extension. Set r=|xi|^(-1/(1+sigma)) and e=xi/|xi|.
Fix a large constant A, to be chosen from the derivative bounds.

If the starting velocity v lies within Ar of the boundary of D, assume
r<R/(2A), put n=(v-v_*)/|v-v_*|, and choose a receiver ball of radius r
centered at v+(A+3)r n. It lies entirely outside D. While the pre-jump
velocity stays within distance r of v, all receiver increments have
size at most (A+5)r. A constant finite receiver density
lambda_0((A+5)r)^(-d-sigma) on this ball is therefore an actual
subchannel, of total rate q=c_A lambda_0 r^(-sigma).

For h0=kappa0 r^sigma with kappa0 small, the original upper-bound
maximal estimate NDF2 gives probability at most one quarter of a
velocity deviation greater than r. If the probability of exiting D
by h0 is less than one quarter, at every earlier time the probability
of still being alive and inside this r-ball is at least one half.
No selected receiver can already have occurred on that event.
First-jump compensation gives exit probability at least qh0/2.
Otherwise exit probability already exceeds one quarter. Hence this
boundary shell has a uniform positive loss, independent of r.
All maximal estimates may be applied to velocity frozen after its
exit jump; no extension of the Markov family outside D is needed.

For an interior v define

    alpha_(v,e)=DF(v)^T e/|DF(v)^T e|^2,
    |alpha_(v,e)|<=1/d0,
    e dot DF(v)alpha_(v,e)=1.

With L0=1+pi and ell_0(z)=min(z,1,L0-z), use the two center paths

    gamma_1(a+r^sigma z)=v,
    gamma_2(a+r^sigma z)=v+r alpha_(v,e)ell_0(z).

Their central Fourier phases differ by pi with an error bounded by

    (D2 L0/(2d0^2))r.                                  (VCF2.1)

This is Taylor's theorem applied to the scalar function e dot F;
no derivative of alpha_(v,e) is used. NDF4 in dimension d gives positive
structural mass in tubes of radius eta r around each center path.
Their phase errors are at most D1 eta L0. NDF3's common receiver and
killed continuation in B_(3rho r)(v), of duration kappa(rho r)^sigma,
adds error at most 3D1 kappa rho^(1+sigma).

Choose rho and then eta<rho so the sum of these two errors is below 1/8;
choose A>1/d0+eta+3rho+1; then choose r0 so small that r0<R/(2A)
and (VCF2.1) is below 1/8. All retained paths are in D for initial
distance greater than Ar. NDF's trimming to a common terminal-velocity
measure of mass at least theta_*>0 now gives contraction at most

    1-(2-2/8-1/8)theta_*<1

over a block of length Lr^sigma, L=L0+kappa rho^sigma. Reduce kappa0
so the boundary loss occurs before this same block endpoint. Thus the
whole starting ball has one uniform contraction factor. Killed Markov
composition and block iteration prove (VCF1.2). Fourier inversion in
R^m gives the density conclusion, since the bound dominates all powers
of |xi| outside a fixed ball and the remaining Fourier mass is bounded.

## VCF3. A uniform large-drift vector clock

Write v=(v1,v_perp), fix R>0, and let |c|>=2R. On B_R(0) put

    F_c(v)=(-c v1/(c+v1), c v_perp/(c+v1)),
    ell_c(z,v,w)=[c/(c+v1)] k(cz,v,w).                    (VCF3.1)

For any original even stable kernel k, the latter bounds are between
2lambda/3 and 2Lambda. Put s=c/(c+v1) in [2/3,2]. The derivative of
F_c has block form

    DF_c=[[-s^2,0],[-s^2 v_perp/c,s I_(d-1)]].

Its operator norm is at most 6. Its inverse has diagonal block norms
at most 9/4 and 3/2 and lower-left column norm at most 3/4, hence
||DF_c^(-1)||<=3. Thus the smallest singular value is at least 1/3.
For the Hessian write F_c=s Jv, J=diag(-1,1,...,1). Since
|s'|<=4/|c| and |s''|<=16/c^2,

    ||D2F_c||<=16R/c^2+8/|c|<=16/|c|<=8/R.             (VCF3.2)

Therefore VCF1 has constants independent of c for this entire family.
For a kinetic law with coefficient k(X1+ct,V,w), the spatial clock
z=t+X1/c is increasing while |V|<R. If tau(z) is its inverse, then

    U_z=(c tau(z)-cz, X_perp(tau(z)))
       =(-X1(tau(z)),X_perp(tau(z)))

has derivative F_c(W_z), W_z=V_(tau(z)), and the actual jump kernel
is ell_c. This follows by the same predictable time substitution as
NMC3. The original coefficient may be arbitrary measurable in its one
scalar spatial argument; it has no dependence on the other positions.

The deterministic stopped-path comparison NMC4 applies coordinatewise
and identifies U_z, up to a sign in its first component, with the full
position at physical time z in the large-|c| limit, subject to the
same joint stopped-law convergence and exit-time continuity assumptions.
The resulting candidate limiting stopped spatial marginals are smooth
in all d spatial coordinates, not merely in a projection.

## VCF4. Finite drift and the remaining interface

For finite c on a velocity ball with m<c+v1<M, the arrival variable
(physical time,perpendicular position) has transport

    F(v)=(1/(c+v1),v_perp/(c+v1)),
    ell(y,v,w)=k(y,v,w)/(c+v1).

This F is a smooth local diffeomorphism: its inverse is
v1=1/F1-c and v_perp=F_perp/F1. On a fixed compact velocity ball away
from c+v1=0, all derivative and inverse-derivative bounds required in
VCF1 are finite. Hence its killed arrival laws have smooth densities
in their d-dimensional arrival variables.

Any use of these facts to exclude a spatial label must still establish
the stopped-law limit, transfer label visibility to almost every clock
plane, and prove overlap of the two retained density supports. This
note does not claim those facts or a Holder conclusion. Dependence of
the coefficient on the perpendicular positions would break the common
velocity continuation, so VCF does not cover arbitrary x-dependence.
