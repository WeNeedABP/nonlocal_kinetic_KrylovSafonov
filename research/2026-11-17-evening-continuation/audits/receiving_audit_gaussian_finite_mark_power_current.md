# Independent audit of the finite-mark Gaussian power current

Date: 2026-11-17 UTC. Auditor: `/root/receiving_exit`.
Candidate: **GFC28 v1**, `notes/product_gaussian_finite_mark_binary_power_current.md`,
Git blob `2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd`.
Verdict: **NO_GAP_FOUND at the exact finite-mark, full physical
lower-clock, and fixed regularization scope.** The actual backward
Gaussian Fisher and the native rare-posterior fine face remain open.

## 1. Shift identity and the exact same-prior relation

Writing the degree-one integrand as
R=P^(1-2p) P_0^p P_1^p gives the stated first variations. Replacing
the two-color expression by the three indices *,0,1 produces the
same current, because N_*=N_0+N_1. After moving a shift from N_j
onto R/P_j, its coefficient relative to R A_j is precisely

    [R(y+h)/R(y)] [P_j(y)/P_j(y+h)] = exp(z_j(y)).

This checks both signs in GFC3. The reverse relation is
z_j^-(y+h)=-z_j(y). Consequently the reverse integral gains the
factor m(y)=R(y+h)/R(y), and both identities in GFC8 have the
stated orientation. The factor m cannot be omitted.

The coefficients A_j are actual posterior averages of the SAME
original sender row. A_*=(1-u)A_0+u A_1 is exact. It gives
Abar-A_*=p(1-2u)(A_1-A_0), the required order-p cancellation.
The proof does not differentiate the row or introduce independent
coefficient labels for the starred density.

## 2. Scalar entropy Young inequality

The inequality GFC5 was reconstructed independently. For m>=1 and
log m<=1, psi(z)+m psi(-z)>=z^2, so elementary Young gives the
error (m-1)^2/(4eta). Since m-1<=e log m, this is smaller than
the displayed logarithmic error.

For l=log m>1, the middle region |z|<=4l/eta is paid directly by
the logarithmic term. If z>4l/eta, then z>=4 and
psi(z)>=e^z/2. The required exponential comparison reduces at the
left endpoint to

    exp[(4/eta-1)l] >= 8l/eta^2.

The logarithm of their ratio increases with l>=1 and decreases as
eta increases on (0,1], so its minimum is attained at l=eta=1,
where the ratio is e^3/8>1. For z<-4l/eta,
eta m psi(-z)>=eta m z^2/2 dominates (m-1)|z|. Finally the
transformation (m,z)->(1/m,-z) multiplies every term by 1/m and
handles m<1. The constant four is therefore valid.

## 3. Gaussian translation entropy and the reserve absorption

Each log P_j has Hessian bounded below by -Gamma^(-1). The
nonnegative exponents sum to one, so log R has the same lower
bound. The second-difference convention gives exactly b_h, rather
than 2b_h, in GFC6.

Changing variables in the first term of K_h proves
K_h=-integral R Delta_h^2 log R. It is the sum of the two
translation relative entropies, so it is nonnegative. Semiconvexity
then gives K_h<=b_h E. Finiteness can also be justified by the
Gaussian score integrability and the one-sided semiconvex tangent
inequality; no latent first moment is needed.

Expanding the two exponentials in GFC3, the linear z terms become
the sum of (Abar-A_j) Delta_h^2 log P_j. The coefficients add to
zero, permitting the same b_h to be added to every logarithm.
The common-prior coefficient estimate gives exactly the T_h in
GFC10. Substituting

    integral R Delta_h^2 log P_j = -K_h-C_j

checks its sign and the factor W=a+2. Also
a D_*+D_0+D_1<=D_h/p, because 0<p<=1/2. With
eta=min(1,lambda/(2(Lambda-lambda))), the negative reserve cost
is at most lambda D_h/4. Bounding the remaining K_h term by
b_h E gives the stated, slightly nonoptimal C_small. Thus GFC11
retains a nonnegative lambda D_h/4 reserve with an order-p clock.
At zero contrast the exact common-row identity is correctly kept.

## 4. Large marks, stable integration, and regularization

R is a concave homogeneous function of the two positive color
densities. Its receiver tangent evaluated on the sender vector N
is at least R(N), which proves the oriented incoming lower bound.
Dividing by R gives exactly

    A[(A_0 A_1/A^2)^p-1]-p(A_0+A_1-2A).

The logarithm of A_0 A_1/A^2 is at least
-2 log(Lambda/lambda), and
|A_0+A_1-2A|<=Lambda-lambda. This verifies GFC12. Both actual
incoming gains are retained; a sender-only estimate would not
have the p factor.

The radial integral of min(r^2 b,1) against r^(-1-sigma)dr equals
2 b^(sigma/2)/(sigma(2-sigma)), so the full angular and operator
norm constants in GFC14 are correct. The pointwise lower bounds
make the NEGATIVE part of the observation-integrated mark current
integrable. This is sufficient for the extended full-annulus limit,
but it does not assert separate absolute integrability of all
unregularized gain and loss terms. The candidate states this
distinction explicitly.

For the fixed regularization, delta(1+delta)=epsilon gives

    Ptilde_0 Ptilde_1=P_0P_1+epsilon P^2,
    Ptilde_0+Ptilde_1=(1+2delta)P.

The prefactor (1+2delta)^(2p-1) is therefore correct. Applying
the theorem to those fixed mixture measures and their matching
source arrays yields the exact original-color current of
R_epsilon. Its first variations are bounded for fixed epsilon
and p, so their Gaussian backprojections have bounded second
derivatives. The usual full even stable min(|w|^2,1) majorant
then proves ordinary absolute convergence. The constants in the
lower bound remain independent of epsilon, but the endpoint
baseline epsilon^p does not disappear.

The finite-shift unregularized integrals are legitimate using the
fixed-p Gaussian exponential moments and the Holder estimate from
R<=P^(1-p)P_i^p. This uses no moment assumption on the original
latent phase measures.

## 5. Scope and next obligation

No repair is requested. GFC28 is a genuine full-mark improvement
over a local Taylor truncation: its adverse PHYSICAL current is
bounded by Cp kappa^sigma E on the unchanged law. It also keeps
the specified discrete reserve. It does not identify that reserve
with the local Gaussian heat Fisher produced by the backward
covariance derivative.

A plausible sufficient next lemma is a defective comparison of
the form

    V_C <= C kappa^(2-sigma) integral D_(Lw) nu(dw)
                                      +Cp kappa^2 E_C,

with the actual directional geometry and constants checked. This
formula is an UNPROVED interface, not an audit finding. Pure
reserve domination is false for tiny high-frequency color signals;
the displayed defect would need a separate proof.

Likewise a coupled native-height argument must prove its own
fine-face estimate. Small mean intrinsic height and a sharp
profile modulus do not by themselves make a small-p observed
entropy small at a polynomial logarithmic Gaussian width. No
such native face is imported into this verdict.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
