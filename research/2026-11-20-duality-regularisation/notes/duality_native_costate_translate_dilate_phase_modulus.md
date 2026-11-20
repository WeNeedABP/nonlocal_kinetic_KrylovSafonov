# Native costate phase modulus by translation, dilation, and baseline restoration

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **TDM34**.
Status: a same-time, two-sided phase modulus for the SAME union
value, at fixed alpha and positive observation age before the
native box limit. Its unavoidable rough original-source error
is O(tau). It does not identify the common time level or give a
time-point trace without a further argument.

The coupling construction was proposed by
`/root/kinetic_mollification`; the complete true-exit/cutoff ledger
below was jointly reconstructed in discussion. Complete inputs:
ZBU32 **13364903477669cc33c67f721b252a011b191c57**;
UCO34 **c4f8463fba3cdaf25e23a1486ad0afadf7c4086a** and audit
**67861dbc2ab043243cf3670ebed2a846a44b3d55**; GOC34
**e31942b2b0dc01ff1dc2ca2e84f7cd4bf1d92f97**; DCC34
**813ea29d621ab081a8ae44ffb27cabaed1ffaf48**; CHR34
**4adc29c90fbab037f825ed741000e789417ba582**; UVC34
**fcca89154a3e20d23530560847576b2d00263626** and audit
**99104aa79df52cbcaffe8e58f4a3e47c3ea73fc1**.

## 1. Exact native data and order of limits

Fix alpha and a positive observation age e. Let R_j tend to
infinity through ZBU's classical approximations, with error
delta_j tending to zero and |W_j|<=M_j<=C(1+R_j)^alpha.
On the 2R_j approximation box the exact native field U satisfies

    |U(t,z)-U(t,z')|<=d_0(z,z')^alpha,
    |W_j-U|<=delta_j.                              (D1)

Take the actual source box D_j={|x|,|v|<R_j/2}. The full fields
are F_i,j=h_i,j+P, with h_i,j exactly ZBU6. Choose the fixed
coercive P with exponent

    2alpha<beta<min(1,sigma).

Its flight-frame growth is comparable to |(x-tv,v)|^beta at
large phase, its global first derivative is bounded, and its
original source is bounded. Thus F_i,j>=P>=0 and the complete
original source on D_j obeys

    |A_i,j|=|(partial_t+v.grad_x+L_kj)F_i,j|<=A_hat+o_j(1).
                                                               (D2)

Fix actual first-variation rewards f_j with 0<=f_j<=1 and global
same-time phase Lipschitz constant C_e. The positive-age TDP
backprojection has this property, regardless of time regularity.
Let 0<=tau_j/alpha<=K, and let psi_j be the union value gauge
for THESE f_j,tau_j,F_i,j and this true box. No different
optimized reward is substituted in the comparison.

The global native growth and beta>2alpha give

    tau_j F_i,j(t,z)<=C_K(1+|x|^beta+|v|^beta).       (D3)

The constants below are uniform in the finite control upper
row and in j, at fixed alpha,e. Limits in j precede any choice
of a vanishing phase displacement or a change of alpha/e.

## 2. Two value bounds that pay genuine exits

The union contains arbitrarily accurate finite-annulus versions
of the original row k_j. At fixed j their full paired source
error tends uniformly to zero on the compact source box. Since
f_j>=0, their ungauged reward gives

    v_j^infinity>=0,       psi_j>=-tau_j chi F_i,j.  (D4)

This is a lower value bound, not a declaration that the process
may be killed freely. It licenses continuing from any live
receiver for an ungauged value arbitrarily close to nonnegative.

For an epsilon-optimal finite control from a fixed initial
compact, the exact source gauge is

    psi_j=E int_live [f_j+tau_j chi A_i,j-tau_j F_i,j]
                  -E[tau_j chi(exit)F_i,j(exit)]+error.

Use D2,D4, nonnegativity of F, and epsilon<=1 to obtain

    E int_live tau_j F_i,j
       +E[tau_j chi(exit)F_i,j(exit)]<=C_K.          (D5)

