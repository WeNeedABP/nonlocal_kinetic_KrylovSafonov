# Endpoint-power colors: a native fine face and its exact clock requirement

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **EPC28**, version 1.
Status: proved static/same-law fine-face theorem, coarse-core transfer,
and a matching one-time calibration. The live-color source current is
not proved here. The endpoint-power proposal is due to `/root`.

## 1. Same-law weighted colors and Gaussian posterior pairs

Let a finite actual phase law mu, of mass m<=1, carry the original
immutable bit I and a bounded field 0<=F<=1. The observation is the
SAME independent Gaussian with genuine kinetic covariance, velocity
scale R, position scale R^(1+sigma), and amplitude in a fixed compact
positive interval. Define, for k>=1,

    w_0=(1-F)^k,       w_1=F^k,
    P=S_C mu,         P_i=S_C(w_i mu),
    a_i=P_i/P,
    E_(p,k)=integral (P_0+P_1)^(1-2p) P_0^p P_1^p,
                                  0<p<=1/2.             (EPC1)

Zero total mass is interpreted as zero. Since w_0+w_1<=1,

    E_(p,k)<=integral P(a_0 a_1)^p
            <=m^(1-p) A_k^p,
    A_k=integral P a_0 a_1.                              (EPC2)

The measure defining A_k is obtained by drawing an output with
density P and then two INDEPENDENT latent draws from its posterior.
Each draw's marginal, including its original bit and its Gaussian
noise, is the original actual joint law. In particular, Gaussian
noise tails and original field errors can be paid from their true
marginals. No density of mu, conditional slab bound, or new receiving
law is required.

Let B be the original region on which the same-time sharp modulus
holds, let e_box=mu(B^c), and suppose on B

    |F(z)-F(z')|<=(1+C_0 alpha) rho_0(z,z')^alpha+2e_j,
    rho_0=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8).           (EPC3)

At a fixed alpha, e_j is removed in the classical limit. If the
standard Gaussian coordinates of both posterior draws have norm
at most M>=1, then `rho_0(z,z')<=C_1 R M`. Define

    d=[1-(1+C_0 alpha)(C_1 R M)^alpha-2e_j]_+.

