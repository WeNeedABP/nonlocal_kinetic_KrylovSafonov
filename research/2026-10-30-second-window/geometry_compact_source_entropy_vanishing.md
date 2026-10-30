# Vanishing positive birth entropy on a compact singular source carrier

Date: 2026-10-30. Author: /root/label_geometry.
Status: written proof; independent reconstruction requested.
The closed-graph observation was proposed by /root. The quantitative
positive-part estimate below uses HSC's pointwise envelope. All conclusions
are at the exact physical base, or after the explicitly ordered removal
of base observation. No simultaneous heat/age limit is supplied.

## CSV1. Fix one positive compact Lusin source

Use the actual GMS law and the USP population mu, with base m and source
lambda B, 0<lambda<=A0 m. Suppose the PSH singular base component has
positive source mass. Choose a compact set E in an interior physical-time
strip, of positive lambda mass, on which the conditional velocity
hyperplanes can be written

    H_z={v:n(z).v=b(z)},    |n(z)|=1,

with n and b continuous on E. Lusin's theorem and inner regularity permit
such a choice. Retain the FIXED source

    lambda0=lambda restricted to E,       L=lambda0(all)>0,

and its actual normalized recent cohorts nu_h. Choose h0 below both the
minimum physical time of E and its remaining distance from the terminal
horizon, so every source point has t>h and every birth in E has a full
future interval of length h0 for all h<h0.
Then nu_h has total mass L for 0<h<h0, h nu_h<=mu, and

    nu_h -> lambda0(dz) B_z(dv) weakly as h down to 0. (CSV1.1)

The weak limit is the actual right-continuous source limit used in RSE;
GMS pays tightness and its velocity moments. Keep the WHOLE denominator
population and its whole equation throughout.

Let N_h be the base projection of nu_h and put q_h=dN_h/dm. RSC gives
q_h>0 lambda0-almost everywhere for each fixed h<h0. This is a spacetime
statement and uses actual stable infinite activity and the fresh mark
product; no deterministic-time positivity is asserted.

## CSV2. Recent mass on the compact source carrier tends to zero

The phase graph

    G_E={(z,v):z in E, n(z).v=b(z)}

is closed. Domination by mu and PSH imply

    nu_h(E times R^d)=nu_h(G_E).

The receiving law B_z=pi_z^W*Gamma has an absolutely continuous normal
projection with a uniformly bounded density. Thus B_z(H_z)=0 for every
admitted source fiber and

    (lambda0 B)(G_E)=0.

Portmanteau applied to (CSV1.1), with GMS tightness for its unbounded
velocity direction, yields

    e_h:=N_h(E) ->0.                                (CSV2.1)

Every e_h is nevertheless strictly positive by RSC. Thus the actual
recent density is positive almost everywhere on E, but tends to zero
in L1(m restricted to E). This is stronger than merely saying that a
recent entropy diverges; it identifies the escape on one fixed compact
source carrier. It says nothing about N_h of shrinking neighborhoods of E.

## CSV3. A uniform exponential moment of the HSC ratio envelope

Use HSC's isotropic observation

    p_R(y)=c_d R^3/(R^2+|y|^2)^p,    p=(d+3)/2,
    0<R<=1.

At z in E disintegrate the old and recent phase laws as pi_z and eta_h,z,
and write a_R=p_R*pi_z, b_h,R=p_R*eta_h,z, kappa_R=p_R*B_z. RSC ensures
the recent conditional probability is defined lambda0-almost everywhere.
The exact observed phase ratio is

    r_h,R(z,y)=q_h(z)b_h,R(z,y)/a_R(z,y).

HSC3 gives the pointwise upper envelope

    log(b_h,R/a_R)<=U_R(z,y),

    U_R=p log 2+2p log(1+|y|)+2p M_pi(z)
                     +2p log_+(1/|n(z).y-b(z)|),
    M_pi(z)=integral log(1+|v|)pi_z(dv).              (CSV3.1)

It is independent of h and of the particular recent conditional law.
Let S_R(dz,dy)=lambda0(dz) kappa_R(z,y)dy and set

    theta=1/(24p)=1/[12(d+3)].

Then

    sup_(0<R<=1) integral exp(2 theta U_R)dS_R<infinity. (CSV3.2)

Here is an explicit verification. The three nonconstant factors in the
exponential are

    (1+|y|)^(1/6),
    exp[M_pi(z)/6],
    max(1,|n(z).y-b(z)|^(-1/6)).

