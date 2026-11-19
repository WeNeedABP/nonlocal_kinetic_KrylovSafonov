# An inverse kinetic Gramian pays the whole metric charge

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: proved analytic matrix-metric extension; independent audit
requested. It gives an exact jump-direction metric derivative and an
integrable concave payment even when BOTH contact position and velocity
precisions tend to infinity at the focus. A terminal stochastic-law
realization remains a separate source/compactness task. No common-color
overlap or target Holder theorem is claimed.

The analytic reserve is from
`mollification_concave_metric_payment.md`, blob
`d85d2f59f7b635d8ed00986321c704eb4a6d58da`, independently audited in
`../audits/challenge_audit_concave_metric_payment.md`, blob
`791df38959f2dc8b880b307d65b0e464dc742423`.
The full-phase contact geometry and signed diagonal option were read in
`mollification_full_phase_concave_metric.md`, blob
`8762a2589b94759d5548b838952e428a7dc15fb6`, and analytically audited in
`../audits/challenge_audit_full_phase_concave_metric.md`, blob
`cb6bbd07ac460dd9f540ac7a558b9dd66ed165e7`.
The extension to zero terminal inverse velocity precision was suggested
by `/root/kinetic_mollification` after the matrix identity below.

The current-window metric ledgers and targeted historical filenames
were checked for an existing identical construction. No such prior
proof was located; this is not an exhaustive novelty claim. The
matrix integral itself is the elementary kinetic controllability
Gramian, used here as an inverse contact penalty.

## 1. The exact inverse-metric identity

Fix `0<T<=1`, `0<sigma<2`, `0<beta<1`, and write

    c=T-t, a=2/sigma>1, gamma=sigma/(2-sigma),
    L(c)=log(eT/c), p>1/gamma, Q0>0,
    rho(c)=Q0^(-1)c^(a-1)L(c)^(-p),
    J_c w=(cw,w).                                      (I1)

Choose a terminal inverse velocity precision `D0>=0`. Finite positive
terminal precision B_* corresponds to `D0=B_*^(-1)`; `D0=0` means
infinite terminal velocity precision. Define the positive matrix

    Sigma(c)=diag(0,D0 I_d)+int_0^c rho(s)J_s J_s^T ds,
    H(t)=Sigma(T-t)^(-1),                  0<=t<T.      (I2)

The integral matrix is strictly positive for every c>0, since a nonzero
linear polynomial `s xi+zeta` cannot vanish on an interval. All matrices
are tensor products of scalar two-by-two blocks with I_d. Differentiating
the inverse gives the exact identities

    Sigma'(t)=-rho(c)J_c J_c^T,
    H'(t)=rho(c)H(t)J_c J_c^T H(t).                    (I3)

Here the prime denotes physical t differentiation. Thus H' is positive
semidefinite and has rank d, precisely in the current physical jump
directions after multiplication by H. There is no generic height
replacement and no discarded cross term in (I3).

## 2. Envelope and its actual jump plane

For a bounded nonnegative receiving field g define the full forecast
envelope

    U(t,Y,V)=inf_(A,v) [g(t,A-cv,v)+xi^T H(t)xi],
    xi=(Y-A,V-v).                                    (I4)

At differentiability points with a true contact,

    grad_(Y,V) U=2H xi,
    partial_t U=(partial_t+v.grad_x)g+D_metric,
    D_metric=xi^T H'xi.                              (I5)

The material derivative in (I5) is the original one, since c'=-1.
An original velocity mark w shifts input and output by the SAME
`J_cw=(cw,w)`. The contact displacement xi is unchanged and the
original contact position A-cv is unchanged. The full original
receiving-gap comparison is therefore preserved, with no new positive
penalty defect.

Let the scalar K and the jump gradient be defined by

    J_c^T H J_c=K(c) I_d,
    p_J=J_c^T grad U,
    P_J=|p_J|^2/(4K).                                (I6)

Quadratic support along the mark plane and nonnegativity imply
`P_J<=xi^T H xi<=U`. Most importantly, (I3) gives

    D_metric=rho(c)|J_c^T H xi|^2
                         =rho(c)K(c)P_J.             (I7)

