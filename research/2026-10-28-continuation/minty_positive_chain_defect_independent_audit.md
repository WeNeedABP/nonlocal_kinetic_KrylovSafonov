# Independent audit of the positive Hamiltonian chain defect

Date: 2026-10-28. Auditor: /root/final_eut_audit.
Source: minty_positive_hamiltonian_chain_defect.md, PCD1--5, Git blob
aa75674ec39200d6aad1a30bc97b5492fe11e11b.
Verdict: **NO GAP FOUND** in the claimed nonnegative finite-measure defect.
The proof does not establish vanishing, nonlinear renormalization, or
constancy along decomposed current curves.

## PQA1. Definition, approximation and localization

On an arbitrary compact K strictly inside the physical domain, choose
one fixed larger compact buffer K'. The C1 convex W2,1 potential has
continuous locally bounded H=U_t and Hessian entries r=H_t>=0,p=H_y
bounded in absolute value by the nonnegative L1 trace mu. Thus HC+
is L1 and Hq is a well-defined finite signed measure locally.

Take the mollifier radius below a fixed fraction of dist(K,partial K').
Then H_epsilon and its derivatives on the test support use only the
original H in K'. There is no need for a global convex extension.
The identity obtained by testing div C+=q against chi H_epsilon is

    integral chi C+ dot grad H_epsilon
      = -integral H_epsilon C+ dot grad chi
        -integral chi H_epsilon dq.

Both right-hand terms converge because H_epsilon converges locally
uniformly. This identifies the limit with D=div(HC+)-Hq as a distribution,
without assuming integrability of an unsmoothed Hessian product.

## PQA2. The Morrey estimate pays exactly the localization error

For a nonnegative cutoff equal to1 on B_epsilon(z), supported in
B_(2epsilon)(z), and with derivative O(1/epsilon), integration by parts
against Delta U permits subtraction of the constant vector grad U(z).
The resulting bound is

    mu(B_epsilon(z)) <= C epsilon omega_gradU(2epsilon).

The Hessian is positive semidefinite, so mu is nonnegative and the cutoff
integral bounds the ball mass from above. The modulus is uniform on K'.
A bounded smooth mollifier therefore satisfies

    sup_(z in the relevant buffer) eta_epsilon*mu(z)
       <= C omega_gradU(2epsilon)/epsilon.

This estimate uses continuity of the gradient, not an unsupported
pointwise bound on its Hessian. Multiplying the convolution bound by
one factor epsilon from |chi(z)-chi(z')| is decisive.

## PQA3. The symmetric pair sign is correct

Set A(z)=1_{p(z)>0} and B(z,z')=p(z)r(z')-r(z)p(z'). The exact symmetric
integrand, before integration against the even mollifier, is

    (1/2) [chi(z)A(z)-chi(z')A(z')] B(z,z').

If both p,p' are positive this equals the displayed same-sign term in
PCD3.1. If p>0>=p', then B>=0 and only chi(z)A(z) remains, so this is
nonnegative. If p'>0>=p, both factors reverse sign and it is again
nonnegative. If neither is positive, the expression is zero. Points
where p=0 and r>0 are therefore correctly included; rank deficiency is
not needed.

For the same-sign portion,

    |B(z,z')| <= 2 mu(z)mu(z'),
    |chi(z)-chi(z')| <= epsilon ||grad chi||_infinity.

Only pairs with at least one point in the epsilon-neighborhood of the
test support can contribute. Interchanging the two points if necessary
bounds its total absolute contribution by

    C epsilon ||grad chi||_infinity
      ||mu||_(L1(K')) sup_(relevant buffer)(eta_epsilon*mu)
      <= C ||grad chi||_infinity ||mu||_(L1(K')) omega_gradU(2epsilon).

All domains can be taken inside the single fixed K' above. Equivalently,
one may extend the Hessian entries by zero outside K' solely for this
symmetric integral; for small epsilon no nonzero test interaction reaches
that artificial boundary. The estimate tends to zero. Thus the limiting
distribution is nonnegative on every nonnegative smooth test.

A nonnegative distribution is a locally finite Radon measure. Once this
is established, the cutoff bound in PCD3 follows from its defining
identity and proves local finiteness quantitatively in terms of HC+
and Hq. No circular boundedness of the approximating products is used.

## PQA4. The opposite-current identity and the exact limitation

Since H is locally bounded and W1,1, the ordinary Sobolev chain rule
for H²/2 is valid. Hence

    H (p,-r) = J grad(H²/2),
    div[H (p,-r)] = 0

in distributions. C-=C+-(p,-r) therefore has the same q and exactly the
same D. In the whole-graph Airy case r=0 almost everywhere on p=0,
so this agrees almost everywhere with the opposite quadrant hinge
current (p_-,r 1_{p<0}). This qualification is about density representatives,
not an additional stopping-time assertion.

The common nonnegative sign does not give cancellation. In particular,
D>=0 is weaker than D=0, and even D=0 would still need a justified
renormalization or curve-disintegration argument to imply the MTL path
criterion. The current proof concerns the single multiplier H. It does
not silently establish identities for every nonlinear function of H.
It also retains the separate whole-graph and spatial-occupation premises
when applied to the actual law. The unrestricted kinetic target remains
unresolved.
