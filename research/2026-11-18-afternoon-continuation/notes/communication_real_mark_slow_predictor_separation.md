# RSP30 — Actual marked separation from a slow target-time predictor

Date: 2026-11-18. Version 3. Author: `/root/communication`, following the
target-time projection observation independently proposed by `/root`
and `/root/repository_identity`.
**Proved same-law lemma. No stationarity hypothesis.**

Source interfaces read in full: LVO30
`a8109ded0588cddb0ccd0b7205248b1bae4ef728` and SAR30
`8cc1992a150418414842b15addabd6b91b76966a`.

## 1. Target-time functions and the original law

Let a scalar actual velocity law have its complete original predictable
even row q between fixed positive ell and U, as in LVO. It may depend
on physical time, position and the entire history. No law is changed.

Fix a deterministic observation time t, a frequency n>=2, and a number
`0<tau<=1`. Let F_t(v) and g_t(v) be deterministic Borel functions,
with g_t globally Lipschitz of constant D. Suppose

`F_t(v)>=tau` when `cos(nv)>=9/10`,
`F_t(v)<=-tau` when `cos(nv)<=-9/10`.                        (1)

There is no assumption on F_t on the remaining phases. The functions
may depend arbitrarily on the fixed target time t and its deterministic
one-time law. No derivative with respect to t is used below.

Put `theta=arccos(9/10)`, `delta=theta/2`, and assume

`(4pi+delta)D/n <= tau/4`.                                 (2)

There exist structural constants c_0,p_*>0, depending only on
ell,U,sigma and the fixed arc choice, such that for every
`t>=h_n:=c_0 n^(-sigma)`,

`P(|F_t(V_t)-g_t(V_t)|>=3tau/4)>=p_*`.                     (3)

In particular the actual one-time squared distance is at least
`p_*(3tau/4)^2`. The constants are independent of the initial law,
the row's phase regularity, the fixed target t, and the particular
predictor satisfying (2).

## 2. Exact original-mark proof

Use LVO's same real increment subchannel

`J_n(w)=ell/[2(4pi/n)^(1+sigma)]
                          1_(2pi/n<|w|<4pi/n)`.

Its actual flagged intensity is `a_n=a_0 n^sigma`, and its receiving
phase modulo 2pi/n is Haar-uniform for every sending velocity.
Fix the source window `[t-h_n,t-h_n/2]`.

At an actual flagged birth T, use the PREDICTABLE value g_t(V_(T-)).
If this value is nonnegative, choose the negative inner receiving
arc around pi of half-width theta/2; otherwise choose the positive
inner arc around zero of the same half-width. Each chosen arc has
the same fixed Haar mass `beta=theta/(2pi)>0`, regardless of the
sender and of the sign choice. This is an actual receiving-mark
selection, not a replacement of the incoming state or its future.

Call the birth successful if the original future satisfies
`sup_(T<=s<=t)|V_s-V_T|<=delta/n`.
The conditional original stable maximal estimate gives probability
at least 3/4, after c_0 is fixed sufficiently small. On success the
final phase lies in the corresponding outer arc from (1), and

`|V_t-V_(T-)| <= |Delta V_T|+|V_t-V_T|
                         <=(4pi+delta)/n`.

Thus the final value F_t(V_t) has the chosen sign and magnitude at
least tau, whereas g_t(V_(T-)) has the opposite sign (or is zero).
Equation (2) gives

`|F_t(V_t)-g_t(V_t)| >= tau-D(4pi+delta)/n >=3tau/4`.       (4)

Let S be the number of successful selected births, and N the TOTAL
flagged count in `[t-h_n,t]`. Conditioning after each real mark
first, and then compensating only the birth/arc event, gives

`E S >=(3/8) beta a_n h_n =:s_*>0`.

The deterministic flagged intensity gives exactly
`E N^2=a_n h_n+(a_n h_n)^2`. Since the endpoint event A in (3)
contains every success, `S<=N 1_A`. Cauchy--Schwarz therefore yields

`P(A)>=(E S)^2/E N^2
 >=[(3 beta a_0 c_0/8)^2]/[a_0 c_0+(a_0 c_0)^2]=:p_*>0`.

This proof retains all future original marks. It does not compensate
the quiet-future gate as a predictable event, assume independence of
the residual path from the flagged channel, or identify a new
post-birth law. The factorial identity used to evaluate E N^2 follows
from the deterministic compensator exactly as in LVO.