This equality holds even when the separate coordinate gradients
cancel. It is stronger than estimating two separate penalty charges
and then absorbing their adverse cancellation sector.

## 3. Uniform kinetic scale bounds, including D0=0

Put

    A(c)=int_0^c rho(s)s^2 ds,
    C(c)=int_0^c rho(s)s ds,
    E(c)=int_0^c rho(s)ds.

The two-by-two block of Sigma is `[[A,C],[C,D0+E]]`. For the noise-only
matrix `Sigma_n` with D0=0, introduce `D_c=diag(c,1)` and `ell=L(c)>=1`.
The change of variables s=cu gives

    Sigma_n(c)=Q0^(-1)c^a L(c)^(-p) D_c M_ell D_c,
    M_ell=int_0^1 u^(a-1)
                [ell/(ell+log(1/u))]^p
                       (u,1) tensor (u,1) du.         (I8)

There are strictly positive constants m_-,m_+ depending only on
sigma,p such that

    m_- I_2<=M_ell<=m_+ I_2,                ell>=1.    (I9)

For the upper bound, the weight is at most u^(a-1), and the trace is
at most 2/a. For the lower bound restrict to u in [1/2,1]. There the
weight is at least `2^(-(a-1))(1+log2)^(-p)`, and the integral of
`(u,1) tensor (u,1)` has entries 7/24,3/8,1/2, determinant 1/192
and trace 19/24. Its smallest eigenvalue is at least 1/152. Thus
explicit choices of m_- and m_+ are available.

Since Sigma>=Sigma_n, inverse monotonicity gives H<=Sigma_n^(-1).
Because `J_c=D_c(1,1)` in the scalar block, (I8)--(I9) imply

    K(c)<=C_(sigma,p) Q0 c^(-a)L(c)^p.                (I10)

This bound is UNIFORM in D0>=0. For the lower bound use matrix
Cauchy--Schwarz with the first coordinate:

    c^2<=A(c)K(c),
    A(c)<=Q0^(-1)c^(a+2)L(c)^(-p)/(a+2).

Consequently

    (a+2)Q0 c^(-a)L(c)^p
       <=K(c)<=C_(sigma,p)Q0 c^(-a)L(c)^p.           (I11)

In particular all these estimates remain valid for D0=0, when the
entire inverse metric Sigma tends to zero at the focus. The argument
does not lose a constant as finite terminal velocity precision tends
to infinity.

## 4. Concavity pays the exact charge with an integrable clock

Let the original mark row be increment even with lower bound ell_0>0,
and put `u=U+D>0`, where D is a deterministic nonnegative offset that
is strictly positive on the preterminal interval in use. The full
nonnegative concavity reserve is

    Gamma=int [u^beta+beta u^(beta-1)(U(z+J_cw)-U(z))
                              -(U(z+J_cw)+D)^beta]
                               k(w)|w|^(-d-sigma)dw. (I12)

The audited gradient-ball estimate in the ORIGINAL w variable gives

    Gamma>=C_(d,sigma)ell_0 beta(1-beta)
                 K^(sigma/2)P_J^(2-sigma/2)u^(beta-2). (I13)

Set `m=(4-sigma)/(2-sigma)=2+gamma`. Young's inequality applied to
the exact metric charge (I7) yields

    beta u^(beta-1)D_metric
       <=Gamma/2+C rho(c)^m K(c)^2 u^(beta+gamma).    (I14)

The power two is exact: the charge coefficient is rho K, while the
reserve contributes K^(-sigma/(2-sigma)); their net K power is
`m-sigma/(2-sigma)=2`. By (I11),

    rho(c)^m K(c)^2
       <=C Q0^(-gamma)c^(-1)L(c)^(-p gamma),
    int_0^T c^(-1)L(c)^(-p gamma)dc=1/(p gamma-1).    (I15)

Both exponents follow directly from
`m(a-1)-2a=-1` and `m-2=gamma`. The clock is integrable by the strict
condition in (I1), independently of D0 and T.

Suppose a legitimate fixed-stage original source comparison reads

    partial_t U+L_k U+R<=s(t)+D_metric, R>=0,

