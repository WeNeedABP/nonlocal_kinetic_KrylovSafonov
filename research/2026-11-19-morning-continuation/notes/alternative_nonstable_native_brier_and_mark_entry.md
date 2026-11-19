# The nonstable observer in the native Brier ledger and mark-entry test

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **NBR32**, version 1.
Status: exact same-law specialization and frozen coefficient calibration;
independent audit requested. The native signed history remains open.

## 1. Exact same-law identity

Use the actual common native law and live label of NBC32,
`native_brier_current_and_source_absorption.md`, blob
`7715d914075df2823ed03ce922c273fa4f9610ba`. Thus X'=V, the actual even
row obeys ell<=k<=U, and dF=dB+dM with 0<=F<=1 and

    E TV(B)+E[M]_T<=Delta.

Every true exit and receiving jump in NBC32 is retained. Use NQF32's
observer, blob `25eef00f7e38a093d58ed686a7d24bec6afdd986`, with

    b_h(w)=a 1{|w|<=c h^(1/sigma)},    0<a<ell.

Let A_h be its positive age generator. Its exact physical commutator
is A_h-L_(b_h), rather than the stable triangle's positive multiple
of its own amplitude generator. Define the same observed objects

    P=K_h*mu,    Q=K_h*mu^F,    u=Q/P,
    R=E F^2-int P u^2,
    N_w=K_h*((k_w-b_h(w))mu)=P r_w,
    e_w=K_h*(k_w mu^F)/P-[K_h*(k_w mu)/P]u.                      (NBR1)

Subtracting b_h does not change e_w because b_h(w) is independent of
the source state and the label. In particular the original physical
mark w and original coefficient k_w remain in this covariance.

The physical and auxiliary-age equations give, exactly,

    partial_t R=D_(A_h)+D_r+C_cov+N_live,
    partial_h R=D_(A_h),                                        (NBR2)

where, in the same integrated sense as NBC32,

    D_r=int nu(dw)int N_w(y)[u(y+(0,w))-u(y)]^2dy,
    C_cov=int nu(dw)int Delta_w u(y)Delta_w[P e_w](y)dy.          (NBR3)

The actual source N_live is NBC7, including its genuine receiving
increments. The same Jensen estimate uses
`k/(k-b_h)<=ell/(ell-a)` and proves, for fixed eta>0,

    |integrated N_live|<=eta int D_r dt
           +2 E TV(B)+(1+[ell/(ell-a)]/eta)E[M]_T.               (NBR4)

No derivative of b_h in physical time is inserted: at each fixed
auxiliary age the physical equation uses that row, and the auxiliary
derivative acts on the actual observer K_h. A potential built from
k_w-b_h(w), instead of from the original fixed feature k_w, WOULD have
an additional feature-age derivative. Formula (NBR1) avoids it.

Along the directed characteristic D=partial_t-partial_h, (NBR2) becomes

    D R=D_r+C_cov+N_live.                                       (NBR5)

Thus positive physical D_(A_h) is available before subtracting the
age derivative, but there is no free positive own-amplitude term left
in (NBR5). For every theta in [0,1], the equally exact form

    (partial_t-theta partial_h)R
        =(1-theta)D_(A_h)+D_r+C_cov+N_live                       (NBR6)

may be used with its corresponding characteristic and actual faces.
Choosing a different theta is not a removal of a boundary obligation.
All formulas first hold on finite symmetric mark annuli with legitimate
spatial cutoffs. The full signed-current limit and any remaining
spatial-cutoff transport flux must be handled exactly as in NBC32.

## 2. The coefficient-only mark-entry obstruction survives this observer

This is a frozen-prior test, not a native-history counterexample. Its
purpose is to prevent replacing C_cov in (NBR5) by an uncontrolled sum
of positive coefficient defects merely because NQF32 repaired the
convolution order. The older exact source is MEB32,
`alternative_mark_entry_faces_and_fixed_row_calibration.md`, blob
`6d96b79360382abc8ca3b89eda3199a88d09fa51`; SDC32, blob
`9ab2a97e66c085f902114421c4dadaad978c4773`, treats the actual diagonal
coefficient energy for the triangular observer. We now change that
observer to NQF32.

Work in d=1, fix a strictly positive Gaussian probability density F
on phase space, and put r_n=2^(-n), k_n=r_n^(-1),
`E_n={r_n/2<|w|<=r_n}`. Fix an ellipticity midpoint q_0 and a positive
amplitude q_1 small enough that q_0+/-q_1 stays in one fixed admissible
interval. Define ONE fixed even row by

    q(z,w)=q_0+q_1 cos(k_n v),    w in E_n,
    q(z,w)=q_0,                  on the remaining marks.         (NBR7)

