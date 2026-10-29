# Every fixed angular shape fails at sufficiently large safe contrast

Date: 2026-10-29. Author: /root/coupling.
Status: written proof, awaiting separate review. This is a restriction on the
PCS/PSR safe generator family, not a counterexample to the kinetic PDE and not
an impossibility theorem for all couplings.

Dependencies: the exact safe operators in
`../2026-10-28-continuation/coupling_pair_strict_log_power_equivalence.md`
(Git blob c90a4e628e453fbfe728aac2cb78397a47fe6cf8), and the global-minimum
inequality in `../2026-10-28-continuation/coupling_pair_global_minimum_contrast_obstruction.md`
(90009fc5dc6958352bc0a49d1a4ba6fd6babecf8).

## FSO. Statement

Fix sigma in (0,2), lambda>0, and one real periodic C2 angular function psi0
on the circle obtained by identifying -1 and 1. Put p=1+sigma,

    S(z)=(1+|z|^(2p))^(1/(2p)),
    theta(z)=z/(1+|z|^p)^(1/p),
    H_A(z)=log S(z)+A psi0(theta(z)),       A>=0.

There is a finite C_*(sigma,lambda,psi0) such that no A>=0 supplies a strict
negative PCS or PSR safe log-generator at every finite ratio when
Lambda-lambda>=C_*. The PSR family here includes any finite selected target,
the reflection-only action, and the synchronous action. No condition is
imposed on where psi0 has its minimum. In particular this includes shapes
whose minimum is attained at the glued angular endpoint.

Additive constants in psi0 do not affect the statement. Negative A are
covered by applying the result separately to -psi0.

## 1. A bounded nonconstant profile has a positive centered increment

Set g(z)=psi0(theta(z)). If psi0 is nonconstant, then g is bounded,
continuous and nonconstant on the real line. Therefore there exist finite
z0 and r0!=0 with

    [g(z0+r0)+g(z0-r0)-2g(z0)]/2 > 0.                 (FSO1)

Otherwise g would be midpoint concave. Continuity makes it concave on the
whole real line. A bounded concave function on the whole line is constant:
any nonzero secant slope, extended in the appropriate direction using
concavity, contradicts boundedness. This proves (FSO1).

Fix such z0. In this section S0=S(z0),

    Q_g(eta)=[g(z0+S0 eta)+g(z0-S0 eta)-2g(z0)]/2,
    Q_0(eta)=[log S(z0+S0 eta)+log S(z0-S0 eta)
                                                  -2 log S0]/2.

The numbers

    P=integral (Q_g)_+ |eta|^(-1-sigma) deta > 0,
    J=integral |Q_0| |eta|^(-1-sigma) deta < infinity

are finite. Near zero the centered differences are O(eta^2). At infinity,
Q_g is bounded and Q_0=O(1+log(1+|eta|)). Positivity of P follows from
(FSO1), continuity and an interval of positive length away from eta=0.
The elementary inequality (a+b)_+ >= a_+-|b| gives

    integral (Q_0+A Q_g)_+ |eta|^(-1-sigma) deta
                                                    >= A P-J. (FSO2)

## 2. All favorable controls have at most linear amplitude

For j=0,g define the unscaled centered second difference at z0 by

    q_j(r)=[j(z0+r)+j(z0-r)-2j(z0)]/2,

where j=0 denotes the function log S. The constants

    N_j=sup_(r!=0) (-q_j(r))_+/|r/S0|^sigma

are finite. At small r, C2 regularity gives O(r^(2-sigma)); on compact
annuli this is continuity. At infinity, q_g is bounded and q_0 grows
logarithmically to plus infinity. Thus, for every finite selected target u,

    A_(H_A)(z0,u) >= -(lambda 2^(sigma+1)/sigma)(N_0+A N_g).
                                                               (FSO3)

This bound is uniform in u, including u=z0, where the selected action is
omitted. It also covers reflection-only or synchronous actions by assigning
zero selected contribution.

Likewise

    B_j=integral (-Q_j)_+ |eta|^(-1-sigma) deta < infinity.

Since every PSR reflection weight lies between zero and the stable weight,
its favorable reflection term is bounded below by

    -lambda 2^sigma (B_0+A B_g).                       (FSO4)

The deterministic part is b0(z0)+A b1(z0)psi0'(theta(z0)). It is bounded
below by -T_0-A T_g for finite constants T_0,T_g. Combining these estimates,
there are finite C0,C1>=0, independent of A, Lambda and the chosen action,
such that every admitted action obeys

    L_(H_A)(z0,action)
          >= (Lambda-lambda)(A P-J)-C0-C1 A.           (FSO5)

Choose A0=max(1,2J/P). For A>=A0 the right side is at least

    A[(Lambda-lambda)P/2-C1-C0/A0].                   (FSO6)

It is nonnegative once Lambda-lambda is at least

    C_large=2(C1+C0/A0)/P.

Consequently no amplitude A>=A0 can give strict safe negativity at that
contrast, irrespective of its chosen target or reflection decision.

## 3. Bounded amplitudes and the constant case

For 0<=A<=A0 the angular oscillation is at most A0 osc(psi0). The inherited
global-minimum calculation, reconstructed here, gives a finite contrast
bound. H_A is coercive and has a global minimum z*. Every centered and
selected jump increment there is nonnegative; favorable reflection is
zero. At H_A'(z*)=0 the transport is beta z* S(z*)^sigma. With
M=A osc(psi0), comparison to H_A(0) gives log S(z*)<=M, so transport is
at least -exp((1+sigma)M)/(1+sigma). On |eta|>=2 exp(M), every centered
increment is at least log(|eta|/2)-M. Hence its positive stable integral
is at least 2^(1-sigma) exp(-sigma M)/sigma^2. Strict negativity therefore
requires

    Lambda-lambda < [sigma^2 2^(sigma-1)/(1+sigma)]
                                               exp((1+2sigma)M).

This excludes all A<=A0 when the left side is at least the same expression
with M=A0 osc(psi0). Taking C_* as the maximum of that finite bound and
C_large proves FSO for nonconstant psi0.

If psi0 is constant, H_A differs from log S only by a constant and has its
minimum at z=0. Transport there is zero, every jump increment is
nonnegative, and no strict negative safe action exists at any contrast.

## Scope and consequence

This removes the boundary-minimum exception from the earlier fixed-shape
amplitude obstruction. A search intended to reach arbitrary contrast must
change the angular shape, not merely multiply any fixed smooth shape by a
large number. No profile with genuinely changing shape is excluded here.
No singular-rate process or PDE estimate is supplied by this result.
