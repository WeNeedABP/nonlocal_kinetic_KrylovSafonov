# A logarithmic positive-current bound from small actual color variance

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary estimate proved below; independent audit requested.
This gives a physical-time small-energy estimate when the initial color
is constant. It retains a positive copy-horizon cutoff and does not solve
the arbitrary mixed-initial-color or cutoff-limit problem.

Input: FHP `many_scale_full_horizon_passive_obstruction_20261026b.md`
(653720384456ed3692ba3bc63b8c25e5154eb595), especially its prior-uniform
centered Gaussian translation estimate. The original classical source /
martingale identity is used explicitly in CIC3, with its assumptions stated.

## CIC1. Exact positive bound by the PRE conditional color variance

Fix any probability prior of (Z,F), 0<=F<=1, an independent Gaussian
observation O=Z+G_C, and m(O)=E[F|O]. A passive current changes Z to
Z+J while retaining F. Its unconditional mixture first variation is

    T_q=E[2F(m(O+J)-m(O))-(m(O+J)^2-m(O)^2)].

Completing the square gives the EXACT identity

    T_q=E(F-m(O))^2-E(F-m(O+J))^2.                       (CIC1.1)

Thus, writing V_C=E Var(F|O),

    (T_q)_+<=V_C<=Var_P(F).                              (CIC1.2)

No independence between J and the hidden state/color is required. The
pre-posterior m is kept fixed in the endpoint loss, which is essential.
For odd uniformly Lipschitz current maps, FHP independently gives
|T_q|<=C min(1,q/A_h), with A_h the vertical copied Schur complement.
Combine the two bounds and integrate EVERY current size:

    integral_0^infinity nu(dq)(T_q)_+
       <=C integral_0^infinity q^(-1-alpha)
                           min(V_C,q/A_h)dq
       <=C A_h^(-alpha) V_C^(1-alpha).                   (CIC1.3)

At V_C=0 both sides are zero. The elementary split at q=A_h V_C proves
the last inequality because 0<alpha<1. The fixed positive amplitude
interval only changes constants.

## CIC2. Stable-copy averaging and finite horizon cutoffs

Since V_C<=Var_P(F), stable Schur scaling and its negative moments imply

    E_copy integral nu(dq)(T_q)_+
       <=C h^(-1) Var_P(F)^(1-alpha).                    (CIC2.1)

For every 0<h_0<H<infinity,

    E_copy integral_(h_0)^H dh integral nu(dq) integral da/a (T_q)_+
       <=C log(H/h_0) Var_P(F)^(1-alpha).                (CIC2.2)

The integrand is the positive part BEFORE copied-clock averaging, so this
also bounds the positive part of the averaged signed current. It controls
all current sizes, without a leverage threshold or a radial truncation.
The remaining logarithm is real: this is not a bound uniform as h_0->0.
The general-prior frozen examples have order-one variance and increasingly
small horizon cutoffs, and do not contradict (CIC2.2).

For a subprobability prior of mass m<=1, the current is homogeneous of
degree one. If c is any fixed color, set
D=integral |F-c|^2 dP. Applying (CIC2.2) to the normalized prior yields

    bound<=C log(H/h_0) m^alpha D^(1-alpha)
          <=C log(H/h_0) D^(1-alpha).                   (CIC2.3)

This form handles an alive killed-process prior without conditioning on
survival or introducing an inverse survival probability.

## CIC3. An actual stopped process with constant initial color

Let an actual process Z_r, stopped at tau<=T, and a bounded classical
observable F(r,Z_r) satisfy the original source martingale identity

    F(r wedge tau,Z_(r wedge tau))
       =c+M_r+integral_0^(r wedge tau) H_s ds,             (CIC3.1)

where c is deterministic, M is a square-integrable martingale, and

    E M_r^2=E integral_0^(r wedge tau) Gamma_K(F)(s,Z_s)ds.

This is the usual identity in the time orientation in which the solution
color is evaluated along the actual process; H is its corresponding
source. Assume |H_s|<=eta and retain the ORIGINAL energy

    E_original=E integral_0^tau Gamma_K(F)(s,Z_s)ds.

Then directly from (CIC3.1),

    E|F(r wedge tau,Z_(r wedge tau))-c|^2
       <=2 E_original+2 eta^2 r^2.                      (CIC3.2)

For the actual alive prior at time r the same upper bound holds for
D_r=E[1_(r<tau)|F(r,Z_r)-c|^2]. CIC2.3 and integration over physical
time consequently give

    integral_0^T dr E_copy integral_(h_0)^H dh
                    integral nu(dq) integral da/a (T_q(P_r,F_r))_+
       <=C T log(H/h_0)
                         (E_original+eta^2 T^2)^(1-alpha).             (CIC3.3)

All current q sizes are included and the full passive positive current
is bounded. If F is only localized, (CIC3.1) must include its actual exit
and cutoff source terms; this note does not remove them. A starting-point
prior automatically has deterministic initial color, as does any initial
law supported on one color level set. Mixed initial colors require adding
their initial variance and generally lose the small right side.

## CIC4. Precise use and limitation

CIC3 proves a genuine small-original-energy/source payment on any fixed
positive copy-horizon range for an actual process started with constant
color. It is not a generic frozen-prior bound. A choice h_0 depending on
the energy may keep the logarithm affordable, but reconciling that choice
with the original common spatial observation and receiver comparison is
an additional unproved step. The omitted interval (0,h_0), initial mixed
colors, and genuine local exit terms remain outstanding. No unrestricted
Holder conclusion is claimed.
