# Growing actual horizons: logarithmic native and entropy-width costs

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **HWI28**, version 1.
Status: exact auxiliary extension of the CPB/KPF/IWI parameter interface.
Independent audit requested. No signed-current slowdown or target closure.

## 1. The order of choices and the actual common law

Use CPB's actual common folded row, with its fixed structural bounds
lambda/2<=q<=Lambda+lambda/2, its original compact tagged initial law,
and the unchanged original bit. For each fixed alpha choose a finite
horizon H=H_alpha>=1 BEFORE choosing the classical approximation index j.
Construct on [0,H+1] if its stated future-buffer applications are needed.
Then remove all classical, source, box and true-overshoot errors at that
fixed alpha,H and on the full predeclared positive observation-floor
interval. No old-law estimate is transferred to a wide auxiliary row.

Set

    L_H=[1+log(2+H)](2+H)^(alpha/sigma),
    D_alpha(H)=alpha L_H.                            (HWI1)

AHB1.1--3.1 explicitly have constants independent of H and alpha.
Reconstructing CPB6--12 using that range estimate gives, whenever
D_alpha(H)<=1,

    sup_(t<=H) E|clip(W_j(t,Z_t))-I|
          + E int_0^H [A_W+|TW_j|]dt
                      <=C alpha L_H+o_j(1).         (HWI2)

Here the displayed occupation is pre-exit as in CPB; its continued
phase estimator has the additional actual exit probability, included
in o_j(1). The constants in the limiting part are structural and
independent of H. To check this assertion directly: the only growing
path estimate in CPB8 is E O_j<=C D_alpha(H); its selector error has
integral O(alpha^2) on every horizon; the remaining source term H h_j
and moment-times-cutoff terms vanish at the chosen fixed H. CPB9 is
pointwise with structural coefficients. CPB10 and the clipping argument
use D_alpha(H)^2<=D_alpha(H) in this stated regime.

Thus H may grow with alpha after the declared j limit. This uses the
ancient source availability; it does not infer a fixed-horizon native
field by concatenating independently chosen short-step Doob fields.

## 2. The same decoder with its actual growing fidelity constant

Use exactly KPF's physical same-time two-oblique observation kernel
K_h, h=exp(-sigma z), and the same sharp kinetic modulus. Its observation
noise has the KPF6 bound uniformly in the small first leg. No arbitrary
time-dependent output chart is substituted for this declared kernel.

For z>=z_0, alpha z<=c_f, the nearer-set decoder from KPF therefore has
conditional errors

    e_i(t,z)<=min(1,C L_H/z+C exp(-c z)),              (HWI3)
    int_(z_0)^Z e_i(t,z)dz<=C L_H,
                           Z<=c_f/alpha.            (HWI4)

The constants include the fixed lower original prior masses. HWI3 is
Markov's inequality at the same threshold b alpha z. HWI4 is literal
layer cake applied to the SAME native error variable, plus the stable
noise tail; it is not the integral of the cruder 1/z bound. All classical
errors are removed before this finite width family is used.

Take k=2q-1 fixed conditional copies of the entire original path law,
given that ONE bit. For q>=2, majority gives

    B_k(t,z)<=C_k min(1,(L_H/z)^q)+C_k exp(-c_k z).    (HWI5)

Its Shannon entropy S_k satisfies

    int_(h_0)^1 S_k(t,h) dh/h<=C_k L_H,
    h_0=exp(-sigma Z).                              (HWI6)

Indeed on z<=C L_H use S_k<=log2, which contributes O(L_H).
On the remaining tail combine S<=C B log(e/B) with HWI5 and substitute
s=z/L_H. The integral of s^(-q)(1+log s) is finite for q>1. The
exponential observation error also integrates. There is no L_H^q
loss in this width integral. The pointwise fine bound still has
(L_H/Z)^q, as displayed in HWI5.

The amplified selected-width bound likewise becomes

    int_(z_0)^Z z^(q-1) B_k(t,z)dz<=C_k L_H^q,        (HWI7)

by the same sup(z e_i)^(q-1) times layer-cake argument as KPF11.
The distinction between HWI6 and HWI7 is retained.

## 3. A scaled reference pays density tails only logarithmically in H

Let S_H=diag(H^(1+1/sigma)I_d,H^(1/sigma)I_d) and
Q_d=d(1+2/sigma). AHB2 gives

    sup_(t<=H) E |S_H^(-1) Z_t|^beta<=C,
                  0<beta<min(1,sigma).               (HWI8)

The position estimate follows from |X_t|<=|X_0|+H sup|V_t|;
no first velocity moment is used. The same moment remains bounded
after convolution by K_h for h<=1, and after taking a fixed number
k of conditional original copies. The unchanged prior lower bounds
pay the conditioning constants.

