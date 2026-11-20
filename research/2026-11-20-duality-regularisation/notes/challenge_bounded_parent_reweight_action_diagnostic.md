# Bounded common-parent reweighting can create a finite Gaussian action

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **BPR34**.
Status: exact functional counterdiagnostic to a proposed carrier
comparison. It is NOT a counterexample to the kinetic Holder target,
nor a claim that a native source-weighted transfer is impossible.

## 1. The proposed inequality and its failure

For FCH34's full finite common-Gaussian action A_G, a tempting
source-transfer assertion is

    A_G(h mu)<=C_(p,C) A_G(mu),    1<=h<=C.          (BPR1)

This is false in general, even with positive bounded heights, a
strictly positive Gaussian observation, and a fixed Gaussian
velocity channel. The failure is in the finite channel gap C_G,
not in the height Bregman B_G: the latter will be zero on both sides
of the example.

The mechanism is elementary. A product parent makes the observed
colour likelihood independent of velocity. A bounded COMMON parent
weight can correlate position and velocity, creating extra colour
information in velocity. Common velocity heat then destroys that
new information and produces a positive Hellinger gain. Bounded
Radon--Nikodym ratios alone do not preserve zero finite action.

## 2. Explicit two-by-two parent and bounded fields

Take one position and one velocity coordinate. Let

    mu=(1/2)(delta_(-1)+delta_(+1))_x
             tensor (1/2)(delta_(-1)+delta_(+1))_v.

Fix p>0 and U_*>1. Choose smooth positive heights u_i(x,v)=u_i(x),
independent of velocity, with values

    u_0(-1)=1, u_0(+1)=U_*,
    u_1(-1)=U_*, u_1(+1)=1,
    1<=u_i(x)<=U_* everywhere.                      (BPR2)

For example interpolate the two endpoint values by a fixed bounded
smooth cutoff. Write ell=U_*^(-p), so 0<ell<1.
Use the product Gaussian observer with actual variances s_x,s_v>0,

    K(y_x,y_v)=gamma_(s_x)(y_x)gamma_(s_v)(y_v).

The physical common channel G is a velocity translation by an
independent N(0,q) increment, q>0. Since the heights do not depend
on velocity, G u_i=u_i exactly and the signed height mean D_G and
height Bregman B_G are both zero, for every parent used below.

Define

    k_-(x)=gamma_(s_x)(x+1), k_+(x)=gamma_(s_x)(x-1),
    l_-(v)=gamma_(s_v)(v+1), l_+(v)=gamma_(s_v)(v-1),
    B(v)=l_-+l_+, D(v)=l_+-l_-,
    A_0(x)=k_-+ell k_+, A_1(x)=ell k_-+k_+.

For the unweighted parent,

    a_i(x,v)=A_i(x)B(v)/4.                           (BPR3)

Common velocity convolution only changes B to P_q B, keeping its
mass two. Therefore H(P_q a0,P_q a1)=H(a0,a1), and

    A_G(mu)=0.                                      (BPR4)

## 3. One bounded common weight creates a strictly positive action

Fix 0<epsilon<1. At the four incoming atoms (r,s), r,s in {-1,1},
first put h_0(r,s)=1+epsilon r s. The rescaled weight

    h=h_0/(1-epsilon)

satisfies 1<=h<=(1+epsilon)/(1-epsilon). The harmless constant
rescaling only multiplies every entropy/action below by the same
positive number. It therefore suffices to compute with h_0.

Put

    C_0(x)=-k_-+ell k_+,
    C_1(x)=-ell k_-+k_+.

The observed reweighted populations are exactly

    a_i^(h_0)(x,v)
           =[A_i(x)B(v)+epsilon C_i(x)D(v)]/4.      (BPR5)

All densities are positive. Since

    t(v)=D(v)/B(v)=tanh(v/s_v),
    t'(v)>0,
    C_1 A_0-C_0 A_1
          =2(1-ell^2)k_-k_+>0,                     (BPR6)

the ratio

    a_1^(h_0)/a_0^(h_0)
         =[A_1+epsilon C_1 t]/[A_0+epsilon C_0 t]

has strictly positive velocity derivative at every finite x,v.
After any additional finite Gaussian velocity heat l>=0, the same
formulas hold with s_v replaced by s_v+l. Thus its Hellinger
velocity Fisher is strictly positive throughout any finite positive
heat interval.

The exact Gaussian heat identity, with ACTUAL covariance parameter
l, consequently gives

    H(P_q a_0^(h_0),P_q a_1^(h_0))
                          -H(a_0^(h_0),a_1^(h_0))
      =(1/8)int_0^q int sqrt(a_(0,l) a_(1,l))
              |partial_v log(a_(1,l)/a_(0,l))|^2 dy dl
      >0.                                           (BPR7)

All pairings are finite: these are finite positive Gaussian mixtures
with likelihood ratios uniformly bounded by U_*^p. Since the true
physical receiver heights are unchanged by G, the actual FCH action
is exactly this gain. Hence

    A_G(h mu)>0,     A_G(mu)=0.                     (BPR8)

No finite C_(p,C) can satisfy BPR1. This remains a counterexample
for arbitrarily small positive p and any prescribed C>1, by choosing
epsilon accordingly. It is not cured merely by bounding the cap.

## 4. Consequence for current source transfers

A common incoming row tag h may carry useful additional native
structure. Such structure could still support a source-paid
comparison, or a comparison with an extra explicit defect term.
What BPR8 excludes is the unqualified use of bounded parent
Radon--Nikodym ratios to transfer the COMPLETE finite Gaussian
action without a new term.

This example uses convenient bounded height fields, not a sharp
native classical failure family with its full physical transport
and source bounds. It therefore invalidates the generic action
inequality, not the desired theorem or a future argument that pays
the actual height/transport cost. The finite height-only Bregman
comparisons and the exact CTA heat-gain estimate on a fixed parent
remain unaffected.
