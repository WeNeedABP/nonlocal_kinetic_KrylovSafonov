# One Fourier writing interaction cannot create singular spatial occupation

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new analytic lemma, author reconstructed; independent audit
requested. This is a finite-order statement, not a theorem for the full
resolvent or the unrestricted kernel class.

Source: BCS2 of `trace_bounded_copy_spectrum_uniform_occupation.md`,
`9787c61555d466c8384379df896b0bb8ee569412`, for the exact complex
Fourier Duhamel convention and its absolute contraction. No sparse
spatial support or bounded digit degree is assumed below.

## ODP1. Arbitrary spatial and velocity Fourier packets

Fix d>=1, 0<sigma<2, a0>epsilon>0, and the isotropic measure
nu(dw)=|w|^(-d-sigma)dw. Assume that one actual coefficient is

    k(t,z,w)=a0+int exp(i(n.x+m.v))Gamma_(t,w)(dn dm),
    ||Gamma_(t,w)||_TV<=epsilon,

with joint measurability, reality and mark evenness as in BCS.
The Fourier measure can have arbitrary support in R^(2d), including
dense packets and arbitrary dependence on time and on the mark.
Put q=epsilon/a0<1 and p=1+sigma. For an arbitrary initial phase
probability let f0 be its characteristic function, and define

    F0(t,xi,eta)=exp[-a0 c_(d,sigma)
                         int_0^t |eta+r xi|^sigma dr]
                                      f0(xi,eta+t xi).

Let T be the exact Duhamel operator, with the positive-characteristic
convention,

    (TF)(t,xi,eta)=int_0^t P(s,t;xi,eta)
       int (1-cos((eta+(t-s)xi).w))nu(dw)
       int F(s,xi+n,eta+(t-s)xi+m)Gamma_(s,w)(dn dm)ds,

where P is the free damping from time s to t. Its supremum norm is
at most q. In particular an existing actual characteristic is

    f=sum_(r>=0)(-T)^r F0,

with a uniformly bounded geometric tail. Actual existence can be
obtained by the same mark/frequency truncation construction as BCS3;
no bounded-word restriction is used in that construction.

For every buffered time interval J=[a,b] with 0<a<b<infinity,

    int_J int_(R^d) |F0(t,xi,0)|^2 dxi dt<=C,
    int_J int_(R^d) |(TF0)(t,xi,0)|^2 dxi dt<=C q epsilon. (ODP1.1)

Constants depend on a,b,d,sigma,a0 but not on any packet frequencies,
packet sizes, mark supports, clock resets, or the initial probability.
Thus the inverse Fourier transforms of both the free term and the
first signed correction have spatial L2 representatives in spacetime.
They are not asserted to be positive measures individually.

## ODP2. The free positive-time coercivity

For each s in [a/2,b], homogeneity and compactness on the unit sphere
give one c>0 such that, for all A,B in R^d,

    int_0^s |A+u B|^sigma du>=c(|A|^sigma+|B|^sigma).     (ODP2.1)

An affine vector function cannot vanish almost everywhere unless
A=B=0. This proves the positive minimum, without convexity of
|.|^sigma when sigma<1. Upper and lower bounds on s make the
constant uniform. Also the free terminal spatial damping is

    P(s,t;xi,0)=exp[-c0 (t-s)^p |xi|^sigma],
    c0=a0 c_(d,sigma)/p.

The free bound in ODP1.1 follows immediately from t>=a and |f0|<=1.

## ODP3. Jensen pays the complete first-interaction measure

For fixed (t,xi), replace Gamma by its variation to obtain a positive
measure on (s,w,n,m). Its total mass is at most q, by the exact free
hazard identity used in BCS2. Cauchy--Schwarz against that measure
therefore gives

    |TF0(t,xi,0)|^2
       <=q int_0^t P(s,t;xi,0) int nu(dw)(1-cos(h xi.w))
          int |F0(s,xi+n,h xi+m)|^2 |Gamma_(s,w)|(dn dm)ds,
    h=t-s.                                               (ODP3.1)

All terms on the right are nonnegative. Tonelli permits every
subsequent change in integration order, even before finiteness is
proved. The absolute initial characteristic has already been paid
by one. It is not replaced by a Haar Kronecker delta.

The portion with s<a/2 has h>=a/2 when t in J. Drop F0 and use

    1-cos(h xi.w)<=C_b min(|xi|^2|w|^2,1),
    P(s,t;xi,0)<=exp(-c_a |xi|^sigma).

