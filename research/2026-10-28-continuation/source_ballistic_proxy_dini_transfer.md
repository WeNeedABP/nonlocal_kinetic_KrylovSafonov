# Time-retaining ballistic proxies inherit a Dini overlap budget

Date: 2026-10-28. Author: /root/l1_quantile.
Status: complete quantitative transfer lemma; independent audit requested.
It supplies an upper budget, not segregation of the free proxies.

## BPD1. Actual inputs and the proxy measures

Let Q be a one-dimensional actual stable kinetic law, with immutable
initial tag I in {0,1}, on [0,T]. Use the predictable increment-even
stable bounds, zero symmetric-truncation drift, and no continuous
velocity martingale part, at any order 0<sigma<2. Put

    nu_i(dt,dx)=E_Q[1_{I=i} W(V_t) delta_(X_t)(dx)]dt,
    W(v)=(1+|v|)^(-1-sigma).

Assume the saved SCL logarithmic same-time subcoupling bound, hence
LDB's Dini blurred-overlap bound. The exact source is
rank_log_transport_dini_label_blur.md, Git blob
77bbb229a15e1a8fba87e97ccff2d449c7209c28, LDB1.2--1.3 and LDB4.
Choose the permitted compact noise density

    phi(z)=(1/4) 1_{|z|<=2},   phi_r(z)=r^(-1)phi(z/r),
    b(r)=integral_0^T integral_R
                      min(phi_r*nu_0(t),phi_r*nu_1(t)) dx dt.

Then integral_0^1 b(r)dr/r<infinity. Here convolution is only in x;
physical time is retained exactly.

Fix a base interval J compactly contained in (0,T), a velocity bound
B<infinity, and 0<h<h_0 with J+h contained in (0,T). For each tag let
e_i(s,omega) be any jointly measurable weight in [0,1], supported where
|V_(s+h)|<=B. It may depend on the whole path. Define the time-retaining
ballistic proxy

    Y_(s,h)=X_s+h V_s,
    beta_i^h = integral_J E_Q[1_{I=i} e_i(s,omega)
                               delta_(s+h,Y_(s,h))]ds.

Let M(h) be the mass of the greatest common submeasure beta_0^h wedge
beta_1^h. This exists for arbitrary finite Borel measures: take the
minimum of their Radon--Nikodym densities relative to their sum.
No spatial density of either proxy is assumed. Weights and the base
interval may vary measurably with h without changing the estimates.

For every 0<r<=1,

    M(h) <= C_B b(r)+C |J| h^(sigma+1) r^(-sigma).       (BPD1.1)

Consequently, for every 0<gamma<1+1/sigma,

    M(h) <= C_B b(h^gamma)+C |J| h^(sigma+1-sigma gamma),
    integral_0^(h_0 wedge 1) M(h) dh/h < infinity.        (BPD1.2)

The constants depend only on the stated structural parameters and B.
This is a genuine same-physical-time transfer from actual occupations.

## BPD2. Original-law ballistic error

For each deterministic base time s and threshold u>0, the original
compensator upper bound and symmetry imply

    P(sup_(0<=a<=h)|V_(s+a)-V_s|>u | F_s)
        <= C h u^(-sigma).                            (BPD2.1)

Indeed remove jumps larger than a fixed small multiple of u; their
conditional probability is at most C h u^(-sigma). The remaining
compensated martingale has conditional quadratic variation at most
C h u^(2-sigma), and conditional Doob gives the same bound. All
truncation drifts vanish by increment symmetry. This argument works
at every order, including sigma=1, and needs no velocity moment.

Since X'=V,

    |X_(s+h)-Y_(s,h)|
        <= h sup_(0<=a<=h)|V_(s+a)-V_s|.

It follows that

    P(|X_(s+h)-Y_(s,h)|>r/2 | F_s)
        <= C h^(sigma+1) r^(-sigma).                  (BPD2.2)

Multiplication by arbitrary weights <=1 preserves the unconditional
integrated bound. No claim is made that the actual compensator itself
survives future weighting.