## 3. Exact plateau version with only local Lipschitz control

Let J be a fixed open velocity interval, let the initial law be supported
in a compact set K inside J, and put `r_*=dist(K,J^c)>0`. Suppose the
two sign assertions (1) hold only for v in J, and g_t has Lipschitz
constant D only on J. No global regularity of g_t is needed.

Use exactly the same marked records and the same quiet-future events
as in Section 2, and let B be the event that at least one such record
is successful. Its probability is still at least p_*: the birth/quiet
count calculation uses only the phase arc and the original row bounds,
not the validity of (1) or of the predictor estimate outside J.

On the original event

`E_inner={sup_(0<=s<=t)|V_s-V_0|<=r_*/2}`,

all actual left limits and right values lie strictly inside J, including
the true pre-mark sender and final receiver. Since J is
an interval, its local Lipschitz bound gives the same comparison in
(4). The sign assertion (1) is valid at the final receiver. Thus
`B intersect E_inner` is contained in the residual event in (3).
The unchanged original maximal estimate gives

`P(E_inner^c)<=C_sigma U t (r_*/2)^(-sigma)`.

Choose the fixed horizon T_0, AFTER p_* is fixed, so that

`T_0<=1`, `C_sigma U T_0 (r_*/2)^(-sigma)<=p_*/2`.           (5)

For every `h_n<=t<=T_0`, the exact local conclusion is therefore

`P(|F_t(V_t)-g_t(V_t)|>=3tau/4)>=p_*/2`.                    (6)

This is subtraction of a genuine original path-exit probability, not
conditioning on survival or replacing the law by a killed law.
Neither the endpoint normalization nor the marked compensator changes.
In particular both the actual stopping jump and every later mark remain
in all unconditional expectations. The same argument works with a
slightly larger interval for the local Lipschitz estimate, provided the
fixed path event remains inside the interval where the robust sign
assertions are also valid.

## 4. Exact interface with the radial-column Gram induction

SAR's normalized columns f_j satisfy (1) with `tau=31/32`, and its
verified derivative bound is `Lip(f_j)<=C_L c_j n_j`, uniformly in
the final number of columns. At one fixed target t, suppose the
previous j functions `1,f_1,...,f_(j-1)` have Gram determinant at
least `eta^(j-1)`, with eta<=1. Their trace is at most j. The actual
best L2(mu_t) projection g_t of f_j has coefficient vector norm at
most `sqrt(e) eta^(-(j-1)/2)`, exactly as in SAR. Consequently

`Lip(g_t)<=D_j=C_L sqrt(e(j-1)) eta^(-(j-1)/2)
                                      c_(j-1)n_(j-1)`.

Choosing the next frequency so that `(4pi+delta)D_j/n_j<=tau/4`
makes (3) applicable. In the localized version it makes (6) applicable
with only the previous-column Lipschitz bounds on the fixed plateau J.
The j=1 predictor is constant and automatically qualifies. Taking
`eta<=min(1,(p_*/2)(3tau/4)^2)` supplies the SAME positive
Gram--Schmidt innovation at every target time
`c_0 n_1^(-sigma)<=t<=T_0` in that version. The bounds `|f_j|<=1`
used for the Gram trace are global; no local-to-global norm inference
is made. Choose n_1 large enough that its initial layer is at most
T_0/2 when a time interval of length comparable to T_0 is required.

The target-time projection coefficients may change arbitrarily as
t changes: each proof fixes its target t before all birth observations,
so g_t(V_(T-)) remains a predictable sending observable. No time
derivative or slowly varying projection assumption has entered.
The recursive frequency choice depends on the fixed innovation
constant and previous frequency bounds, not on the future observation
law or on its density. SAR's subsequent finite-dimensional nuclear
argument can therefore be run at each physical time. The complete
all-law corollary and its full-future field scope are recorded by the
SAR author; this note supplies the exact original-mark input.

Version 1 is preserved as `6d38b8b49f4150e9641dd4ced7a6d23237b98f1c`.
Version 2 adds the requested local plateau and exact exit-subtraction
interface. The original global count proof is unchanged.
Version 2 is preserved as `bd2cf5a11ce06e0574337b3f9755cf226a58d074`.
Version 3 uses the closed inner-distance event suggested in root's
review, so every actual left limit is strictly inside the Lipschitz
plateau as well as every right value. The constants are adjusted in (5).