After integration in xi and h this is bounded by
C min(|w|^2,1), uniformly in (n,m). That weight is nu-integrable.

It remains to estimate s>=a/2. By ODP2.1 and |f0|<=1, the inner
time/frequency integral for a fixed (s,w,n,m) is bounded by a
constant times

    I(w;n,m)=int_0^b dh int_(R^d) dxi
       exp{-c[h^p|xi|^sigma+|xi+n|^sigma+|h xi+m|^sigma]}
                                min(h^2|xi|^2|w|^2,1).  (ODP3.2)

We now prove a uniform bound on this integral. The coefficient
measure may depend arbitrarily on s and w; only its total variation
will be used after that bound has been established.

## ODP4. Transverse visibility gives the extra mark power

The contribution of |xi|<=1 to ODP3.2 is at most
C min(|w|^2,1). On |xi|>1 write R=|xi|, e=xi/R and y=hR, so
dh=dy/R. The free-after-interaction exponent becomes

    h^p |xi|^sigma=y^p/R,

because p-sigma=1. For every vector m,

    int_(R) exp[-c|y e+m|^sigma]dy<=C_(d,sigma,c).       (ODP4.1)

Indeed |y e+m|>=|y+e.m|, and the one-dimensional exponential is
integrable uniformly in its translate. Extending y>=0 to all real
y only increases the bound. Therefore the y integral in ODP3.2
is at most

    C sup_(y>=0) exp[-c y^p/R] min(y^2|w|^2,1)
                         <=C min(|w|^2 R^(2/p),1).      (ODP4.2)

For the final inequality, when |w| R^(1/p)<=1, use
y=R^(1/p)z and sup z^2 exp(-c z^p)<infinity. In the opposite
case simply use the bound one.

Consequently

    I(w;n,m)<=C min(|w|^2,1)
        +C int_(|xi|>1) exp[-c|xi+n|^sigma]
                         R^(-1)min(|w|^2R^(2/p),1)dxi.

The translated exponential has uniformly bounded integral in R^d.
For 0<|w|<=1 a direct maximization in R>=1 gives

    sup R^(-1)min(|w|^2 R^(2/p),1)
                                <=|w|^min(p,2).        (ODP4.3)

If p<=2 the maximum occurs at the matching scale R=|w|^(-p).
If p>=2 the low-R endpoint is larger, giving |w|^2. For |w|>=1
the same supremum is at most one. Thus, uniformly in arbitrary
spatial and velocity packet frequencies,

    I(w;n,m)<=C min(|w|^min(1+sigma,2),1).              (ODP4.4)

This is a real transverse-time gain. It comes from dh=dy/|xi|,
not from phase orthogonality, periodicity, a sparse mode count, or
a claim that the underlying actual phase measure has a density.

The weight is integrable against the full stable measure in EVERY
dimension, since in radial variables its small-radius integral is

    C int_0^1 r^(min(1+sigma,2)-sigma-1)dr<infinity.

For sigma<=1 the exponent is zero; for sigma>=1 it is 1-sigma>-1.
The large-radius stable mass is finite. This includes sigma=1
without a logarithmic loss.

## ODP5. Finish the first-order estimate and retain its limitation

Integrate ODP3.1 over t in J and all real xi. For each s,w use
ODP4.4, or the earlier s<a/2 estimate, uniformly in n,m. Then use
||Gamma_(s,w)||_TV<=epsilon and integrate s over [0,b]. The finite
mark integral proves the second estimate in ODP1.1. No hidden
dependence on the support or complexity of Gamma remains.

This rules out a singular spatial occupation produced by the free
term plus only one writing interaction, even for dense Fourier
packets at arbitrary radial scales. It improves the elementary
one-mode duty-cycle estimate by paying the ENTIRE packet measure.

It does NOT justify summing the full Neumann series in spatial L2.
The contraction ||T||_(infinity->infinity)<=q controls characteristic
functions, not the inverse-Fourier L2 norm. The next term TF1 lacks
the free-before-interaction damping used in ODP2, and its intermediate
velocity frequency can be arbitrarily large after a coefficient shift.
Thus simply repeating ODP4 on TF1 would be invalid.

A concrete next obligation is to bound the spatial occupation norms
of T^r F0 with sufficient growth control in r, retaining all velocity-
frequency amplification and repeated shifts. A coefficient that evades
the sparse-spectrum theorem must exploit such repeated interactions,
or leave the per-mark absolute Fourier budget itself. No classical
counterexample or unrestricted closure is inferred from this lemma.
