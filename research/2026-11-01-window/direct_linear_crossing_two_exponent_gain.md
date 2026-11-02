# Decoupling positive powers improves the linear crossing time modulus

Date: 2026-11-02. Author: `/root/direct_route`.
Status: proved consequence of LTM/NPT and AAP's uniform small-q cost;
independent audit requested. All hypotheses remain those of LTM.

## LTG1. Use one power for the patch and another for the tail

Fix NPT's a>0 with finite global tube power 1-a. Fix ONE positive
q_* in AAP's admissible small-power range, q_*<min(1,sigma), so that
the untruncated global tube power 1+q_* is finite. Let beta be the
buffered spatial PTC exponent. A separate arbitrarily small positive
q is used in LTM's first-hit argument on |Y|<=B.

For I of length h<=1, the exact estimates are

    E integral_I eta_delta(D)|Y|1_(|Y|<=B)dt
       <= C_(a,q) B^[a(q+beta)/(a+q)] h^[a beta/(a+q)],

    E integral_I eta_delta(D)|Y|1_(|Y|>B)dt
       <= C_(q_*) B^(-q_*).                                    (LTG1)

The first is the same interpolation as LTM; only the second uses a
different positive power. Setting B=h^(-kappa) and equating powers
gives

    kappa = a beta/[a(q+beta)+q_*(a+q)],
    theta(q,q_*)=a beta q_*/[a(q+beta)+q_*(a+q)].                 (LTG2)

As q decreases to zero, this increases to

    theta_* = beta q_*/(beta+q_*).                              (LTG3)

Hence EVERY fixed theta<theta_* is a valid full linear-tube and
expected rank-variation time exponent. In particular the achieved
exponent need not carry a small multiplicative factor a. The existence
of one negative power remains essential in this proof; it is not
removed by taking the limit in the formula.

## LTG2. Uniform AAP constants pay a logarithmic endpoint loss

AAP8 gives its conditional positive-power cost C/q uniformly for
0<q<=q_0 in ONE fixed row class. Tracking LTM's patch proof therefore
gives

    E integral_I eta_delta(D)|Y|^(1+q)1_(|Y|<=B)dt
                      <=(C/q) B^(q+beta)h^beta.                 (LTG4)

The relative moment and PTC constants here are uniform for small q:
one fixed moment q'<sigma dominates every q moment, and AAP's
transport scale and row window are fixed. Interpolating with NPT's
fixed bound C_a yields

    patch <= C_a^[q/(a+q)] (C/q)^[a/(a+q)]
                 B^[a(q+beta)/(a+q)] h^[beta a/(a+q)].           (LTG5)

Put L=log(e/h) and, for sufficiently small h, choose q=a/L<=q_0.
For 1<=B<=h^(-1), the B and h factors in (LTG5) differ from
B^beta h^beta by a bounded factor. Explicitly their ratio is

    B^[q(a-beta)/(a+q)] h^[-beta q/(a+q)],

whose logarithm is bounded above by |a-beta|+beta because
q/(a+q)=1/(L+1), log B<=log(1/h)<L. The constant factor in (LTG5)
is at most C_a' L. Thus

    patch <= C L B^beta h^beta.                                (LTG6)

For sufficiently small h choose

    B=(h^(-beta)/L)^[1/(beta+q_*)]>=1.

This B is at most h^(-1). Balancing (LTG6) with the tail in LTG1
gives the stronger explicit modulus

    sup_delta E integral_I eta_delta(D)|Y|dt
       <= C h^theta_* [log(e/h)]^[q_*/(beta+q_*)].               (LTG7)

The remaining compact range of h is absorbed into the constant by
the global linear trace estimate. Exactly the same outgoing-visit
and conditional BV arguments as in LTM give

    E[number of fixed-level meetings in I]
       + E TV(R;I)
       <= C h^theta_* [log(e/h)]^[q_*/(beta+q_*)],               (LTG8)

where the rank term uses level zero and constants may be enlarged
to state the two bounds together. Fixed levels stay in a compact
set, all intervals stay in the deterministic buffered strip, and
the same near-constant actual row hypotheses are retained.

## LTG3. Scope

The improvement is a quantitative time modulus for an already finite
actual crossing/rank-variation clock. It does not make that clock
absolutely continuous in time. It does not identify its velocity
representative with ordinary occupation, control a mixed graph/source
trace, or extend AAP/NPT to arbitrary ellipticity contrast.

## LTG4. The audited strict-contrast extension

The identical argument also applies under SCL1 and SCL8 in
`lower_activity_strict_contrast_linear_trace.md` (source blob
`3a5d3596c507e971aae4a8fac494ee7020d97021`):

    0<sigma<1,    lambda P_sigma-Lambda N_sigma>0.

SCL8 supplies one fixed negative crossing power 1-a. Its positive
potential before endpoint renormalization has multiplier M_*/q and
growth C(1+|Y|^q+|D|^(q/(1+sigma)))/q, uniformly for small positive q.
The same conditional first-hit proof therefore costs C(1+B^q)/q.
For the local-floor extension its global q-Holder bound in Y pays
the finite large-mark error by C/q times its q moment, independently
of D; one need not use a buffered logarithmic estimate at that
optional source. Thus LTG4's uniform positive-power input remains
valid in this strict-contrast class as well.

The all-meeting and rank passages are supplied by SCL's audited LPC
and BLT extensions. Accordingly LTG7--8 hold in this wider class,
with constants depending on its strict margin. Fixed projected scalar
traces inherit the same conclusion when the already audited projection
and finite-activity error hypotheses are used. The contrast equality
case is excluded, and no arbitrary-contrast claim is added.
