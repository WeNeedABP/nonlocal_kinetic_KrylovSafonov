# Native fold coercivity of a fixed tangent and the residual live square

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **NFT28**, version 1.
Status: two exact auxiliary calculations. The first is conditional on
the stated native pointwise clocks; the second is finite-dimensional
algebra. Neither pays the shifted observation commutators.

## 1. A fixed conditional tangent can have favorable native drift

Let F be a bounded classical live field with 0<=F<=1, let
`H(F)=min(F,1-F)`, and use one actual full even kinetic row q.
Write

    b_F=(T+L_q)F,       b_H=(T+L_q)H(F),
    Gamma_F=integral q [F(z+w)-F(z)]^2 nu(dw).

Interpret b_H with its complete concavity compensator when the fold
is not classically smooth. Suppose, at the actual point under
consideration, a nonnegative clock A_F and error e obey

    |b_F|<=C_0 A_F+e,
    b_H<=-c_0 A_F+e,       c_0>0.                       (NFT1)

These are the type of estimates supplied by the raw CPB fold before
its true exit. Applying the lemma to a clipped or stopped field
still requires that field's literal version of NFT1; raw and clipped
clocks are not identified here.

Fix numerical output parameters 0<=u<=1, V>0, m>0, a>0 and
0<p<=1/2. Put

    beta=p V^(p-1),       A=a p m^(p-1),
    L(f)=constant+beta(f-u)^2-A H(f).                    (NFT2)

Here u,V,m and the constant are held FIXED while the physical
generator acts on F. The exact product/chain formula gives

    (T+L_q)L(F)
       =2 beta(F-u)b_F+beta Gamma_F-A b_H
       >=(c_0 A-2C_0 beta)A_F+beta Gamma_F
                                      -(2beta+A)e.     (NFT3)

The equality includes every mark and its true receiving F value.
The inequality uses |F-u|<=1 and NFT1. A nonnegative extra fold
local-time term, if present, is favorable after multiplication by
-A and is retained in the same inequality.

For the proposed variance-minus-fold correction

    P[V^p-a m^p],

NFT2 is precisely its first variation at an original label f,
up to the constant independent of f, where V is the conditional
variance and m is the conditional mean of H. On the pointwise
positive region `V^p>=a m^p`,

    A/beta=a(V/m)^(1-p)>=a^(1/p).                       (NFT4)

In particular, with a=d^(-p), this ratio is at least 1/d.
If `d<=c_0/(4C_0)`, NFT3 retains at least
`(c_0 A/2)A_F+beta Gamma_F` before its stated source error.
Thus it is unnecessarily wasteful to bound both native drift
pieces absolutely in this positive region: the fold contribution
has the favorable sign and can dominate the variance tangent's
drift coefficient.

This is not yet an entropy current theorem. In a Gaussian
observation, the output coefficients in NFT2 are integrated against
the kernel, and the physical jump also shifts that kernel. The
resulting commutators contain their actual receiving values. NFT3
only controls the part where the coefficients are held fixed.
Restricting to the positive region or taking a positive part of
the correction also creates an observation boundary/curvature term;
no favorable sign for that additional term is asserted.

## 2. Exact minimization of the compensated variance tangent

At two observations s and r, let the unregularized variance-power
tangent losses be

    ell_i(f)=c_i+beta_i(f-u_i)^2,
    c_i=(1-p)V_i^p,       beta_i=p V_i^(p-1),
    V_i>0, 0<p<=1/2, i in {s,r}.                         (NFT5)

For a sender value f and a freely varied receiving value g define
the compensated mark expression

    Q(f,g)=ell_r(g)-ell_s(f)-(g-f)ell_s'(f).             (NFT6)

This is the exact label-square expression remaining after combining
the frozen term and the live mixed/bracket terms in GMC21, with
the signed semimartingale drift kept separately.

The coefficient beta_r is positive, and direct minimization gives

    g_min=u_r+(beta_s/beta_r)(f-u_s),                    (NFT7)
    min_g Q(f,g)=c_r-c_s
       +(beta_s-beta_s^2/beta_r)(f-u_s)^2
                       -2beta_s(f-u_s)(u_r-u_s).        (NFT8)

Now average f under any sender probability law with mean u_s and
variance V_s. The mean-shift term cancels exactly. With
`rho=V_r/V_s`, the resulting minimum is

    V_s^p J_p(rho),
    J_p(rho)=(1-p)rho^p-p rho^(1-p)-1+2p.              (NFT9)

At p=1/2 this expression is identically zero. For 0<p<1/2 it is
strictly negative whenever rho differs from one. Indeed

    J_p(1)=0,
    J_p'(rho)=p(1-p)[rho^(p-1)-rho^(-p)]

is positive for rho<1 and negative for rho>1. Its exact local
expansion is

    J_p(rho)=-(p(1-p)(1-2p)/2)(rho-1)^2
                                      +o((rho-1)^2).   (NFT10)

For rho tending to infinity its leading adverse term is
`-p rho^(1-p)`. Thus a complete square which discards every
variance-ratio remainder is false for p<1/2, even when the
posterior mean shift has canceled.

The local negativity is not an artifact of allowing huge labels.
Choose u_s=u_r=1/2, a two-point sender law at
`1/2+-sqrt(V_s)`, sufficiently small V_s, and rho sufficiently
close to one. Both sender values and both minimizers in NFT7 then
lie strictly in [0,1]. This is an admissible bounded-label
finite-dimensional test. It is not a construction of an entire
coupled physical/observation population with freely prescribed
receiver variance, nor a native time-strip counterexample.

## 3. Exact next obligation

NFT3 identifies a favorable use of the same native fold clock in
the proposed correction. NFT9 identifies the variance-ratio term
left by an unrestricted live-label square completion. A successful
full Gaussian estimate must retain both the real receiving
coefficients and the actual relation between sender and receiver
conditional moment matrices. Native full-time transport/collision
constraints may impose further restrictions; neither calculation
replaces their proof.

Sources read: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
CTP `683475ca7ed9fd1d5e7433afd457e4116e866789`;
GMC28 v1 `84384f4090d427bf3c7e03e29db0a94ea8959f01`;
VPC `47870297bb9c6b4cdad701c096a51fc21c54a9dc`.
The correction was proposed by `/root`; the fixed-tangent and exact
scalar minimization calculations above were derived here.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
