# A common-output reference bridge has an unavoidable logarithmic fine cost

Date: 2026-11-15 UTC. Author: /root.
Abbreviation: **COF**, version 1.
Status: exact conditional bridge theorem and fine-cost obstruction;
independent audit requested. No counterexample to the classical target.

KCO supplies a genuine conservative convolution flow for the critical
reference kernel. Coevolving a terminal weight on the OBSERVED spatial
output makes its Doob transition common to every hidden parent. That
change has two exact consequences: reference evolution increases Brier
risk, and every pair of compact positive color masses contributes at
least c/log(1/a) to the fine risk. The constant fine budget of the native
velocity-reference experiment cannot be transferred to this different
spatial-output bridge.

## 1. Exact conservative kernel and terminal bridge

Use KCO's full positive critical stable kernel

    K_a(x)=int_a^infinity p_t(x)dt/t,
    K_b=Q_(a,b)*K_a,                    0<a<b,

where Q_(a,b) is the probability convolution with Fourier multiplier

    E_1(b psi(xi))/E_1(a psi(xi)),
    E_1(r)=int_r^infinity e^(-u)du/u.

The stable Fourier exponent is psi(xi)=c_sigma|xi|^sigma. Fix b_*>0
and the actual positive soft-exponential output weight

    h_*(F)=exp(-<F>^beta),              0<beta<1.

For 0<a<=b_* define

    h_a=Q_(a,b_*)*h_*,
    Z_*(S)=(K_(b_*)*h_*)(S),
    Xi_a(S,dF)=K_a(F-S)h_a(F)dF/Z_*(S).                (COF1)

