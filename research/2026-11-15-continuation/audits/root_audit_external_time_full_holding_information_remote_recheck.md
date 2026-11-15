# Scoped recheck of the full affine holding external-time channel

Date: 2026-11-15 UTC.
Reviewer: /root.
Source: HTI v1, exact Git blob
0b8044d177f4f4d61410c673bde3827a345b3464.
Verdict: NO GAP FOUND at the stated auxiliary-channel scope.

## Provenance and execution boundary

The reviewer proposed testing the whole waiting-age/physical-mark
transition and previously reconstructed HTI during this run. This is
therefore a disclosed collaborative check, not an independent-author
audit. After the execution environment became unavailable at the
observed 22:23:36 UTC, the author recovered HTI's exact bytes through
the GitHub connector; its returned hash matches the original local
hash. The reviewer read that complete remote blob again and wrote
THIS new audit. The earlier unpublished local audit text was not
recoverable from the reviewer's retained context. This file does not
claim to reproduce those earlier audit bytes.

## 1. Probability and exact joint output

The kernel is
K_t(ds,dw)=c(1-cos((y_0-tS+sH).w))
 exp(-c integral_0^s |y_0-tS+rH|^sigma dr) ds nu_sigma(dw).
Integrating the complete physical mark gives the actual affine
hazard times survival. Thus its total mass is one except at an
identically zero clock. The source explicitly handles the all-zero
case by a common no-event symbol; isolated exceptional t have zero
uniform-prior measure. No physical mark or waiting-time tail is
discarded. This is an auxiliary positive Fourier-expansion clock,
not an identification with the phase process's physical jump times.

## 2. Product domination includes the hazard

Put R=|y|+|H|^(1/(1+sigma)), a=y/R, b=H/R^(1+sigma),
and u=R^sigma s. The normalized pair satisfies
|a|+|b|^(1/(1+sigma))=1. Affine norm equivalence on [0,u]
gives J(u)>=c_sigma[u|a|^sigma+u^(1+sigma)|b|^sigma],
hence J(u)>=k_sigma u for u>=1.

The mark reference is
m_R=Z_sigma^(-1)R^(-sigma)min(R^2|w|^2,1)nu_sigma(dw).
Stable scaling makes it a probability. Multiplication by the
exponential waiting density cancels the R^sigma prefactors:
Q_R=(kappa/Z_sigma)exp(-kappa R^sigma s)
 min(R^2|w|^2,1)ds nu_sigma(dw).

The pointwise numerator bound
1-cos((a+ub).v)<=2(1+u)^2 min(|v|^2,1)
and kappa=c k_sigma/2 give a uniform likelihood K_t/Q_R<=C_0.
For u>=1 the remaining polynomial is dominated by exp(-kappa u);
for u<=1 all factors are bounded. This calculation is for the JOINT
waiting/mark law. It does not incorrectly infer independence of its
actual coordinates or omit the small-frequency hazard factor.

## 3. External-time common reference

The half-scale mixture Qstar=int_0^1 Q_[R(t)/2]dt is a probability.
When r/R is in [1/4,3/4], the explicit joint densities give
Q_r>=Q_R/16: both the waiting exponential and the radial numerator
have the required one-sided bounds. For each t and S!=0, a
one-sided interval of length delta_t=(1/2)min(1,R(t)/|S|)
fits inside [0,1]. Since R is |S|-Lipschitz, every scale on that
interval lies in [R(t)/2,3R(t)/2]. Consequently
K_t/Qstar<=32 C_0 max(1,|S|/R(t)).
The S=0 case has a fixed comparable scale directly.

Orthogonal projection on S bounds the remaining singularity by
max(1,|t-t_*|^(-q)). Its largest integral over a unit interval is
at most 2^q/(1-q), 0<q<1, also when the projected zero lies
outside the interval. Since int K_t=1, integrating the pointwise
likelihood to power r-1 proves the stated reference moment
(64C_0)^(r-1)/(2-r), 1<r<2.

## 4. Actual-mixture conversion

The use of AMI9 can also be checked directly. Write L_t=dK_t/dQstar
and barL=E_t L_t. For r=1/(2-p), interpolation in t gives
E_t L_t^p <= (E_t L_t^r)^(2-p) barL^(p-1).
Thus
int barL^(1-p) E_t L_t^p dQstar
 <= int(E_t L_t^r)^(2-p)dQstar
 <= (int E_t L_t^r dQstar)^(2-p).
Substitution yields
(64C_0)^(p-1)[(2-p)/(3-2p)]^(2-p), 1<p<3/2.
The exponent on barL cancels exactly; no reference denominator is
silently substituted for the actual mixture. The bound tends to
one at p=1, with logarithmic derivative log(64C_0)+1.

## 5. Input-dependent censoring

A retained measurable set E_t is not an ordinary common
data-processing map when it depends on t. HTI handles it explicitly:
K_t^E=1_(E_t)K_t+(1-K_t(E_t))delta_cemetery, and the reference is
(1/2)Qstar+(1/2)delta_cemetery. The retained likelihood is at most
twice the earlier one; the cemetery likelihood is at most two.
The same reference moment, enlarged by a structural constant,
and the same interpolation prove the result. No conditional
renormalization on the occurrence of an event is used.

An input-independent coarsening of physical marks is separately
covered by conditional Jensen. These are distinct arguments.

## 6. Scope retained

HTI requires an external-time prior uniform on an interval.
A prefix's true posterior need not have that property. The theorem
does not iterate itself under arbitrary posterior priors; AMI's
geometric-scale counterexample remains relevant to that shortcut.
WPI's later recorded reference cells provide a separate iteration,
and PTF adds a further physical-time recording construction.

The checked conclusion is a partition-invariant information estimate
for an exact positive affine channel. By itself it gives neither a
common-output spatial norm, colored-law overlap, nor the unrestricted
Hölder target. The full target remains unresolved.