In particular D5 pays the TRUE unbounded receiving P at an
exit. It does not require a uniform moment of the un-stopped
high-rate process. When tau_j=0 the weighted statements remain
valid; no division by tau_j is made below.

## 3. Translate and slightly dilate one entire controlled history

Take two starts z=(x,v), z'=(x',v') in a fixed compact, at the
SAME physical time t. Put

    D=|x'-x|+(1+T_*)|v'-v|,          0<D<=1.

Choose r=1-c_K D/R_j, with c_K a sufficiently large fixed
constant and j large enough that r>=1/2. For an old controlled
history (X_s,V_s), define its deterministic affine transform by

    V_s^a=r V_s+b,        b=v'-r v,
    X_s^a=r X_s+a+(s-t)b, a=x'-r x.                 (D6)

It starts at z' and satisfies dX_s^a=V_s^a ds. While the old
history is live, the transformed source stays inside D_j with
a margin at least cD in both position and velocity. This is
the reason for the dilation; a bare translation would not have
preserved the true killed domain.

Scaling a stable velocity mark changes its row to

    q^a(s,w)=r^sigma q(s,w/r).

Its lower row is r^sigma ell. Restore the exact lower row ell
by adding an independent additive stable velocity noise M of
intensity

    ell(1-r^sigma)<=C D/R_j.                       (D7)

Add int M to position as well. The complete new row is even,
has a finite upper bound, and equals ell outside a finite
scaled annulus. It is an admissible member of the same union.
The old history and the added noise can be kept as private
predictable information; DCC's per-cohort Markovization gives
the same actual marginal and source law if desired.

Stop the comparison at the old exit, at the final horizon, or
when sup|M| first exceeds cD, with c small enough for the
geometric margin. Before that last event the new source has
not exited while the old source remains live, and the two
phases differ by at most C D.

## 4. The added noise has a vanishing real exit price

For fixed D, the stable maximal tail and beta<sigma give

    P(bad added noise)<=C_D/R_j,
    E[sup|M|^beta 1_bad]<=C_D/R_j.                 (D8)

At the first bad added-noise time, the old live source is in
D_j. By D3 the new receiving gauge penalty is bounded by
C(1+R_j^beta+sup|M|^beta). Therefore its expected cost, together
with the uniformly bounded upper value of the discarded old
continuation, is

    <=C_D R_j^(beta-1)+C_D/R_j ->0.               (D9)

If the new point is still live at this comparison stop, D4
allows continuation for a gauge value at least its negative
weighted height, up to an arbitrarily small finite-annulus
reference error. If it has truly exited, that is exactly its
prescribed exit value. Thus D9 does not introduce a fictitious
free stopping option.

The same convention is used at an old exit: if the transformed
receiver is live, continue by the original reference; if it has
exited, keep its true receiving value. The old source stop is a
comparison device, not a change in the new physical killing law.

## 5. Running rewards use the literal same-time native modulus

Before the comparison stop both sources lie in the approximation
box and differ by at most C D. From D1 and ZBU's global O(alpha)
barrier derivative,

    tau_j |F_i,j(s,Z_s^new)-F_i,j(s,Z_s)|
       <=C(tau_j/alpha)[D^(alpha/(1+sigma))+delta_j]
                                             +C tau_j D. (D10)

The nonconstant cutoff is zero at these live sources. The fixed
P has bounded first derivative. The f_j difference is at most
C_e D. The original source A_i,j is only bounded, not continuous;
its difference is therefore retained as at most 2A_hat+o_j(1).
Its contribution to the gauge is a genuine O(tau_j) error.

After integrating physical time, the running-price difference is
bounded by

    C[C_e D+(tau_j/alpha)D^(alpha/(1+sigma))
                                   +tau_j(1+D)]+o_j(1). (D11)

No spatial regularity of the rough original row is assumed.

## 6. The old exit: nearby receivers, cutoff, and far raw values

