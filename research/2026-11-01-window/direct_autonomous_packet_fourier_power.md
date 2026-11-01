# A uniform spatial Fourier power for every autonomous packet

Date: 2026-11-01. Author: `/root/direct_route`.
Status: proved auxiliary upper bound; independent audit requested.
For the packet conclusion, the stronger exponent beta/(1+sigma)
is now proved and independently audited in
`direct_packet_positive_occupation_averaging.md` and its audit.
AFP1 remains a separate elementary actual-row constant-phase estimate.
This closes a pointwise Fourier-decay question for the whole autonomous
Fourier-TV class, but not its spatial L2 occupation question.

Inputs: the actual scalar-velocity projection concentration PTC, in the
form recorded as RTA1 in `root_temporal_resolvent_fourier_averaging.md`;
and the actual positive-majorant/survival representation in PPM/SRG.
Root RTA itself already implies a positive power by the monotonicity
argument below. The elementary scalar test here gives a stronger
exponent for this special non-oscillating temporal average.

## AFP1. An actual-row constant-time-phase average

Let (X,V) be any actual kinetic law in dimension d>=1, with X'=V,
no continuous velocity martingale, zero symmetric drift, and an
increment-even predictable row bounded above by
Lambda |w|^(-d-sigma), 0<sigma<2. On a fixed positive-time
interval [a,b], assume the paid projection concentration

    sup_z P(|n.V_t-z|<=r)<=C r^beta

for all unit n, a<=t<=b, 0<r<=1, with 0<beta<2. The full
stable lower-floor class supplies such a structural beta through
PTC; it may be reduced to lie below min(1,sigma).

Then, uniformly in unit n and k>=1,

    |integral_a^b E exp(i k n.X_t)dt|
                    <=C_(a,b) k^(-beta/(beta+1+sigma)). (AFP1)

This estimate concerns the constant temporal phase. It is not
a replacement for RTA's stronger uniformity over arbitrary
measurable temporal phases.

To prove it, set for 0<e<=1

    g_e(z)=z/(e^2+z^2),
    h_e(z)=e^2/(e^2+z^2),
    z g_e(z)=1-h_e(z).

One has ||g_e||_infinity<=C/e. Increment evenness and the
second-difference formula give uniformly in the actual row

    ||L_K[g_e(n.v)]||_infinity<=C e^(-1-sigma).     (AFP2)

Indeed |delta_w^2 g_e(n.v)| is at most
C min(e^(-3)|w|^2,e^(-1)); split the stable radial integral
at |w|=e. This proof needs only the actual upper bound and
does not freeze or differentiate the coefficient.

Apply the exact martingale formula to
exp(i k n.x)g_e(n.v). Its transport derivative is the bounded
function i k exp(i k n.x)[1-h_e(n.v)]. Consequently

    |integral_a^b E exp(i k n.X_t)dt|
      <=C k^(-1)[e^(-1)+(b-a)e^(-1-sigma)]
         +integral_a^b E h_e(n.V_t)dt.              (AFP3)

No spatial cutoff or velocity moment is needed: the test, its
transport derivative, and its collision generator are bounded;
the identity follows by the usual stopped martingale formula.

The scalar concentration bound gives

    E h_e(n.V_t)<=C e^beta.                         (AFP4)

For example split into |n.V|<=e, the dyadic annuli between e
and one, and the outside of one. The annular sum is bounded
by C e^beta sum_j 2^{j(beta-2)}, and the final part is at
most e^2. This uses beta<2 and is uniform in t and n.
Set e=k^(-1/(beta+1+sigma)) in AFP3. Its endpoint term is
no larger than the collision term for e<=1, proving AFP1.

## AFP2. Autonomy and positivity turn it into a pointwise bound

Now consider ANY autonomous packet coefficient satisfying the
PPM Fourier-variation hypothesis ||Gamma_w||_TV<=epsilon<a0,
with no condition on its spatial or velocity frequencies and
no mark calibration. Let F(t,xi,eta) be the actual positive
majorant characteristic started at the phase origin. Its
frequency representation is

    F(t,xi,eta)=P_(xi,eta)(survive the autonomous horizon t).

It is nonnegative and nonincreasing in t at each fixed
frequency. Applying AFP1 to this actual majorant law on
[h/2,h] gives, for every h>0,

    (h/2) F(h,k n,0)
       <=integral_(h/2)^h F(t,k n,0)dt
       <=C_h k^(-beta/(beta+1+sigma)).              (AFP5)

Every original initial-probability characteristic is dominated
in modulus by F, and F(t)<=F(h) for t>=h. Therefore

    sup_(t>=h) |E exp(i xi.X_t)|
       <=C_h (1+|xi|)^(-delta),
    delta=beta/(beta+1+sigma)>0.                    (AFP6)

The constants depend only on the packet's fixed ellipticity
bounds, d,sigma,h, and the paid PTC constants. They do not
depend on frequency support, Fourier moments, calibration,
lacunarity, or the initial phase law. The same ONE autonomous
majorant is used at all times; monotonicity would be invalid
for a time-dependent row tied to a focal terminal time.

## AFP3. Precise consequences and limits

AFP6 is an all-orders upper bound for arbitrary autonomous
Fourier-TV packets. It strengthens the qualitative Rajchman
observation in `direct_hps_autonomous_critical_ladder.md` and
is consistent with that note's autonomous exponent-loss lower
construction. Where the stronger HSG hypothesis applies, HSG
still supplies every spatial Fourier power.

The exponent is small and does not, in general, exceed d/2.
Thus neither spatial L2 density nor a uniform arbitrary-Borel
source-trace modulus is inferred. Singular spatial Rajchman
laws remain possible. Nor does this give a pointwise Fourier
power for general time-dependent packets: CCF supplies an
actual critically calibrated focal counterexample at one
terminal time. The unrestricted Holder target and the general
compatible-series spatial occupation gain remain open.
