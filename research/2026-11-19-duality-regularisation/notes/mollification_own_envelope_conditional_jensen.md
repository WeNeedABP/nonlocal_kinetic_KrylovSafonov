# A common actual row for separate own envelopes, with a quantitative conditional Jensen cost

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: auxiliary source/law construction; independent audit requested.
This is an envelope surrogate of the own-hinge problem. It does not
prove the original SHF32 same-history defect bound.

Inputs: fractional envelopes and legal smoothing at
`mollification_fractional_forecast_penalty.md`,
blob `8656e692efbd152d4abcb2d2dcd347924ab1819a`; their exact signed
receiving reserves at `mollification_signed_receiving_reserve.md`,
blob `774e33e3670ecbee2902ff20880690c24b0da0e0`; the actual finite-proposal
conditional-row construction in SHF32,
`research/2026-11-19-morning-continuation/notes/native_single_hinge_first_exit_forecast_source.md`,
blob `e2c12a59e6c07b3407c1b06bbd38066a7c866f74`.

## 1. Separate own fields and one physical forecast family

For i=0,1, let `0<=g_i<=1` have original full source

    (T+L_ki)g_i<=s

at all eligible contacts, with the same fixed original ellipticity
interval `[lambda,Lambda]`. Construct the SEPARATE envelopes

    U_i(t,y)=inf_(a,v) [g_i(t,a-c(t)v,v)
                    +|y-a|^2/(2delta)+b|v-v_i|^p],
    c(t)=T_*-t,        sigma<p<2,                     (J1)

and their output mollifications `V_i=U_i*rho_eta`. The penalty anchor
v_i is deterministic for each field. The source, true receivers,
all-contact source buffer and honest source stop are precisely those
of the cited notes. Each V_i lies in [0,1] and satisfies

    delta_(cw)^2 V_i<=2 A_Q(t)|w|^2,
    A_Q(t)=c(t)^2/(2delta).                          (J2)

The immutable birth label I and its alive record are retained only
for source accounting. The physical coefficient will be the SAME
forecast row for every label and every record, living or dead.

For a current joint marginal M_t, let rho_t be the conservative
forecast marginal, including dead records. Define

    a_i(t,y,w)=delta_(cw)^2 V_i(t,y),
    A_M(t,y,w)=E_M[alive a_I(t,Y,w)|Y=y],
    C_M(t,y,w)=E_M[alive |a_I(t,Y,w)||Y=y],
    H_M(t,y)=E_M[alive V_I(t,Y)|Y=y].                 (J3)

These conditional expectations are taken with respect to the actual
current marginal used to construct the row. A zero-density fiber may
be assigned any bounded representative; accepted proposal measures
are unaffected there.

## 2. The conditional curvature cancellation has a height bound

The exact extra cost from minimizing after label averaging is

    J_tag(t,y)=(Lambda/4) int [C_M-|A_M|]nu(dw).      (J4)

The same scalar identities used in SCM give, with `0<=P(alive|Y)<=1`,

    0<=C_M-|A_M|
          <=4 A_Q(t)|w|^2,
    C_M-|A_M|<=4 H_M(t,y).                          (J5)

For the first bound use
`E|a|-|Ea|=2(E a_+-(Ea)_+)` with the dead-record observable zero,
then (J2). For the second use the negative-part identity and
`(delta^2 V_i)_-<=2V_i`, which follows from V_i>=0.

The exact radial split at `|w|=sqrt(H_M/A_Q)` therefore yields

    J_tag(t,y)<=C_(d,sigma) Lambda A_Q(t)^(sigma/2)
                                        H_M(t,y)^(1-sigma/2).
                                                               (J6)

The zero A_Q or zero H_M cases have J_tag=0 and are interpreted
directly. All small and large marks are included. No modulus of
the original coefficients or Hessian of the original g_i appears.

This is not a small spatial-mollification error: it is the remaining
label cancellation at positive conditional height. Its coefficient
does not tend to zero with eta. The power of H_M is strictly between
zero and one for every order in (0,2).

## 3. A finite-annulus row gives an actual source law

Fix a symmetric annulus `C={rho<|w|<R}`. Put

    ell=lambda/2,    upper=Lambda+lambda/2,
    m=(Lambda+lambda)/2,
    r0(w)=min(|w|^kappa,1),       sigma<kappa<2,

and define on the annulus

    q_M=m-(Lambda/2) A_M/sqrt(A_M^2+eps^2 r0(w)^2).

On the COMPLETE complement of C set `q_M=upper`. This upper core
and upper outer tail are part of the actual coefficient, not an
unrecorded cutoff in the source equation.

At a fixed classical smooth stage, use the additive symmetric Levy
baseline whose mark coefficient is ell on C and upper off C. Add
finite proposals on C at rate `(upper-ell)nu(C)` with the displayed
accepted fraction. The observable alive a_I is bounded. The same
conditional Radon--Nikodym estimate as in SHF32 makes its accepted
proposal measure TV-Lipschitz in the current augmented marginal,
with a finite constant at these fixed rho,R,eps and smooth fields.
The positive finite-proposal renewal construction thus supplies the
actual self-consistent flow and its interlaced path law.