## BPD3. Lift a common proxy position to actual same-time positions

Disintegrate the weighted record measures on (s,whole path) over their
proxy outputs (t=s+h,y=Y_(s,h)). Standard Borel path spaces provide the
conditional kernels. Lift the common submeasure beta_0^h wedge beta_1^h
using the product of these two conditional kernels. This gives a
coupling of records of mass M(h), with dominated original marginals,
the SAME base time s, and equal proxy positions y. In particular the
two actual endpoint times t=s+h are equal.

Discard records for which either endpoint error exceeds r/2. By
(BPD2.2), the discarded mass is at most

    C |J| h^(sigma+1) r^(-sigma).

For every retained pair, the actual positions x_0,x_1 at time t obey
|x_0-x_1|<=r. Push the retained coupling to (t,x_0,x_1), obtaining
kappa. Both its marginals are dominated by the bounded-future-velocity
actual tagged occupations. Since W(v)>=(1+B)^(-1-sigma)=:w_B on
their support, their marginals are in turn bounded by w_B^(-1)nu_i.

For two centers separated by at most r, the uniform densities on their
intervals of radius 2r have overlap at least 3/4:

    integral min(phi_r(z-x_0),phi_r(z-x_1)) dz >= 3/4.

Pointwise min of two integrals dominates the integral of their pointwise
minimum under any coupling. Integrating this fact over the same-time
coupling kappa, and then using its marginal domination, gives

    b(r) >= (3/4) w_B kappa(total).

Together with the discarded-mass estimate, this proves (BPD1.1).
The same argument works with other fixed noise kernels having a
positive overlap under unit-size translations.

## BPD4. Dini transfer and the exact scale obstruction

Substitute r=h^gamma in (BPD1.1). The error exponent
sigma+1-sigma gamma is positive precisely in the stated range.
The change of variable r=h^gamma gives

    integral_0^(h_0 wedge 1) b(h^gamma) dh/h
        = gamma^(-1) integral_0^((h_0 wedge 1)^gamma) b(r) dr/r.

The error term is also Dini-integrable, proving (BPD1.2). Directly from
the SCL logarithmic cost one also obtains, for 0<r<1,

    M(h) <= C_B/log(1/r)+C |J|h^(sigma+1)r^(-sigma).

The Dini conclusion is stronger than this isolated logarithmic upper
bound. Neither conclusion forces M(h)=0 for h>0. In particular a lower
bound of the form M(h)>=c h^p with p>0 is compatible with the Dini
budget, because integral_0^1 h^p dh/h is finite. Thus a merely
power-small free crossing or overlap production does not contradict
the saved separation information. A successful transfer needs an
additional lower mechanism with a nonintegrable accumulation across
scales, or a stronger actual-error/label estimate.

## BPD5. Why the new phase geometry does not already provide that mechanism

SPE/PPE give supercritical energy for time-erased actual phase
occupation when sigma>1. SCM gives a measurable curve-density mixture
for the time-erased phase occupation when sigma<1. FRE/FCM can use
such measures as initial measures for new straight free paths, subject
to their other premises.

The proxy beta_i^h here is different: it retains the common physical
base time s, so it depends on the phase disintegration at that time.
Replacing those slices by the time-erased phase measure mixes distinct
physical base times. The original same-time binary segregation and
SCL coupling budget do not apply to that mixed-time construction,
even at fictitious free time h=0.

A sufficient additional premise for importing the phase criteria
slice by slice would be an appropriate measurable energy or curve
decomposition of the fixed-time phase laws for almost every common
base time. Neither finite energy of their time average nor PPE's
single-path two-time energy estimate supplies this premise. The
energy of the average contains an integral over two independent base
times; the equal-time diagonal has two-dimensional time measure zero.
This is an unpaid disintegration interface, not a contradiction with
the known purely singular phase examples.

Even if that slice premise were supplied, the free proxies would not
inherit exact spatial segregation: (BPD1.1) is the justified transfer
statement. No exact free-to-actual rank-chain rule, selected-jump
receiver compression bound, or resolution of the original target is
claimed here.