Holder with exponent three reduces them respectively to a source
one-half velocity moment, to exp[M_pi/2], and to the inverse one-half
normal-distance moment. The first is uniform in R by GMS and the IMO
observation's finite first moment. Jensen gives

    integral lambda0 exp[M_pi/2]
       <=integral lambda0 integral (1+|v|)^(1/2)pi_z(dv)
       <=A0 integral (1+|v|)^(1/2)mu(dz,dv).

If the common normal density bound is M, the third integral is at most
L(1+4M), since the integral of |u|^(-1/2) over -1<u<1 equals four.
All three quantities are finite. The hyperplane direction and offset
are unrestricted; only the uniform projected receiving-density bound
is used. No recent velocity moment enters this envelope estimate.

## CSV4. The positive phase birth test vanishes at a power of e_h

For every x>0, log_+ x<=x^theta/theta. Equations (CSV3.1)--(CSV3.2) and
Cauchy--Schwarz therefore give

    integral log_+ r_h,R dS_R
       <=theta^(-1) (integral lambda0 q_h^(2 theta))^(1/2)
                         (integral exp(2 theta U_R)dS_R)^(1/2).

Since 2 theta<1 and lambda0<=A0 m,

    integral lambda0 q_h^(2 theta)
       <=L^(1-2 theta)(integral lambda0 q_h)^(2 theta)
       <=L^(1-2 theta)(A0 e_h)^(2 theta).

Consequently there is a finite constant C_E, independent of h and R, with

    sup_(0<R<=1) integral log_+ r_h,R dS_R
                                <=C_E e_h^theta ->0. (CSV4.1)

The same conclusion holds for OCE's positive smooth truncated birth test
Phi_A', because 0<=Phi_A'(r)<=log_+r for A>=1. Thus on this fixed compact
singular-base source, the positive birth budget is o(1)/h after the
fixed-parameter removal of base observation. Its age integral is
o(log(b/a)) as a decreases to zero, for every fixed b>0.

## CSV5. Full Shannon birth entropy has a negative divergent upper bound

The full source logarithm is well defined as an extended integral: its
positive part is finite by CSV4. RSC prevents an undefined conditional
law on a source-positive fiber. HSC bounds the positive part of its
conditional-velocity logarithm by a fixed C_H. Jensen gives

    integral lambda0 log q_h
       <=L log[(integral lambda0 q_h)/L]
       <=L log[A0 e_h/L].

Hence, uniformly for 0<R<=1,

    integral log r_h,R dS_R
       <=L log[A0 e_h/L]+C_H ->-infinity.             (CSV5.1)

This is an upper bound in the extended sense; the integral may already
be minus infinity at a fixed h. It is not permission to insert an
undefined infinity-minus-infinity difference into an entropy identity.

A finite version is useful. For every fixed delta>0,

    0<=integral log(1+r_h,R/delta)dS_R
                      <=C_E delta^(-theta)e_h^theta. (CSV5.2)

Thus, uniformly in R,

    integral log[(r_h,R+delta)/(1+delta)]dS_R
          ->L log[delta/(1+delta)].                  (CSV5.3)

This is the bounded-below derivative of the convex entropy

    Phi_delta(r)=(r+delta)log[(r+delta)/(1+delta)]-r+1.

It permits ordinary finite lower-logarithm truncations when a complete
age identity is written, while retaining all of that identity's other
terms. No unproved untruncated entropy chain rule is used here.

## CSV6. Ordered observation limits and the remaining boundary

HSC7 applies to the bounded positive birth test at each fixed h,R, so
its common-base-observation limit is bounded by (CSV4.1). On every fixed
age interval [a,b] the inverse-age cap is finite, and the same convergence
may be integrated before allowing a to decrease. This is precisely the
order already justified in HSC4.

For the full logarithm there is a corresponding one-sided statement.
Replace log r by log(max(r,delta)); at fixed h,R,delta this is a bounded
continuous test of the capped ratio. HSC7 gives its exact observation
limit. Since log r<=log(max(r,delta)), then decreasing delta to zero
shows that the upper limit of the observed full source logarithm is at
most its raw value in (CSV5.1), including when that value is minus infinity.

None of these estimates is uniform on a joint base-blur/age trajectory.
Nearby old fibers outside E may contribute before the raw hyperplane is
resolved. In particular CSV2 controls N_h(E), not N_h(E_epsilon) when
epsilon changes with h. The spatial transport production and its
conditional-current trace remain unproved. This note strengthens the
fixed-source interface without claiming the original target is resolved.

Dependencies: GMS and USP for the actual source and moments; PSH/RSE for
the singular hyperplane and newborn weak limit; RSC for positive recent
conditional mass; HSC (read at blob 3896414784e8c34896280245eb0d92da136c408c)
for the pointwise isotropic ratio envelope and ordered observation lemma.