At an old receiver of size at most 3R_j/2, its transformed
receiver is within C D and both lie in the 2R_j approximation
box for large j. The raw W_j difference therefore satisfies D1.
The barrier and P translation differences have the same bounds
as in D10.

The cutoff need not vanish at an exit. Globally its smooth
transition gives

    |E_j(rz+B)-E_j(z)|<=C M_j D/R_j,

whenever |B|<=C D and 1-r<=C D/R_j. If a cutoff changes along
this segment, the normalized coordinate is in a fixed bounded
annulus, which proves this uniform estimate even for far z.
Its weighted contribution is at most
C(tau_j/alpha)D R_j^(alpha-1), which vanishes.

For receivers larger than 3R_j/2, do NOT use the native modulus
outside its valid approximation box. The raw difference is only
bounded by 2M_j. Coercivity of P and the actual weighted exit
budget D5 give instead

    E[(tau_j chi/alpha) 2M_j 1_(far old exit)]
                          <=C M_j/(alpha R_j^beta)
                          <=C_alpha R_j^(alpha-beta)->0.  (D12)

The remaining two growth terms have relative dilation estimates.
For the smoothed small-power anchor barrier, the logarithmic
radial construction gives

    |B_alpha(rz)-B_alpha(z)|<=C alpha(1-r)B_alpha(z),

with a bounded translation error C alpha D. This follows also
from d_0(rz) lying between r d_0(z) and
r^(1/(1+sigma))d_0(z). For the flight-frame P,

    |P(rz+B)-P(z)|<=C[(1-r)(1+P(z))+D].

The affine shift in the flight frame is constant in physical
time: a+(s-t)b-sb=a-tb. The added noise is bounded on the good
comparison event. Since beta>alpha, B_alpha is bounded by a
constant times 1+P. D5 therefore pays all relative dilation
terms by C(1-r)+C tau_j D. Every far receiving contribution
has now been retained and estimated.

## 7. The two-sided value modulus

Use an epsilon-optimal old finite control, the transformed
finite control just constructed, and the legitimate reference
continuations at the comparison stop. D9,D11,D12 and the
remaining exit estimates show

    psi_j(t,z')>=psi_j(t,z)
       -C[C_e D+(tau_j/alpha)D^(alpha/(1+sigma))
                                  +tau_j(1+D)]-o_j(1)-epsilon.

Exchange the starts and let epsilon tend to zero. Uniformly
for starts in a fixed compact,

    |psi_j(t,z')-psi_j(t,z)|
       <=C[C_e D+(tau_j/alpha)D^(alpha/(1+sigma))
                                  +tau_j(1+D)]+o_j(1).  (D13)

The remainder tends to zero at FIXED alpha,e,D. Its explicit
terms include delta_j, D R_j^(alpha-1),
alpha^(-1)R_j^(alpha-beta), and C_D R_j^(beta-1).
It is independent of the old control's finite upper bound.
All comparisons use the SAME fixed f_j,tau_j,F_i,j value.

For tau_j=O(alpha), this is phase equicontinuity up to an
O(alpha) floor. The floor comes from the rough original-source
difference in D11 and is not silently sent to zero at fixed
alpha.

## 8. Relevance to the common-time gate and the remaining trace issue

At fixed alpha/e, choose a phase mollification radius after the
displayed modulus, then send j to infinity. D13 compares the
actual value at any compact phase point with its phase average
to accuracy O(alpha) plus the two explicit modulus terms.
On a large-allowance diagonal where THP's common level is much
larger than alpha, this removes a genuine phase upper-trace
obstruction at that scale. No change of physical row or posterior
test is hidden in that comparison.

It is still a SAME-TIME phase estimate. A weak space-time limit
does not automatically identify the value at a prescribed time,
and the common time-dependent level itself may be nonzero.
No equality is inferred from the costate's supersolution
inequality: its positive impulse penalty can retain phase
dependence. A complete continuation must address that temporal
level or a genuine original-source contact equation. The static
THP calibration remains a relevant diagnostic.