The semigroup identity gives `K_a*h_a=Z_*`, so Xi_a is a probability
kernel. Z_* is continuous, finite, and strictly positive. For a<b<=b_*,

    H_(a,b)(F,dF')=Q_(a,b)(dF'-F)h_b(F')/h_a(F),
    Xi_a H_(a,b)=Xi_b.                                (COF2)

Unlike the analogous hidden-W bridge, H_(a,b) is a common kernel in
the ACTUALLY OBSERVED variable F. No hidden X or V occurs in it.

Let mu(dS,dI) be any finite positive input measure with immutable
I in {0,1}. The output colored densities are

    p_i^a(F)=h_a(F)int_(I=i) K_a(F-S)mu(dS,dI)/Z_*(S),
    u_a=p_1^a/(p_0^a+p_1^a),
    R_a(mu)=int p_0^a p_1^a/(p_0^a+p_1^a)dF.          (COF3)

These are finite homogeneous Brier risks. The input measure is held
fixed in every age comparison; changing an actual physical population
is a separate operation.

## 2. Positive conservative Brier heat

Couple F_a,F_b using the COMMON transition (COF2), preserving I. Then
`E[I|F_b]=E[u_a(F_a)|F_b]`. Orthogonal projection gives the exact identity

    R_b(mu)-R_a(mu)
             =E|u_a(F_a)-u_b(F_b)|^2>=0.              (COF4)

All expectations retain the finite mass mu(1); normalization by that
mass is unnecessary. The identity is valid without differentiating
the posterior or assuming a density for the parent S.

On every positive-age interval where the usual generator formula is
used, its infinitesimal form is the nonnegative complete reference
Brier heat for the Doob generator

    A_a^h phi=[A_a(h_a phi)-phi A_a h_a]/h_a,
    A_a=L_0+(1/a)(Rcal_a-Id).                         (COF5)

The stable core AND the probability-resolvent receiving term Rcal_a
are present. Thus replacing the old positive-deletion calculation by
this conservative common-output bridge does not preserve its negative
lower-age contribution. COF4 alone already fixes that sign, without
separating possibly delicate instantaneous generator terms.

## 3. A quantitative common component of size 1/log(1/a)

The bounded relative first two derivatives of h_* imply

    L_0 h_*>=-C h_*                                   (COF6)

for one fixed C>0. Pair small stable marks and retain the finite
large outgoing rate, exactly as in PNR8. Positivity of the stable
semigroup gives `P_t h_*>=exp(-Ct)h_*`.

KCO realizes Q_(a,b_*) as a stable semigroup evaluated at a nonnegative
random time S_(a,b_*), with exact Laplace transform
`E exp(-x S_(a,b_*))=E_1(b_*x)/E_1(ax)`. Consequently

    h_a(F)>=h_*(F) E_1(C b_*)/E_1(C a).              (COF7)

This estimate is uniform in F and retains every subordinator and
stable receiver. No asymptotic formula for the Q density is needed.

Fix a compact parent-center ball B_R and a bounded output ball E
of positive volume. RKP1 gives, uniformly for S in B_R, F in E,
and 0<a<=b_*, a structural lower bound `K_a(F-S)>=c_R,E>0`.
Z_* has a finite maximum on B_R, and h_* has a positive minimum
on E. Hence there is a fixed kappa>0 such that

    Xi_a(S,dF)>= [kappa/E_1(Ca)] 1_E(F)dF,
                    S in B_R, 0<a<=b_*.             (COF8)

The factor E_1(Cb_*) is absorbed in kappa. This is a common positive
part of the OUTPUT row, not an estimate on a different parent law.

Let `m_i=mu({|S|<=R,I=i})`. On E, (COF8) gives
`p_i^a>=kappa m_i/E_1(Ca)`. Since `(x,y)->xy/(x+y)` is increasing
in each nonnegative variable,

    R_a(mu)>= [kappa |E|/E_1(Ca)] m_0 m_1/(m_0+m_1).
                                                               (COF9)

The expression is zero when either color mass is zero. If both are
at least m_*>0, it is bounded below by
`kappa |E|m_*/[2 E_1(Ca)]`, regardless of any additional mass or
tails of mu. Thus the conclusion extends beyond two-point priors.

## 4. The actual kinetic spatial scaling does not improve this cost

Stable scaling of the CRITICAL kernel gives the exact identity

    tau^(-d)K_a((F-S)/tau)=K_(a tau^sigma)(F-S).        (COF10)

For the proposed common-F bridge, take the ballistic center
`S=X+tau V` (a fixed Gaussian sample may be included in S), and
`a_vel=A tau`. Its spatial age is therefore

    eta(tau)=A tau^(sigma+1).                         (COF11)

The common-output construction in (COF1) then uses age eta, and its
normalizer is `Z_*(X+tau V)`. That center is invariant under the
original ballistic transport along `tau=T-t`, as expected. This
useful invariance does not change (COF9).

For sufficiently small tau,

    E_1(C eta(tau))<=C_0+(sigma+1)log(1/tau).          (COF12)

Indeed split the defining exponential integral at one and use
`exp(-u)<=1` on its lower interval. Whenever the SAME input population
at those parameters has both compact center/color masses at least
m_*, (COF9) gives

    Rhat(T,tau)>=c/[1+log(1/tau)].                    (COF13)

Suppose, for example, the compact mass lower bounds hold on one
physical-time interval J, with all `t+tau` inside the allowed horizon
interval for `0<tau<=delta`. Then changing `T=t+tau` in the nonnegative
integral yields

    int_(tau_f)^delta int_T Rhat(T,tau)dT d tau/tau
       >=c |J| log[(1+log(1/tau_f))/(1+log(1/delta))]. (COF14)

Thus its fine budget grows at least logarithmically in the logarithmic
prefix. In the notation `M=log(1/tau_f)`, it cannot be bounded by a
structural constant independent of M.

This conclusion is conditional only on the stated actual compact color
mass premise; it does not assume that premise has been checked for
every possible weighted native population. In particular the simpler
fixed two-point prior with both centers in B_R already gives a complete
frozen-prior calibration. No target-admissible PDE counterexample is
asserted.

## 5. Precise scope and next action

The common spatial-output Doob bridge has a true positive source
mechanism, but the same common part persists at fine ages with size
1/log(1/eta). Its reference Brier heat has the positive sign (COF4).
Neither fact can be erased by the transport invariance of its
normalizer. This settles the proposed transfer of a constant native
fine budget to this particular different observation: that transfer
requires an additional argument and fails whenever COF14's mass
premise holds.

The velocity-output bridge of KCO is NOT refuted. Its observation
`F=X+tau W` has a proved scale-tau displacement moment, and its Doob
transition remains hidden-state dependent in F. Its exact terminal
correction must still be estimated. The original fixed-k IRA and
parent-normalized PNR observations also retain their own posteriors
and unresolved terminal reactions.

The useful next question is therefore a signed native estimate for
the velocity bridge's combined terminal force and dilation, not a
reuse of common-output data processing with the wrong fine budget.

## Dependencies and provenance

- KCO: `lag_critical_reference_kernel_has_a_conservative_convolution_flow.md`;
  exact proof of the probability convolution and random-time Laplace
  formula. Version-specific review and final source hash are recorded
  in the current source index.
- PNR v1, blob `32456d354910ce754e029c2d051ea1a927b164a4`:
  the elementary positive stable subsolution argument used in COF6.
- RKP, blob `d2e192bdf1acc218c770f314434f07260a7b53a8`:
  the complete critical-kernel lower bound at all receiving positions.

Root proposed the common-F bridge while checking KCO's observed-coordinate
scope, then derived the uniform common-component lower bound (COF8)
and its unavoidable fine cost. This is a scoped method obstruction,
not a conclusion about the truth of the original Hölder estimate.
