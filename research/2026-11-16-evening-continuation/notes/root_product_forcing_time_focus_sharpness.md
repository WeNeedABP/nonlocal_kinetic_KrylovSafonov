# Time-focused product forcing saturates the smooth-source block gain

Date: 2026-11-16 UTC. Author: `/root`.
Identifier: **PTS26**, version 1.
Status: complete analytic calibration; separate review requested.

This tests DPF26's conditional linear-map theorem at beta=1. Even with
one fixed smooth compact spatial probability and one fixed Student
velocity receiver, bounded even coefficient labels can saturate its
block power N^(-1/[2(1+sigma)]). Thus the stated hypotheses cannot give
a uniform larger spatial Sobolev exponent. This is not an evolved-law
counterexample and does not refute the kinetic Holder target.

## 1. Fixed product source and reference

Fix 0<sigma<2 and a0>0. Use the constant kinetic stable reference of
DPF26, with symbol -|zeta|^sigma and physical horizon (0,1). Its exact
projected collision Duhamel map is

    Fhat(t,k)=int_0^t exp[-a0 |k|^sigma h^(1+sigma)/(1+sigma)]
       int [cos(hkw)-1]
          int exp[-ikx-ihkv] a(s,x,v,w) mu(dx)eta(v)dv
                    nu_sigma(dw)ds,       h=t-s.             (PTS1)

Choose a nonnegative even smooth compact probability phi and set
mu(dx)=(phi*phi)(x)dx. Its density is fixed, smooth, compactly supported
and bounded. Its Fourier transform is |phihat(k)|^2>=0 and is strictly
positive near zero. In particular mu has a fixed beta=1 Frostman
constant, and every mass and carrier constant in DPF26 is independent
of N below.

Let eta(v)=c(1+v^2)^(-m), with any fixed m>1/2. It is a bounded
probability. Its Fourier transform is nonnegative everywhere, by the
positive Gaussian-mixture representation, and is continuous with
etahat(0)=1. The native receiver is one permitted choice of m.

The forcing is the SAME product measure B_s=mu tensor eta at every
physical source time s. Only the bounded coefficient label will vary.

## 2. A bounded label focuses separate source intervals

Let N tend to infinity and put

    b_N=N^(-sigma/(1+sigma)),
    J_N=floor(1/(8 b_N)),
    T_j=4j b_N,      I_j=[T_j-2b_N,T_j-b_N],
                         1<=j<=J_N.                         (PTS2)

For sufficiently large N these are disjoint source intervals in (0,1/2),
with J_N comparable to b_N^(-1). Also N b_N tends to infinity.
Define the real label, independent of the physical mark w, by

    a_N(s,x,v,w)=cos[Nx+N(T_j-s)v]  when s in I_j,
    a_N(s,x,v,w)=0                 otherwise.               (PTS3)

It is measurable, even in w, and |a_N|<=1. It depends on the source
time s and its prescribed block anchor T_j, not on the future output
time t in PTS1. Thus it satisfies DPF26's exact quantifiers. Time
discontinuities at block endpoints are permitted; no uniform time
derivative hypothesis occurs in DPF26.

For s in I_j, the inner Fourier numerator is exactly

    (1/2) muhat(k-N) etahat(kh-N(T_j-s))
       +(1/2) muhat(k+N) etahat(kh+N(T_j-s)).                 (PTS4)

Both terms are nonnegative real numbers. The full even mark integral
is exactly -|hk|^sigma. Consequently every source block contributes
with the same nonpositive sign to Fhat_N(t,k), and contributions of
other blocks cannot cancel a lower bound from a selected block.

The sign assertion uses the fixed nonnegative Fourier transforms of
mu and eta. No approximation, numerical cancellation test, physical
mark cutoff or spatial periodicity is needed.

## 3. Uniform lower bound near each time focus

Choose fixed positive c_x,c_t small enough that muhat>=c>0 on
[-c_x,c_x] and etahat>=c>0 on [-2c_t,2c_t]. For all sufficiently
large N, consider

    |k-N|<=c_x,        |t-T_j|<=c_t/(2N).                    (PTS5)

For s in I_j, the physical age h=t-s lies between b_N/2 and 3b_N.
The first velocity Fourier argument in PTS4 obeys

    kh-N(T_j-s)=N(t-T_j)+(k-N)h.

Its absolute value is at most c_t for large N, after decreasing c_t
or increasing the fixed lower bound on N. The first term of PTS4 is
therefore bounded below by a positive constant uniformly in s in I_j.
The second term remains nonnegative.

On the same set,

    exp[-a0 |k|^sigma h^(1+sigma)/(1+sigma)]>=c,
    |hk|^sigma>=c (N b_N)^sigma.

Integrate over I_j, of length b_N. Since

    N^sigma b_N^(1+sigma)=1,

the selected source block gives

    |Fhat_N(t,k)|>=c>0 whenever PTS5 holds.                 (PTS6)

The constant depends only on the fixed source, receiver, sigma and a0.
All focused time intervals are inside (0,1) and disjoint for large N.

## 4. Saturation and the precise excluded improvement

Their total time length is comparable to J_N/N, hence to

    (N b_N)^(-1)=N^(-1/(1+sigma)).

The frequency interval in PTS5 has fixed positive length. Plancherel
and PTS6 imply

    || 1_{|k-N|<=c_x} Fhat_N ||_(L2(t,k))
                       >=c N^(-1/[2(1+sigma)]).             (PTS7)

DPF26 with beta=1 has exactly this block decay power. Its upper bound
on the containing dyadic annulus is therefore saturated up to constants
by a family whose label bound, spatial Frostman constant, source mass,
receiver and physical horizon are all fixed.

In particular, for every alpha>1/[2(1+sigma)],

    ||F_N||_(L2_t H_x^alpha)
                   >=c N^(alpha-1/[2(1+sigma)]) ->infinity. (PTS8)

One can choose a dyadic annulus containing the whole unit-width interval
around N; its frequency parameter is comparable to N. Thus the small
choice of annulus endpoints has no effect on the conclusion.

The example does NOT decide whether the critical global Sobolev endpoint
alpha=1/[2(1+sigma)] is bounded. DPF26's strict exponent range follows
from summing its block estimates, whereas a possible endpoint square
function estimate would require a separate argument. PTS7 only rules
out a better uniform block power and PTS8 any larger Sobolev exponent.

## 5. Positive rows and exact mathematical scope

If desired, choose fixed 0<lambda<Lambda and replace a_N by the positive
row q_N=(lambda+Lambda)/2+(Lambda-lambda)a_N/2. It is independent of w,
original-even, and lies in the same fixed ellipticity interval for all N.
At frequencies in PTS5 the constant coefficient's contribution to PTS1
is also nonpositive, since muhat(k)etahat(hk)>=0. The lower bound persists
with a constant containing (Lambda-lambda)/2.

This does not make B_s the actual forward solution for q_N. It remains
the fixed literal forcing measure in a constant-reference Duhamel map.
No natural ground transform, actual coefficient-law closure, or native
small-error field is asserted. Even the positive-row version is a
linear-map sharpness calibration, not a counterexample to regularity
for solutions of the original equation.

Exact dependency read in full: DPF26 v1,
`native_product_forcing_kinetic_duhamel_projection_gain.md`,
blob `1edf8332b697796585f76f4aadda2016e786e186`.
PTS1 is its exact DPF4 formula. The time-focus construction, nonnegative
Fourier-source choice and matching lower bound are derived here.
