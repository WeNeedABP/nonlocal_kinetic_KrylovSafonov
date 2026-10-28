# The actual finite-moment Airy potential is continuously differentiable

Date: 2026-10-28. Author: /root/minty_boundary.
Status: auxiliary actual-source regularity lemma; no finite-boundary
Minty lift is proved.

## ACP1. Hypotheses and conclusion

Use PLD's actual finite-second-moment hypotheses: X is continuous with
X'=V, V is a square-integrable cadlag martingale, and its jump
compensator has no atoms at deterministic times. Suppose in addition
that Law(X_t) is nonatomic for every positive deterministic t. The
latter is supplied, quantitatively and uniformly on interior time
strips, by PTC for the original stable kinetic law. Initial
conditioning preserves the original compensator and these estimates.

Then the call potential

    U(t,x)=E[(x-X_t)_+]

belongs to C1((0,T)xR), with

    U_x(t,x)=P(X_t<x),
    U_t(t,x)=-E[V_t 1_{X_t<x}].                       (ACP1.1)

If the whole spatial occupation is AC, PLD additionally gives the
convex W2,1 Hessian. Under the whole-graph premise this is the rank-one
Airy potential used in MAR/HHE. In particular its nondifferentiability
set is empty in the open physical strip; this is stronger than merely
showing that the actual hinge source avoids that set.

## ACP2. Joint continuity of both displayed derivatives

Let (t_n,x_n)->(t,x), where t is an interior deterministic time.
Continuity of X gives X_(t_n)->X_t almost surely. Nonatomicity at x
therefore implies

    1_{X_(t_n)<x_n}->1_{X_t<x} almost surely.

There is no jump of V at t almost surely: the expected number of
jumps of magnitude larger than any fixed positive radius at the
single time t is zero, and a countable union over radii detects all
nonzero jumps. Cadlag paths consequently give V_(t_n)->V_t almost
surely. On a compact time interval the variables V_s are uniformly
integrable, since sup_s E|V_s|^2 is finite. Thus the weighted
indicators converge in L1 as well. This proves joint continuity of
both right sides of (ACP1.1).

The spatial derivative identity follows directly by dominated
convergence. The time identity first holds distributionally: the
positive part is Lipschitz, X'=V almost everywhere along each path,
and the exceptional event X_t=x has zero probability for every
positive t. Fubini and the finite first moment justify the chain rule
under the time-space test integral. Hence the continuous functions
in (ACP1.1) are the distributional first derivatives of the finite
continuous U. The elementary distributional characterization of C1
functions now proves ACP1.

No equality V=b(t,X) at a stopping time is used. Neither differentiating
b nor restricting the law at a future velocity event occurs here.

## ACP3. A quantitative version for the bounded-jump finite-moment law

Assume the bounded-jump law has a deterministic upper bound A on its
quadratic-variation rate, and work on a compact positive-time strip.
Let M bound E|V_s|^2 there and let PTC give

    sup_(s,x) P(|X_s-x|<=r) <= C r^beta,  0<r<=1.

Then, for fixed s,

    |U_t(s,x)-U_t(s,x')| <= C M^(1/2)|x-x'|^(beta/2).

For h=|t-s|<=1, choose delta=h^(2/(beta+2)). The indicator difference
at the same x is supported by

    {|X_s-x|<=delta} union {|X_t-X_s|>delta}.

Since E|X_t-X_s|^2<=M h^2, Cauchy--Schwarz and Chebyshev give

    E[|V_s| |1_{X_t<x}-1_{X_s<x}|]
       <= C delta^(beta/2)+C h/delta
       <= C h^(beta/(beta+2)).

The remaining velocity increment contributes at most
(E|V_t-V_s|^2)^(1/2)<=A^(1/2) h^(1/2). Since beta/(beta+2)<1/2
for the PTC choice beta<2, U_t is locally Holder in time with exponent
beta/(beta+2). The same split without the velocity weight shows that
U_x has time exponent 2 beta/(beta+2) and spatial exponent beta.
These exponents are auxiliary; no exponent above one half is claimed.

## ACP4. Consequence for the exact Minty boundary obligation

On the physical interior, S=Id+grad U is continuous and strongly
monotone, and every subgradient fiber is the singleton {grad U(z)}.
The Minty inverse G is therefore injective on the parameter preimage
of this interior. If a candidate binary tangential filling Chat from
MBF had a locally finite signed Radon boundary mu, MFR would identify
ALL of that boundary there, not merely the part above ordinary
physical differentiability points:

    mu = q(G) det DG ds.

Indeed the injective Lipschitz map G transports the signed measure
mu to the AC physical source q; its inverse image of a Borel image
contains no extra fiber, and the Lipschitz area formula gives the
displayed density. Thus q>=0 would imply mu>=0 in the actual interior.
MBL would then force q=0 as before.

The cone MCB's positive/negative boundaries above a nonsingleton
subgradient fiber cannot occur in this actual C1 setting. However,
this observation does NOT prove that the desired filling has finite
Radon boundary. Injectivity of a Lipschitz inverse by itself does not
preserve normality under pullback, and EWS uses C1 strictly convex
Airy examples. The unpaid assertion remains existence of a finite
signed binary tangential filling (equivalently, if it exists here,
a nonnegative ordinary boundary lift). No whole-graph or spatial
occupation-AC hypothesis is inferred from LSP's spatial binary label.
