# Independent audit of the TVA polynomial high-jet refinement

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: scalar_tva_quantitative_jets_and_entropy_debit.md (TJR), final
frozen Git blob 67a37b5fdf8399ba111c63f7e0f2bd98a9cdce30.
Verdict: NO_GAP_FOUND in the stated quantitative approximation and
finite-horizon entropy scope. No full-target contradiction follows.

The entire TJR source was reconstructed. The needed TVA1--6 construction
was reread at 4ea38731d3b7478b40173aba2bde5e2674200c79, QOC was read in
full at a16a82478a9de4c5cff30a9a867580817b200959, TRC at
2d24c74775559c122ae5a6a56065a4d7b00a1d0d, and ARE at
80f27c89b8ba4381093aac254b18ec0273b12e6d. A requested scope clarification
retaining ARE's initial-data integrability was incorporated in the final
TJR source before this verdict; no change to its jet calculation was
needed.

## ATJ1. The favorable linearization is exact

The derivative of F_-=-c int p_eta(-D_j W) is
c int p_eta'(-D_j W)D_j h. Combining it with theta times the derivative
of F_+-F_- gives exactly the paired coefficient

    theta p_eta'(D_j W)+(1-theta)p_eta'(-D_j W)>=0.

The remaining derivative in the central value is
theta_r G+q_r. TVA's G is nonnegative, theta_r<=0, and the exact source
formula has q_r=theta_r(2H+A+B)<=0. Thus the potential has the required
nonpositive sign. No central derivative or receiver derivative was lost.

At a positive spatial maximum of h every paired difference is
nonpositive, as is the constant stable generator. A spatial constant
equal to ||h(0)|| plus the integrated forcing is therefore a
supersolution, and its negative is a subsolution. The existing TVA
comparison construction justifies this maximum principle on the
whole space. It genuinely removes the exponential finite-rate factor
for the highest derivative; the explicit coefficient derivatives
still enter the forcing and are retained.

## ATJ2. The polynomial derivative induction closes

In moving coordinates every phase derivative commutes with the full
stable baseline and the shifts (-tj,j). At derivative order k the only
order-k derivatives of W are in the displayed linearized operator and
nonpositive potential. The other terms contain lower derivatives.

The uniform p_eta' bound and p_eta^(l)=O(eta^(1-l)) bounds, together
with the finite mark mass N_epsilon, justify the coarse R_1,R_2,R_3
estimates. For example ||G||<=C N_epsilon||W||<=C K^2, so explicit
first derivatives of theta cost at most C K^3. The second and third
derivative powers K^4 and K^5 are overestimates of all remaining
finite products and are valid.

The successive maximum-principle integrations give

    X_1<=C(1+T)K^3,
    X_2<=C(1+T)^3 K^10,
    X_3<=C(1+T)^10 K^35.

Transforming three phase derivatives back costs only (1+T)^3.
TVA already provides smooth bounded derivatives for each fixed
approximation, so this is an a priori refinement of an existing
classical solution, without a circular new existence claim.

The value norm entering K is also controlled by the prescribed barriers:
TVA comparison gives a<=w<=b globally. It therefore introduces no
unrecorded exponential dependence on finite intensity.

## ATJ3. Barrier and cutoff dependence

The mixed derivatives of theta through order three have only polynomial
dependence on barrier jets and (b-a)^(-1). Where a derivative of Theta
is active, r lies between a and b, so no unbounded value parameter is
introduced. The baseline stable operator applied to a phase derivative
of order three needs two additional velocity derivatives at small
marks; the C^5 barrier norm in J pays exactly this requirement.

The finite nonlinear parts need only the recorded inverse eta powers
and finite mark mass. The chosen smooth correction psi has bounded
positive-order derivatives and at most linear value growth. These
facts prove the polynomial bound for A,B,q and hence for K.

Choosing epsilon from the second-derivative error and then
eta=c tau epsilon^sigma pays both terms of TVA3.3. The inverse cutoff
logarithms are fixed multiples of the barrier-jet and tolerance
logarithms on the stipulated compact order interval.

For TJR4, the fixed-geometry envelope displacement is a power
tau^(2/kappa); its Lipschitz/semiconcavity bound and the JSR convolution
radius have inverse logarithms O(kappa^(-1)log(C/tau)). Every fixed
number of mollification derivatives costs only a fixed power of that
inverse radius. The transport derivative adds one derivative and the
polynomial velocity patch radius. This reconstructs

    log(2+||w||_C3)<=C alpha^(-1)log(C/tau)

under the explicitly fixed geometry and modulus constants. Dependence
on a shrinking time margin is retained in the statement and is not
silently uniform.

## ATJ4. Angular remainder and the remaining debit

For a centered velocity difference, Taylor's remainder divided by r^2
is O(r||D_v^3 w||). The SSN multiplier S(w) is evaluated at the same
base point and only its bounded value, not a derivative, enters this
mark-radius comparison. H is Lipschitz, so the displayed remainder is
C min(1,rL), L=(1+||D_v^3w||)/(alpha inf eta_0).

The critical radial integral is exactly bounded by

    C int_0^1 min(1,L^2 r^2)dr/r <=C[1+log_+ L].

ARE's finite-horizon remainder weight is min(1,|j|^sigma)nu_sigma(dj).
It agrees with the critical logarithmic weight below radius one and
has an integrable stable tail above it. Thus the bounded large-mark
remainder adds a finite structural cost. The final TJR source explicitly
retains ARE's fixed-horizon initial moment or compact-conditioned-source
premise. Its finite-horizon conclusion is correctly distinguished
from ARE6's stronger global logarithmic row norm and restart theorem.

Finally, TVA preserves values within tau but not the exact sharp Holder
seminorm. The additive 2C tau loss must be compared with the fixed-scale
alpha s gap. The available entropy estimate at tau=alpha^p has order
alpha^(-1)log(1/alpha). Even a hypothetical subsequent alpha prefactor
does not make this guaranteed upper bound vanish. Minimizing
((alpha+tau)/alpha)log(C/tau) gives a small root of
tau[log(C/tau)-1]=alpha, of size alpha/log(1/alpha), and a logarithmic
minimum, as stated. This is a limitation of the supplied upper bound,
not a lower bound on actual entropy or an impossibility theorem.
