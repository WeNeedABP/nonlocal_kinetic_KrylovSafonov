# Thin bumps at the projective endpoint cannot pay transport at sigma<=1

Date: 2026-10-29. Author: /root/coupling.
Status: written proof, awaiting separate review. A restriction on an explicit
shape-changing profile family for the PCS/PSR safe criterion; not a general
nonexistence theorem for log profiles or a PDE counterexample.

Dependencies: exact radial-clock formulas in
`../2026-10-28-continuation/coupling_pair_strict_log_power_equivalence.md`
and `../2026-10-28-continuation/coupling_pair_projective_boundary.md`.

## BTO. Statement

Fix sigma in (0,2), lambda>0, a periodic C2 background psi_bg, and a
nonconstant real g in C_c^2((-1,1)). Let 0<delta<=epsilon/4 and define a
periodic angular profile, with the displayed bump supported near -1, by

    psi_(epsilon,delta,A)(theta)
        =psi_bg(theta)+A g((theta+1-epsilon)/delta),   A>0.

The bump support stays inside (-1,1), so this is a legitimate periodic C2
function. For all sufficiently small epsilon there is a finite ratio z
where EVERY PCS/PSR action has the lower bound

    L_H(z,action) >= c_g A/delta
          -C lambda A (epsilon/delta)^sigma
          -C(1+lambda)(1+|log epsilon|),              (BTO1)

uniformly over Lambda>=lambda. Here c_g>0 and C<infinity depend only on
sigma and the fixed background/bump, not on epsilon,delta,A,Lambda.

Consequently, if 0<sigma<=1 and A is bounded below by a fixed A_min>0,
no sequence of such profiles with epsilon tending to zero can satisfy
strict safe negativity at every finite ratio. This remains true when A
tends to infinity and when delta is arbitrarily smaller than epsilon.

For 1<sigma<2, the lower bound gives the following necessary scale condition
for any successful sequence with A>=A_min and epsilon tending to zero:

    delta^(sigma-1) <= C lambda epsilon^sigma.        (BTO2)

This is necessary only; layers satisfying (BTO2) are not constructed here.

The same statements hold for a bump placed near +1 by the corresponding
change of angular chart, provided a descending bump edge is retained.

## 1. The descending edge and transport

A nonconstant compactly supported C2 function has some a in (-1,1) with
g'(a)<0. Choose the source angular point

    theta_e=-1+epsilon+delta a.

Its distance to -1 is comparable to epsilon, uniformly for delta<=epsilon/4.
Let z_e be its finite inverse ratio and S_e=S(z_e). Then

    |z_e| is comparable to epsilon^(-1/(1+sigma)),
    S_e is comparable to |z_e|,
    log S_e <= C(1+|log epsilon|).

The radial-clock coefficient b1(z_e) tends to -1/(1+sigma), while b0 stays
bounded. Thus the deterministic generator of log S+psi composed with theta
is at least

    c_g A/delta-C,                                   (BTO3)

for all sufficiently small epsilon. The fixed background contributes only
a bounded amount. This is the unfavorable transport incurred while moving
through the descending edge of the localized bump.

## 2. The centered jump size of the bump

Let b(z)=g((theta(z)+1-epsilon)/delta), and use normalized mark eta at z_e.
For |eta|<=1/2, z_e+S_e eta has the same sign as z_e and comparable absolute
value once epsilon is sufficiently small. Direct differentiation of

    theta(z)=z/(1+|z|^(1+sigma))^(1/(1+sigma))

therefore gives, uniformly on this mark interval,

    |d/deta theta(z_e+S_e eta)| <= C epsilon,
    |d^2/deta^2 theta(z_e+S_e eta)| <= C epsilon.

The chain rule and epsilon/delta>=4 imply

    |d^2/deta^2 b(z_e+S_e eta)|
                             <= C (epsilon/delta)^2.

Using the symmetric second difference and global boundedness of g gives
for every eta

    |Q_b(eta)| <= C min(1,(epsilon/delta)^2 eta^2).   (BTO4)

For |eta|>1/2 this follows from boundedness because the minimum is then one.
The elementary split at |eta|=delta/epsilon yields

    integral |Q_b(eta)| |eta|^(-1-sigma)deta
                                      <= C (epsilon/delta)^sigma,
    sup_(eta!=0) |Q_b(eta)|/|eta|^sigma
                                      <= C (epsilon/delta)^sigma.
                                                               (BTO5)

These pay respectively every favorable PSR reflection and every selected
two-point control, uniformly over the selected target. The latter is exactly
a centered second difference at eta=(z_e-u)/S_e, times its stable-rate factor.

## 3. Baseline negative controls

For H_bg=log S+psi_bg composed with theta, centered normalized second
differences are uniformly O(eta^2) on |eta|<=1/2 at these sources. This
follows from the bounded scaled derivatives S|H_bg'| and S^2|H_bg''| on
comparable large-ratio neighborhoods.

For larger marks, H_bg is bounded below by min psi_bg, whereas its value at
the source is at most log S_e+max psi_bg. Hence its negative centered part
is at most C+log S_e. It follows that both the negative stable integral and
the negative selected second difference divided by |eta|^sigma are bounded
by C(1+log S_e).

The PCS selected term and optional PSR reflection therefore contribute at
least

    -C lambda [1+|log epsilon|+A(epsilon/delta)^sigma].

The safe unmatched residual is nonnegative and may be discarded in a lower
bound, regardless of Lambda. Combining with (BTO3) proves (BTO1).

## 4. Consequences by order

For sigma<=1 and delta<=epsilon/4,

    epsilon^sigma delta^(1-sigma) <= epsilon.

The ratio of the bump's favorable-control bound to its positive transport
term is thus at most C lambda epsilon. For epsilon sufficiently small it
is at most one half. The remaining positive term is at least c A/epsilon,
which dominates 1+|log epsilon| uniformly when A>=A_min. Every action is
then strictly positive at z_e. This proves the claimed failure.

For sigma>1, the last baseline term is again negligible relative to
A/delta when A>=A_min and delta<=epsilon/4. Nonpositive generator at z_e
would therefore require

    c/2 <= C lambda epsilon^sigma delta^(1-sigma),

which is (BTO2).

## Scope and reopening condition

The normalized-curvature obstruction suggests narrow layers, but the present
calculation shows that simply moving one compact bump toward the glued
endpoint cannot implement that suggestion at sigma<=1. The angular transport
stays of order one there, while velocity jumps change the angle only by an
additional factor comparable to epsilon.

Multiple interacting layers, backgrounds that vary with the parameters, and
full-row couplings outside PCS/PSR remain outside this family. No general
strict-profile impossibility, and no failure of the target estimate, follows.
