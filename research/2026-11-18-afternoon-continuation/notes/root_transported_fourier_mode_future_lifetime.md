# TFG30 — Exact future growth of a transported spatial mode

Date: 2026-11-18. Status: exact auxiliary calibration, not a new
target-scope theorem and not a counterexample to the target.

This calculation isolates the future-strip obstruction missing from
a single-time spatial-stripe test such as FOS30. It uses a constant
admissible row, so it does not resolve the variable-row problem.

## 1. One exact full-stable classical mode

In one velocity dimension put
L_sigma h(v)=(1/2) integral delta_w^2 h(v) |w|^(-1-sigma) dw,
0<sigma<2, and
c_sigma=integral (1-cos w)|w|^(-1-sigma)dw>0.
Thus L_sigma cos(kv)=-c_sigma |k|^sigma cos(kv).

Use the running orientation T U+a_0 L_sigma U=0, where
T=partial_t+v partial_x and a_0 is a fixed positive constant.
This is the backward running orientation used in the sharp-family
research ledger; no forward/backward sign is being changed inside
the calculation.

For N>0 and A_0>0 define
  phi(t,x,v)=N(x-tv),
  A(t)=A_0 exp[a_0 c_sigma N^sigma t^(1+sigma)/(1+sigma)],
  U(t,x,v)=1/2+A(t) cos(phi(t,x,v)).
Then T phi=0 and
  L_sigma U=-c_sigma (Nt)^sigma A(t) cos(phi).
The ordinary amplitude equation
  A'(t)=a_0 c_sigma (Nt)^sigma A(t)
therefore proves the displayed PDE exactly for every t>=0.
All stable marks are included. The function is bounded in phase on
each fixed finite time interval and is classical in the material and
velocity senses needed in this calculation.

At t=0, U is independent of velocity. Both L_sigma U and T U vanish
there. Thus its entire initial spatial oscillation is invisible to
the instantaneous velocity curvature and material equation. The
future equation nevertheless has a strictly growing amplitude.

## 2. Compatibility with an initial small-exponent upper modulus

Let
  A_0=1/2-G alpha,  G>=1+log(CN+1),
  0<alpha<min(1,1/(4G)).
At t=0 the values lie in [G alpha,1-G alpha]. For the same-time
kinetic gauge
  d(z,z')=max(|v-v'|,|x-x'|^(1/(1+sigma))),
the elementary bounds
  |U(0,z)-U(0,z')| <= min(1-2G alpha, C N d(z,z'))
for d<=1 imply a global Holder upper modulus at exponent alpha
with constant one, after the fixed C is enlarged in G.

Indeed min(A,Lr)<=A^(1-alpha)L^alpha r^alpha, and
(1-alpha)log(1-2G alpha)+alpha log L<=0 for sufficiently
small alpha with N and G fixed. At d>=1 use the oscillation bound.
This is an upper modulus, not exact saturation at specified anchors.

## 3. Exact lifetime under the sharp near-bit range envelope

Suppose in addition that, throughout [0,T], the two fixed compact
phase points (x,v)=(0,0) and (pi/N,0) obey
  -C_T alpha <= U(t,x,v) <= 1+C_T alpha,
where C_T is fixed independently of alpha and N.
Take N>=pi so these points lie in one fixed spatial compact.

At those points the values are 1/2+A(t) and 1/2-A(t). Hence a
necessary condition for the range envelope is
  A(t)<=1/2+C_T alpha.
The exact amplitude formula gives the necessary bound
  t^(1+sigma)
  <= (1+sigma)/(a_0 c_sigma N^sigma)
       log[(1/2+C_T alpha)/(1/2-G alpha)].

For alpha<=1/(4G), log(1+x)<=x therefore yields
  t <= [4(1+sigma)(C_T+G)alpha/
                    (a_0 c_sigma N^sigma)]^(1/(1+sigma)).

For each fixed nonzero N and fixed future strip T>0, this permitted
lifetime tends to zero as alpha tends to zero. The constant C_T may
depend on that already fixed strip (as the inherited near-bit
envelope does); it cannot absorb an exponential amplitude growth
independent of alpha.

Writing the stripe width as epsilon=N^(-1), the scale is
  alpha^(1/(1+sigma))
  epsilon^(sigma/(1+sigma))
  (C_T+G)^(1/(1+sigma)).
A static time jet gives no such lifetime estimate by itself.

## 4. Exact research consequence

This explicit mode verifies a concrete mechanism by which a large
spatial separation of labels can satisfy every instantaneous
velocity test at its initial time yet fail the near-bit range
condition on any fixed future strip. It is consistent with the
known regularity of the constant-coefficient equation.

The calculation does NOT show that FOS30 must evolve by this mode,
that its general selected rows have this amplitude equation, or
that every negative moderate-risk snapshot has this lifetime.
Proving an actual-law counterpart for general fields is precisely
the missing transport/curvature step. One may not evaluate the
material derivative at independently copied receivers to obtain it.

Related exact sources:
- FOS30 v2: 351964023851c6467663191f91c52c91f5a537a5.
- OMC30 conditional actual-time gate:
  60c6a006114ce2baba946160c0ee4ba83b4ed126.
- AHB full future near-bit envelope:
  1f03dfed40ed048469ae409ca9921d6bc36be82c.

The exact unrestricted target remains open.