An even sign depending on w may also multiply the cosine, as in
MEB32; all squared statements below are unchanged. Set

    f_h=K_h^(a,c)*F,
    B_h^w=[K_h^(a,c)*(q_w F)]/f_h.

For h=tau r_n^sigma, NQF32's exact scaling gives the velocity-mode
attenuation

    A(tau)=exp[-a c^(-sigma)F_1(0,c tau^(1/sigma))].              (NBR8)

Here F_1 is the normalized characteristic exponent from NQF32, not
the Gaussian prior F. For every fixed compact tau interval in (0,infinity),
A(tau) is continuous and lies strictly between zero and one. Uniformly
for tau in that interval,

    K_h*(F exp(i k_n v))
        =F exp(i k_n v)A(tau)+o(1),
    f_h=F+o(1),                                                 (NBR9)

locally uniformly in phase space. To verify the first error, put the
oscillatory phase outside the convolution. Its absolute error is at
most `int K_h(de)|F(z-e)-F(z)|`, which tends uniformly to zero by
uniform continuity of F and concentration of K_h at zero. Uniformity
in the compact tau interval follows from exact scaling. The second
statement is the same approximate-identity argument. No derivative
of q_w is used.

On any fixed compact phase box, division by f_h in (NBR9) is harmless.
For w in E_n, k_n w lies in the fixed range [1/2,1] up to sign.
Consequently averaging the squared trigonometric difference over
velocity gives a strictly positive limiting value, uniformly in w.
Using also the positive minimum of F on that box proves, for every
fixed p>=1,

    int_(E_n) nu(dw)int min(f_h(z),f_h(z+(0,w)))^p
                  |B_h^w(z+(0,w))-B_h^w(z)|^2dz
        >=c_* r_n^(-sigma),    h=tau r_n^sigma,                 (NBR10)

for all sufficiently large n, uniformly in the declared tau interval.
One can see the lower bound directly from the velocity average
`q_1^2 A(tau)^2[1-cos(k_n w)]`, with 1-cos(k_n w) bounded below
on that range. Gaussian tails are unnecessary for this lower bound;
the full positive energy is only enlarged by the omitted region.

Choose the tau interval with ratio less than 2^sigma. Its associated
age intervals for successive n are disjoint, and (NBR10) contributes
a positive fixed amount to the integral in dh on EACH interval.
The coefficient-only diagonal age action therefore diverges
logarithmically as the fine age tends to zero, just as in SDC32.

## 3. The exact fixed-feature and changing-mark distinction

For every single w let V_a^w(h)=int f_h(z)|B_h^w(z)|^2dz, with both
f_h and B_h^w computed at amplitude a. The drop V_a^w-V_(2a)^w
in the same regime has a nonzero limit proportional to

    A(tau)^2-A(tau)^4>0.                                       (NBR11)

The fixed row (NBR7) nevertheless has uniformly bounded norm in the
Hilbert space `H=L2(min(1,|w|^2)nu(dw))`, whose defining measure is
finite because sigma<2. The space is infinite-dimensional. Thus the
unnormalized fixed-Hilbert potential is bounded. Replacing
the physical coefficient energy by that one potential still introduces
the scale factor h^(-2/sigma) and the mark cutoff |w|<=C h^(1/sigma).
At a mark's entry age h_w comparable to |w|^sigma, the integrated
weight is proportional to

    |w|^2 h_w^(1-2/sigma)=|w|^sigma.                            (NBR12)

Its integral against the stable mark measure has the critical radial
factor dr/r. Equations (NBR8)--(NBR11) show that the entry faces have
not become small for the NQF observer. In particular replacing a drop
j by OFD32's larger modulus `j log^m(A/j)` or its gradient log-log
version does not cure this calibration: j stays uniformly positive
on each newly entering band.

This does NOT show that the true signed covariance C_cov diverges,
and it does NOT provide an F satisfying the native variation/bracket
budget over a positive physical-time strip. NQF32, HLS32 and OFD32
remove the earlier observer-order and score obstructions. The precise
remaining test is to use the same native label inside C_cov in
(NBR3), or another exact signed temporal identity, so that coefficient
mark-entry faces are paid by actual native information rather than
by a generic coefficient-only potential.