When d>0, EPC3 implies `F(z')-F(z)<=1-d`. Maximizing
`(1-F(z))F(z')` subject to this inequality gives exactly

    w_0(z)w_1(z')<=(1-d/2)^(2k)<=exp(-kd).              (EPC4)

Indeed the maximizing pair is `F(z)=d/2`, `F(z')=1-d/2`.
The bad posterior-pair event has mass at most
`C m exp(-c M^2)+2e_box`, by the two original Gaussian marginals.
Thus

    A_k<=m exp(-kd)+C m exp(-cM^2)+2e_box.               (EPC5)

This proves a same-law fine face without a posterior denominator.

## 2. Sharper use of the original near-bit fidelity

Assume also

    e_F=integral |F-I| dmu.

On a good posterior pair put `e_l=|F(z_l)-I_l|`. If
`e_1+e_2<=d/2`, the ordered original bits I_1=0,I_2=1 would give
`F(z_2)-F(z_1)>=1-d/2`, contradicting the good-pair separation.
If the bits are equal, `|F(z_2)-F(z_1)|<=d/2`; if they are in
the reverse order, both factors in the weighted product are
small. For 0<d<=1/2 these remaining cases give uniformly

    w_0(z_1)w_1(z_2)<=exp(-c_2 k),                       (EPC6)

for a fixed positive c_2. For example, in the equal-bit case
the unconstrained product maximum is at most `(5/8)^2` before
raising to k. On the complementary pair event, Markov's inequality
and the exact marginal identity give mass at most `4e_F/d`.
Use EPC4 there. Hence

    A_k<=m exp(-c_2 k)+(4e_F/d)exp(-kd)
                     +C m exp(-cM^2)+2e_box,            (EPC7)
    E_(p,k)<=m^(1-p) A_k^p.

The first term covers the actual wrong-color possibilities; they
are not discarded or silently relabeled. Formula EPC7 also holds
under a declared finite positive time/birth weight: first integrate
the nonnegative pair estimate and retain its SAME-law error and
box masses, then use Holder with the finite total parent mass.
No time-by-time population normalization is needed.

## 3. The proposed endpoint-power schedule

Let L=log(1/alpha), fix 0<a<1 and K>0, and choose

    k=1/[alpha(log L)^a],       R_f=L^(-K).

Choose `M^2=B(log L)^(1-a)+B log log L`, with a sufficiently large
fixed B. For small alpha, `log(C_1 M)=o(log L)` and alpha log L
tends to zero. After taking j to infinity at FIXED alpha and the
predeclared parameters, EPC3 therefore gives

    d>=c_K alpha log L,       kd>=c_K(log L)^(1-a).       (EPC8)

On the original CPB/GSM law, the integrated original error e_F is
O(alpha) and the box errors vanish in this order. EPC7 then gives

    E_(p,k)^fine
       <=C_p exp[-c_K p(log L)^(1-a)] ->0               (EPC9)

for every fixed p>0. Keeping the more precise expression retains
the prefactor `(log L)^(-p)` in the second term of EPC7. The
Gaussian tail is chosen small enough to obey the same exponential
bound, including this harmless extra logarithmic factor. There is
no hidden Gaussian prior change or field derivative in this proof.

At the initial coarse face, for either original bit,

    1-w_I<=k|F-I|.                                     (EPC10)

Thus each original compact color core loses at most k e_F mass
under its own weighted color. Since k alpha=(log L)^(-a) tends
to zero, both original positive cores retain structural mass.
A fixed nondegenerate coarse Gaussian consequently gives a
structural positive coarse entropy for every fixed p. This is
a face statement about the actual weighted measures; it does
not declare their later weights immutable.

## 4. What the frozen p-clock would still require

The fine face tends to zero, but its decay in EPC9 does not on
its own overcome the usual DFG lower comparison. If the full
current were only

    dE>=-p Gamma_* E/(T-s) ds + sources,

with fixed positive Gamma_*, its fine integrating factor at
`r_f=R_f^sigma` would be

    r_f^(-p Gamma_*)=exp[p Gamma_* sigma K log L].        (EPC11)

This grows faster than the negative exponent in EPC9 because
`(log L)^(1-a)=o(log L)`. Choosing a smaller fixed p multiplies
both exponents and does not change that comparison. Consequently
EPC9 plus a generic frozen clock is not a closing parameter choice.
The live source must provide a further signed gain, improve the
complete clock, or enter a different legitimate integration.

## 5. A one-time calibration of the rate

The preceding limitation is not merely a loose use of Holder.
Fix large z with alpha z small, set

    d=2alpha z,       t=alpha/d=1/(2z),
    h=(1-d)^(1/alpha),       R=exp(-z).

In one spatial coordinate use actual physical separation
`h_x=h^(1+sigma)` and common velocity zero. Put a mass-one
original-color-zero atom at x=0 with F=0, and a mass-t
original-color-one atom at x=h_x with F=1-d. Their original
field error is exactly t d=alpha. These assigned field values
have kinetic alpha-Holder seminorm one because `h^alpha=1-d`.
They extend to a bounded velocity-independent alpha-Holder field;
smooth approximations preserve the seminorm and the fixed-alpha
values up to an error tending to zero.

The phase Gaussian has position scale R^(1+sigma), and
`h/R<=exp(-z)` for these choices. Thus the two Gaussian components
overlap on a fixed fraction of their normalized output mass.
The weighted color-one mass from the rare atom is

    t(1-d)^k,

while weighted color zero has at least the mass-one atom.
On a fixed normalized Gaussian output box the two densities are
comparable to their respective masses times the same Gaussian
scale. Therefore

    E_(p,k)>=c_p t^p(1-d)^(kp)
       >=c_p z^(-p) exp[-4pk alpha z],                  (EPC12)

when d<=1/2. A remote pure original-color-one component can be
added to balance the two initial color masses; assign it F=1
at a fixed distance larger than one. It cannot decrease the
entropy because both density derivatives are nonnegative, and
it does not increase the original field error. Apply a common
normalization if a probability law is desired.

This calibration matches the exponential scale and rare-mass
factor in EPC7 up to constants. If k alpha tends to zero and
p is fixed, multiplication of EPC12 by a fixed positive
`exp(p Gamma_* sigma z)` diverges as z tends to infinity.
Thus no static fine-face estimate based only on the sharp
modulus and original one-time fidelity can uniformly beat that
clock in this schedule.

The example is deliberately only a one-time Gaussian calibration.
Its velocity-independent field has zero velocity curvature, but
it has not been realized over a fixed positive time interval
under a full lower-bounded stable row with a paid material
derivative. It therefore leaves the proposed native live-source
mechanism open. That mechanism is the exact next obligation.

Sources inspected: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
SFF27 v1 `320742338a112dfbad318460c9729acc6d46aacc`;
DFG28 v1 `6c45f5ef67f64b5b5614a29d4c998a536cff4dde`.
All parent posterior-pair and fine-face estimates above are derived
directly for the current proposed weights.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