Once this flow is fixed, q(t,y,w) is deterministic and shared by all
records. Its forecast coordinate has the corresponding conservative
consistent Markov family, with the canonical physical kinetic lift.
The coefficient continues unchanged after source or height stops.
The stopping flags are calculated on actual paths before source
integration; no discontinuous hitting map is passed through a weak
limit. This is a fixed-annulus construction, not a claim of uniqueness
for every unregularized Borel martingale problem.

On C, the smoothed sign pays at most

    E_sign=(Lambda eps/4) int r0(w)nu(dw).             (J7)

Off C, comparison of the upper row with the exact minimizing row
costs at most `(Lambda/2) int (a_i)_+ nu`. By (J2), boundedness,
and averaging, this is bounded by

    E_cut(t)<=C_d Lambda [A_Q(t)rho^(2-sigma)/(2-sigma)
                                           +R^(-sigma)/sigma].
                                                               (J8)

Both errors can be made arbitrarily small after the metric and
observation horizon have been fixed. Every source application uses
the newly constructed actual row; no source is borrowed from an old
row or law.

## 4. The complete stopped source budget

For each i retain the nonnegative averaged original-curvature and
receiving reserves in the signed-reserve note. Call their sum Res_i,
including its displayed lambda coefficients. Also retain the actual
positive defect

    E_i(t,y)=(Lambda/2+lambda/8)int bar e_(i,w)nu(dw).

Here the bar is the specified output-mollifier contact average.
Its uniform upper bound is `C_(d,sigma,p)Lambda b^(sigma/p)`.
The spatial-mollification Jensen debit J_(i,eta) obeys SCM32, with
the declared beta and theta_0 from that source.

For the actual own stopping record tau, write

    y(t)=E V_I(t wedge tau,Y_(t wedge tau)).

Conditional averaging of the separate pointwise source inequalities,
then the actual stopped Dynkin identity, gives

    y(t)+E int_0^(t wedge tau) Res_I ds
     <=y(0)+(s+E_sign)t+int_0^t E_cut(s)ds
       +E int_0^(t wedge tau) E_I(s,Y_s)ds
       +E int_0^(t wedge tau) J_(I,eta)(s,Y_s)ds
       +int_0^t int J_tag(s,y)rho_s(dy)ds.            (J9)

The true stopped value and all original receivers remain present.
In particular, only the alive expectation enters the source terms,
whereas the conservative marginal rho enters the conditional row.

Concavity of `r -> r^(1-sigma/2)` and (J6) imply

    int J_tag(t,y)rho_t(dy)
       <=C_(d,sigma)Lambda A_Q(t)^(sigma/2)
                                             y(t)^(1-sigma/2).  (J10)

Indeed the live height expectation is at most y(t), because stopped
heights are nonnegative. The SCM output-mollification term likewise
has its existing bound by a constant times
`A_Q(t)^(sigma/2)eta^beta(y(t)+eta^2)^theta_0`.

## 5. The focus gives an explicit higher time power

Take `T_*=T`, observe through physical time T, and fix delta,p,b first.
Use the uniform positive-defect upper bound only for this display.
Ignoring no fixed source, set

    A=s+C_(d,sigma,p)Lambda b^(sigma/p)
          +E_sign+sup_(0<=t<=T) E_cut(t).

Because V_i<=1, the total output-mollification source is bounded by

    E_eta(T)<=C Lambda delta^(-sigma/2) eta^beta
                             (1+eta^2)^theta_0 T^(1+sigma).

Retain it by adding E_eta(T) to the affine birth/source term. After
that separately chosen error is made arbitrarily small, (J9)--(J10)
have the scalar form

    y(t)+paid reserves
       <=y(0)+A t+C delta^(-sigma/2)
                    int_0^t (T-s)^sigma y(s)^(1-sigma/2)ds.
                                                               (J11)

Bihari's elementary integral comparison gives

    sup_(0<=t<=T)y(t)+total paid reserves
       <=C_(d,sigma,lambda,Lambda)
                [y(0)+A T+E_eta(T)
                              +delta^(-1)T^(2+2/sigma)],  (J12)

with every eta correction retained before any limiting application.
To check the exponent, replace the affine birth/source term by
`B0=y(0)+A T+E_eta(T)`, raise the comparison to power sigma/2, and use
`int_0^T(T-s)^sigma ds=T^(1+sigma)/(1+sigma)`.
The resulting second term has power
`(T^(1+sigma))^(2/sigma)=T^(2+2/sigma)`.

All constants in this estimate retain their fixed p dependence in
the separate penalty source. The power `2+2/sigma` is an additional
explicit focus gain, not a claim that A vanishes. For the actual
bounded native capping in the fractional-envelope note,

                              s=A0/H,

after the prescribed inner classical limit. That term remains in
A T. Making the label cancellation quantitative has not removed the
original normalized barrier source or established contact fidelity.

## 6. Scope of the gain

SHF32 uses the ORIGINAL own hinges and leaves its conditional signed
curvature defect open. The present construction changes the observed
fields to the SEPARATE forecast envelopes. It pays their new penalty
source, output smoothing, label Jensen term, and true stopped values
on one actual common law. Therefore (J12) is not a bound for SHF32's
original D_one functional.

What it supplies is a concrete source budget for two own envelopes
under a shared forecast family, without assuming their curvatures
have matching signs. Its remaining use would be a comparison of the
resulting original contact populations, including their hidden
velocities, at a source margin consistent with A0/H and the selected
metric. Those are unchanged mathematical obligations.