Choose one fixed positive probability density rho on R^(2dk), with
rho<=1 and log(1/rho(z))<=C(1+|z|^beta). Rescale it by the block
product of S_H:

    rho_H(y)=H^(-kQ_d) rho((S_H^(-1))^(tensor k)y).

For the actual smoothed parent density P of mass one, relative entropy
of P 1_(P<=1) with its own submass gives

    int_(P<=1) P log(1/P)
       <=int P log(1/rho_H)+1/e
       <=C_k[1+log H].                              (HWI9)

This is why substituting the unscaled polynomial moment into CSP6
would be unnecessarily expensive. No density lower bound is assumed.
The density UPPER ceiling remains independent of H:

    M_den=max(1,C_k h_0^(-kQ_d)),

because the fixed convolution kernel bounds the density of every
probability law, irrespective of its spatial spread.

## 4. The CSP repair and the actual time-measure mass

Use the same ONE delta and ONE M_den throughout the observation interval.
The proof of IWI5, now using HWI9, gives

    int |H_tilde_delta(P0,P1)-P h_binary(P1/P)|
       <=C_k delta[1+Z+log H] exp(C_k delta Z).       (HWI10)

For delta Z bounded, HWI6 consequently yields

    int_(h_0)^1 E_delta(t,h) dh/h
       <=C_k[L_H+delta Z(1+Z+log H)].                (HWI11)

Suppose the physical-time measure has total mass W_H and is one of
the deterministic positive weights permitted by KPF. Integrating
HWI11 gives its right side TIMES W_H. In particular plain dt on
[0,H] has W_H=H. Writing dt/H makes W_H=1 but also changes any
physical boundary-flux normalization in a later current argument;
that boundary factor is not supplied for free here.

The SKR relative source factor

    A=tau+epsilon B^(2d+sigma+1)+B^(-sigma)

therefore gives the rigorous one-sided accumulated source bound

    C_k W_H A [L_H+delta Z(1+Z+log H)].               (HWI12)

This retains the same true receiving gains/full-tail convention as
SKR and IWI. It is not absolute integration of each outer current.

## 5. Polynomial horizons and exact parameter consequences

For fixed r>0 take H=Z^r, Z->infinity, alpha Z<=c_f. Then
alpha log H->0 and

    L_H<=C_r(1+log Z),
    B_k(t,Z)<=C_(k,r)(log Z/Z)^q+Ce^(-cZ),           (HWI13)

and the width bound is

    C_(k,r)[log(e+Z)+delta Z^2].                     (HWI14)

For a time measure of bounded total mass and delta Z^2->0, choose
L=log(e+Z), B=L^b, epsilon=L^(-a), tau=L^(-c), now with

    b sigma>1, c>1, a>1+b(2d+sigma+1).

Then A L->0, so HWI12 vanishes. The dictionary count remains
O(Z L^(ad)) and its fixed-k factor radius has the same order as IWI.
A safe delta=Z^(-ell), ell>max(2,1+1/sigma), still pays its logarithmic
factors. The fine-face power of Z in KPF is unchanged; its extra
(log Z)^q can be paid by a strict polynomial exponent margin.

For UNNORMALIZED dt the extra H=Z^r must instead be paid. For example
one may choose B=Z^b, epsilon=Z^(-a), tau=Z^(-c), with

    b sigma>r, c>r, a>r+b(2d+sigma+1),

and strict gaps to absorb log Z. This restores a polynomial dictionary
cost O(Z^(1+ad)), not the nearly linear width cost. The safe density
exponent and the eventual fixed majority must then be chosen with
that actual larger rank. No claim is made that a later propagation
estimate can absorb the resulting change.

## 6. What this extension does and does not provide

The exact gain is the logarithmic dependence of native fidelity,
negative density entropy and width information on a polynomially
long actual horizon. It follows on the declared original CPB laws,
with all limits and physical-time masses explicit.

It does not establish a binary current, justify slowing a kinetic
copy, or create a signed potential. AHB7 already warns that dilating
the ancient sharp profile changes its unit-gap normalization by
alpha log(scale); that debit must be retained in any rescaled use.
No dilation was made in HWI1--14. If a later argument changes the
observation chart, rescales the initial phase population, or averages
its physical boundary flux, it must price those operations separately.

Sources: AHB, research/2026-10-30-window/current_ancient_horizon_curvature_budget.md,
blob 1f03dfed40ed048469ae409ca9921d6bc36be82c; CPB v2,
research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
blob 9c264371414cff9e6206dfe9c9abb6c36147c00d; KPF28 v1
ce168742b3c4957b4f800b1abd6619c019708412; IWI28 v1
a85ee7c7903344e3f16ec68e38a42dee0b4c24f0; CSP28 v2 and SKR28 v2
at the exact versions cited there.

Fixed deadline: 2026-11-18 04:39:15 UTC.