with deterministic integrable s>=0. Use the decreasing offset
`D(t)=epsilon+int_t^T s(r)dr`. Combining its exact source cancellation
with (I12)--(I15) gives

    partial_t(u^beta)+L_k(u^beta)
          +beta u^(beta-1)R+Gamma/2
       <=d(t)u^(beta+gamma),
    d(t)=C Q0^(-gamma)c^(-1)L(c)^(-p gamma).          (I16)

On an honest low strip U<H, let `M=H+epsilon+int_0^T s`.
The corresponding conditional actual-law integrating-factor estimate
has total reaction at most

    M^gamma int_0^T d(t)dt
                     <=C(M/Q0)^gamma/(p gamma-1).   (I17)

The initial source debit is still
`[U(0)+epsilon+int_0^T s]^beta`. True stopped endpoints and the same
full receiving reserves must be retained. Equations (I16)--(I17) are
analytic source certificates; they do not by themselves construct a
law through the singular terminal metric.

## 5. Full phase focusing and its finite-precision variant

Suppose first D0=0. At a contact with U<=H, matrix Cauchy--Schwarz
applied to its displacement gives

    |V-v|^2<=H E(c)
                 <=C H Q0^(-1)c^a L(c)^(-p),
    |(A-cv)-(Y-cV)|^2
       <=H int_0^c rho(s)(c-s)^2 ds
                 <=C H Q0^(-1)c^(a+2)L(c)^(-p).     (I18)

These are estimates for the ORIGINAL contact and the ACTUAL physical
center `X=Y-cV`. Thus BOTH the original velocity and position contacts
approach their actual centers at the natural kinetic scales, with the
additional logarithmic precision.

For bounded continuous g, near-minimizers obey the same estimates with
a fixed bound for g in place of H. On compact output sets, continuity
therefore gives

    U(t,Y,V) -> g(T,Y,V) as t increases to T, D0=0.  (I19)

The limit is locally uniform when g is jointly continuous through T.
For the upper bound use the competitor A=Y,v=V; for the lower bound
use (I18), nonnegativity of the penalty, and compact uniform continuity.
No velocity infimum remains at the focus.

For finite D0>0, set B_*=1/D0. The block identity

    xi^T H xi
       =[dY-C(c)/(D0+E(c)) dV]^2
                    /[A(c)-C(c)^2/(D0+E(c))]
                         +|dV|^2/(D0+E(c))         (I20)

shows instead that

    U(t,Y,V) -> inf_v[g(T,Y,v)+B_*|V-v|^2].         (I21)

Indeed bounded near-minimizers keep dV bounded and force dY to zero.
Conversely, for each fixed v choose
`dY=C(c)/(D0+E(c))dV` to remove the first term in (I20).
The contact position still converges to Y. These compactness and
competitor arguments prove (I21) without differentiating a minimizer.

## 6. Source realization and exact remaining tasks

On every fixed interval t<=T-delta, H and H' are finite smooth matrices.
The envelope is semiconcave with this matrix support. The proper order
is the one in the audited concave-metric note: derive (I16) for the
unsmoothed transformed function first, then regularize that transformed
function and retain the full extremal Jensen defect. Averaging first
and replacing the metric charge by a squared averaged gradient would
again be invalid, even though the exact matrix identity is favorable.

The finite-stage source-valid contact buffers and original full tails
remain required. A single terminal law and convergence of its true
stopped source/reserves must be proved separately. The current
terminal-law construction candidate can be tested with this matrix
metric; the estimates above alone do not certify that passage.

Most importantly, this is a SINGLE-envelope construction. Selecting
one row to work simultaneously for two immutable labels can add a
conditional-label Jensen cost. The clock for that cost is generally
K^(sigma/2), of order `c^(-1)L(c)^(p sigma/2)`, and remains
nonintegrable at fixed positive height. The integrable clock in (I15)
does not pay it. Nor does full phase contact focusing itself supply
common spatial occupation for the actual selected rows.

The concrete gain is an exact kinetic inverse-metric mechanism:
the whole growing precision is charged in actual jump directions,
and concavity pays it while both original contacts focus. The next
obligations are the terminal actual-law passage and a same-history
common-color/receiving comparison with every extra source retained.
